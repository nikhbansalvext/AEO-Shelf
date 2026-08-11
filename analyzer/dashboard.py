import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Border, Side


def export(results):
    df = pd.DataFrame(results)
    output_file = "reports/dashboardBedRockResults.xlsx"
    df.to_excel(
        output_file,
        index=False
    )

    wb = load_workbook(output_file)
    ws = wb.active

    # Cell colours
    GREEN = PatternFill(fill_type="solid", start_color="92D050", end_color="92D050")
    RED = PatternFill(fill_type="solid", start_color="FF6666", end_color="FF6666")
    AMBER = PatternFill(fill_type="solid", start_color="FFC000", end_color="FFC000")

    # Find the column numbers dynamically
    header = {}

    for cell in ws[1]:
        header[cell.value] = cell.column

    status_columns = [
        header["GPT Status"],
        header["Gemma Status"]
    ]

    #cell border properties
    thin_side = Side(border_style="thin", color="000000")
    cell_border = Border(top=thin_side, left=thin_side, right=thin_side, bottom=thin_side)
    for col in status_columns:
        for row in range(2, ws.max_row + 1):
            cell = ws.cell(row=row, column=col)
            cell.border= cell_border
            value = str(cell.value).upper()
            if value == "GREEN":
                cell.fill = GREEN
                cell.value = ""

            elif value == "RED":
                cell.fill = RED
                cell.value = ""

            elif value == "AMBER":
                cell.fill = AMBER
                cell.value = ""

    wb.save(output_file)
    print(df)

