import os

import google.generativeai as genai


api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("Set the GEMINI_API_KEY environment variable before running this script.")

genai.configure(api_key=api_key)

for model in genai.list_models():
    print(model.name)
