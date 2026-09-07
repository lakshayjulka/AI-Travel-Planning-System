from groq import Groq
from dotenv import load_dotenv
import os

# Load variables from .env
load_dotenv()

# Check API key
api_key = os.getenv("GROQ_API_KEY")

print("API key loaded:", bool(api_key))

client = Groq(api_key=api_key)

models = client.models.list()

for model in models.data:
    print(model.id)