def get_dashboard_data(results):
    if not results:
        return {}

    client_brand = results[0]["Client Brand"].lower()

    total_queries = len(results)

    # -------------------------------------------------
    # GPT / GEMMA VISIBILITY
    # -------------------------------------------------

    gpt_visible = sum(
        1 for row in results
        if row["GPT Brand Product Recommended"] != "Not Found"
    )

    gemma_visible = sum(
        1 for row in results
        if row["Gemma Brand Product Recommended"] != "Not Found"
    )

    gpt_visibility = (gpt_visible / total_queries) * 100
    gemma_visibility = (gemma_visible / total_queries) * 100

    # -------------------------------------------------
    # RANKS
    # -------------------------------------------------

    gpt_ranks = []
    gemma_ranks = []

    for row in results:

        gpt_product = row["GPT Brand Product Recommended"]

        if gpt_product != "Not Found":
            for index, product in enumerate(
                row["GPT Recommended Products"],
                start=1
            ):
                if gpt_product.lower() in product.lower():
                    gpt_ranks.append(index)
                    break
        else:
            gpt_ranks.append(6)

        gemma_product = row["Gemma Brand Product Recommended"]

        if gemma_product != "Not Found":
            for index, product in enumerate(
                row["Gemma Recommended Products"],
                start=1
            ):
                if gemma_product.lower() in product.lower():
                    gemma_ranks.append(index)
                    break
        else:
            gemma_ranks.append(6)

    all_ranks = gpt_ranks + gemma_ranks

    average_rank = (
        sum(all_ranks) / len(all_ranks)
        if all_ranks
        else 0
    )

    # -------------------------------------------------
    # AI SHELF SCORE
    # -------------------------------------------------

    visibility_score = (
        gpt_visibility + gemma_visibility
    ) / 2

    rank_score = ((6 - average_rank) / 5) * 100

    ai_shelf_score = (
        visibility_score * 0.7
        + rank_score * 0.3
    )

    # -------------------------------------------------
    # INTENT-WISE CLIENT PRODUCT SHARE
    # -------------------------------------------------

    intent_data = {}

    for row in results:

        intent = row["Intent"]

        if intent not in intent_data:
            intent_data[intent] = {
                "gpt_client_products": 0,
                "gpt_total_products": 0,
                "gemma_client_products": 0,
                "gemma_total_products": 0
            }

        # -------------------------
        # GPT
        # -------------------------

        gpt_brands = row.get("GPT Recommended Brands", []) or []

        intent_data[intent]["gpt_total_products"] += len(gpt_brands)

        gpt_client_count = sum(
            1
            for gpt_brand in gpt_brands
            if gpt_brand.strip().lower() == client_brand
        )

        intent_data[intent]["gpt_client_products"] += gpt_client_count

        # -------------------------
        # GEMMA
        # -------------------------

        gemma_brands = row.get("Gemma Recommended Brands", []) or []

        intent_data[intent]["gemma_total_products"] += len(gemma_brands)

        gemma_client_count = sum(
            1
            for gemma_brand in gemma_brands
            if gemma_brand.strip().lower() == client_brand
        )

        intent_data[intent]["gemma_client_products"] += gemma_client_count


    # -------------------------------------------------
    # CALCULATE PERCENTAGES
    # -------------------------------------------------

    intent_performance = []

    for intent, data in intent_data.items():

        gpt_percentage = (
            data["gpt_client_products"]
            / data["gpt_total_products"] * 100
            if data["gpt_total_products"] > 0
            else 0
        )

        gemma_percentage = (
            data["gemma_client_products"]
            / data["gemma_total_products"] * 100
            if data["gemma_total_products"] > 0
            else 0
        )

        intent_performance.append({
            "intent": intent,
            "gpt": round(gpt_percentage, 1),
            "gemma": round(gemma_percentage, 1)
        })
    # -------------------------------------------------
    # AI RECOMMENDATION SHARE BY BRAND
    # -------------------------------------------------

    brand_data = {}

    for row in results:

        # GPT brands
        gpt_brands = row.get("GPT Recommended Brands", []) or []

        for brand in gpt_brands:
            brand = brand.strip().lower()

            if brand:
                brand_data[brand] = brand_data.get(brand, 0) + 1

        # Gemma brands
        gemma_brands = row.get("Gemma Recommended Brands", []) or []

        for brand in gemma_brands:
            brand = brand.strip().lower()

            if brand:
                brand_data[brand] = brand_data.get(brand, 0) + 1


    brand_share = [
        {
            "brand": brand.title(),
            "count": count
        }
        for brand, count in brand_data.items()
    ]

    # Sort highest recommendation count first
    brand_share.sort(
        key=lambda x: x["count"],
        reverse=True
    )

    # -------------------------------------------------
    # TOP RECOMMENDED CLIENT PRODUCTS
    # -------------------------------------------------

    product_data = {}

    for row in results:

        # -------------------------
        # GPT
        # -------------------------

        gpt_products = row.get("GPT Recommended Products", []) or []
        gpt_brands = row.get("GPT Recommended Brands", []) or []

        for product, brand in zip(gpt_products, gpt_brands):

            if brand.strip().lower() == client_brand:

                product = product.strip()

                if product:

                    if product not in product_data:
                        product_data[product] = {
                            "gpt": 0,
                            "gemma": 0
                        }

                    product_data[product]["gpt"] += 1


        # -------------------------
        # GEMMA
        # -------------------------

        gemma_products = row.get("Gemma Recommended Products", []) or []
        gemma_brands = row.get("Gemma Recommended Brands", []) or []

        for product, brand in zip(gemma_products, gemma_brands):

            if brand.strip().lower() == client_brand:

                product = product.strip()

                if product:

                    if product not in product_data:
                        product_data[product] = {
                            "gpt": 0,
                            "gemma": 0
                        }

                    product_data[product]["gemma"] += 1


    # Convert to chart-friendly format
    top_client_products = [
        {
            "product": product,
            "gpt": counts["gpt"],
            "gemma": counts["gemma"],
            "total": counts["gpt"] + counts["gemma"]
        }
        for product, counts in product_data.items()
    ]

    # Sort by total recommendations
    top_client_products.sort(
        key=lambda x: x["total"],
        reverse=True
    )

    # Keep top 10
    top_client_products = top_client_products[:10]
    return {
    "kpis": {
        "total_queries": total_queries,
        "gpt_visibility": round(gpt_visibility, 1),
        "gemma_visibility": round(gemma_visibility, 1),
        "average_rank": round(average_rank, 1),
        "ai_shelf_score": round(ai_shelf_score, 1),
        "client_brand": client_brand
    },

    "visibility_comparison": {
        "gpt": round(gpt_visibility, 1),
        "gemma": round(gemma_visibility, 1)
    },
    "intent_performance": intent_performance,
    "brand_share": brand_share,
    "top_client_products": top_client_products
}