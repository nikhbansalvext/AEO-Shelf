import json
import boto3
import time
from config import AWS_REGION, AWS_ACCESS_KEY, AWS_SECRET_KEY, GEMMA_MODEL_ID, GPT_MODEL_ID
from botocore.config import Config

config = Config(
    connect_timeout=30,
    read_timeout=180,
    retries={
        "max_attempts": 3,
        "mode": "standard"
    }
)

#schema for output, enforcing json schema
RECOMMENDATION_SCHEMA = {
    "type": "object",
    "properties": {
        "recommendations": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "rank": {"type": "integer"},
                    "brand": {"type": "string"},
                    "product": {"type": "string"}
                },
                "required": ["rank", "brand", "product"],
                "additionalProperties": False
            }
        }
    },
    "required": ["recommendations"],
    "additionalProperties": False
}


SYSTEM_PROMPT = """
You are an expert shopping recommendation assistant. 
Analyze the user's needs and recommend appropriate options matching the requested structure.
If no suitable products exist, return an empty recommendations array.

Always answer ONLY in valid JSON.
The schema is:
{
    "recommendations":[
        {
            "rank":1,
            "brand":"",
            "product":""
        }
    ]
}
Rules:
- Never wrap JSON inside code fences.
- No markdown.
- No explanation.
- No 'json' code fences.
- No extra text.
- Always include the "recommendations" key.
- If no suitable products exist, return
{
    "recommendations": []
}
Be very strict about this please.
"""


class BedrockModel:
    def __init__(self):
        self.client = boto3.client(
            service_name="bedrock-runtime",
            aws_access_key_id=AWS_ACCESS_KEY,
            aws_secret_access_key=AWS_SECRET_KEY,
            region_name=AWS_REGION,
            config=config
        )

    #actual invoking of the model
    #note : parameter system_prompt fall back to this file's SYSTEM_PROMPT if no that parameter is not passed in a function
    def ask(self, prompt: str, model_id: str, system_prompt:str =SYSTEM_PROMPT):
        # calculating the time for debugging purposes
        start = time.time()
        
        response = self.client.converse(
            modelId=model_id,
            system=[
                {
                    "text": system_prompt
                }
            ],

            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ],
            inferenceConfig={
                "temperature": 0,
                "topP": 0.9,
                "maxTokens": 1024
            }
        )
        print(f"Completed in {time.time() - start:.2f} seconds")
        # return response #for debugging purposes
        try:
            content = response["output"]["message"]["content"]
            for block in content:
                if "text" in block:
                    return block["text"]

            return """
            {
                "recommendations": []
            }
            """

        except Exception as e:
            print("Error parsing Bedrock response")
            print(e)
            print(json.dumps(response, indent=4))
            return """
            {
                "recommendations":[]
            }
            """