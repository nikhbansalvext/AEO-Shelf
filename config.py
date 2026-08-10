import os
from dotenv import load_dotenv

load_dotenv()

#using bedrock for my models
# ==========================
# AWS
# ==========================

AWS_REGION =  os.getenv("AWS_REGION")

AWS_ACCESS_KEY= os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_KEY= os.getenv("AWS_SECRET_ACCESS_KEY")

# ==========================
# Bedrock Models
# ==========================

GPT_MODEL_ID = os.getenv("GPT_MODEL_ID")

GEMMA_MODEL_ID = os.getenv("GEMMA_MODEL_ID")
