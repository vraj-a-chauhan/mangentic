import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("API Key not found. Please add the api key with key name GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(model="gemini-2.5-flash", contents=messages)


    if response.usage_metadata is None:
        raise RuntimeError("usage metadata not found")
    
    if args.verbose == True:
            print(f"User prompt: {args.user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens:{response.usage_metadata.candidates_token_count}")
    print("Response: ")
    print(response.text)

if __name__ == "__main__":
    main()
