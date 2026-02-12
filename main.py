import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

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
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents = messages
        )
    
    if response.usage_metadata is None:
        raise RuntimeError("Metadata invalid property")
    metadata = response.usage_metadata
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")
    print(response.text)

if __name__ == "__main__":
    main()
