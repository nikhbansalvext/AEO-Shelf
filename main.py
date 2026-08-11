import json, sys

from models.bedrock_model import BedrockModel
from config import GPT_MODEL_ID
from config import GEMMA_MODEL_ID
from analyzer.parser import parse_response
from analyzer.dashboard import export
from utils.helpers import load_catalog

def extract_data(recommendations, client_brand, client_product):
    rank = None
    top_product = "Not Found"
    recommended_prod = []
    recommended_brands = []
    brand_recommended_product = "Not Found"
    model_status = "RED"
    #check below code
    rec_list = (
        recommendations.get("recommendations", [])
        if isinstance(recommendations, dict)
        else recommendations
    )
    if not isinstance(rec_list, list):
        return (rank, brand_recommended_product, top_product, recommended_prod, recommended_brands, model_status)

    for item in rec_list:
        item_rank = item.get("rank")
        brand = item.get("brand", "").lower()
        product = item.get("product", "").lower()

        recommended_prod.append(product)
        recommended_brands.append(brand)

        #storing the top product values
        if item_rank == 1:
            top_product = product
        if (client_brand.lower() in brand or client_product.lower() in product):
            rank = item_rank
            brand_recommended_product = product #the product of the brand that is recommended
            model_status="GREEN"
    return (rank, brand_recommended_product, top_product, recommended_prod, recommended_brands, model_status)



def run_pipeline(category_name:str, client_brand:str, client_product:str):
    catalog = load_catalog(category_name)
    bedrock = BedrockModel()
    results = []
    raw_responses_log = []
    queries = catalog.get("queries", [])
    for query in queries:
        prompt = query["prompt"]
        intent = query["intent"]
        print(f"\nRunning Prompt : {intent}")

        print("Querying GPT OSS...")
        gpt_response = bedrock.ask(
            prompt,
            GPT_MODEL_ID
        )

        print("Querying Google Gemma...")
        gemma_response = bedrock.ask(
            prompt,
            GEMMA_MODEL_ID
        )

        #log actual responses from Models
        raw_responses_log.append(
            {
                "intent": intent,
                "prompt": prompt,
                "gpt_response": gpt_response,
                "gemma_response": gemma_response
            }
        )

        #parsing the responses from model, and fetching recommendation list
        gpt_parsed = parse_response(gpt_response)
        gemma_parsed = parse_response(gemma_response)

        #after parsing feed the recommendations list to extract data function
        (
            gpt_rank,
            gpt_client_product,
            gpt_top,
            gpt_recommeded_prods,
            gpt_recommended_brands,
            model_status_gpt
        ) = extract_data(
            gpt_parsed,
            client_brand,
            client_product
        )
        (
            gemma_rank,
            gemma_client_product,#not the client product but the product of the brand recommended
            gemma_top,
            gemma_recommeded_prods,
            gemma_recommended_brands,
            model_status_gemma
        ) = extract_data(gemma_parsed, client_brand, client_product)

        results.append(
            {
                "Category": category_name,
                "Client Brand": client_brand,
                "Prompt": prompt,
                # "Client Product": client_product,
                "Intent": intent,
                "GPT Status": model_status_gpt,
                "Gemma Status": model_status_gemma,
                "GPT Brand Product Recommended":gpt_client_product,
                "Gemma Brand Product Recommended":gemma_client_product,
                "GPT Recommended Products" : gpt_recommeded_prods,
                "Gemma Recommended Products": gemma_recommeded_prods,
                "GPT Recommended Brands": gpt_recommended_brands,
                "Gemma Recommended Brands": gemma_recommended_brands
                # "GPT Top Recommendation": gpt_top,
                # "Gemma Top Recommendation": gemma_top,
                # "Comments" : "Comments"
            }
        )
    with open(
        "raw_ai_responses.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            raw_responses_log,
            f,
            indent=4,
            ensure_ascii=False
        )
    print("Saved raw responses")
    export(results)
    return results