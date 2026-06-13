import os
from dotenv import load_dotenv
from prompts import system_prompt
from google import genai
from google.genai import types
import argparse
from functions.call_function import available_functions,call_function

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
        config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
        )
        for _ in range(20):
            response = client.models.generate_content(
                model="gemini-2.5-flash", 
                contents=messages,
                config=config
            )
            if response.candidates is not None:
                for candidate in response.candidates:
                    if candidate and candidate.content:
                        messages.append(candidate.content)
                        
            if response.usage_metadata is None:
                raise RuntimeError("usage metadata not found")
            
            if args.verbose == True:
                    print(f"User prompt: {args.user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens:{response.usage_metadata.candidates_token_count}")

            function_results = []
            if response.function_calls is not None and len(response.function_calls) > 0:
                for fn in response.function_calls:
                    function_call_result = call_function(fn)
                    if not function_call_result.parts or len(function_call_result.parts) == 0:
                        raise Exception("Found empty parts list in the function result")
                    function_response_part = function_call_result.parts[0]
                    if not function_response_part.function_response:
                        raise Exception("FunctionResponse not found")
                    function_results.append(function_response_part)
                    if args.verbose:
                        print(f"-> {function_response_part.function_response.response}")
            else:
                print("Final Response: ")
                print(response.text)
                return
            messages.append(types.Content(role="user", parts=function_results))
        print("Total limit reached, No solution found")
        exit(1)
if __name__ == "__main__":
    main()
