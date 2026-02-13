import os, argparse, sys
from prompts import system_prompt
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User Prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", \
                          parts=[\
                              types.Part(text=args.user_prompt)])]

def main():
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents = messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], 
                system_instruction=system_prompt),
            )
        
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if not response.function_calls:
            print(response.text)
            return
        
    
        function_results = []

        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args.verbose)

                if not function_call_result.parts[0].function_response:
                    raise Exception
                if not function_call_result.parts[0].function_response.response:
                    raise Exception
                
                function_results.append(function_call_result.parts[0]) 

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        
        messages.append(types.Content(role="user", parts=function_results))
        metadata = response.usage_metadata

        if metadata is None:
            raise RuntimeError("Metadata invalid property")
        
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {metadata.prompt_token_count}")
            print(f"Response tokens: {metadata.candidates_token_count}")
    print(response.text)
    
    print("Error: Maximum iterations reached without a final response.")
    sys.exit(1)

if __name__ == "__main__":
    main()
