import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types 



def main():
    load_dotenv()
    VERBOSE = "--verbose"
    print("Hello from aiagent!")

    args = sys.argv[1:]
    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here"')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)
    
    is_verbose = False 
    if VERBOSE in args: 
        args.remove(VERBOSE)
        is_verbose = True

    
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)
    
    if is_verbose:
        print(f"User prompt: {user_prompt}") 
    
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    
    
    generate_content(client, messages, is_verbose)

    

def generate_content(client, messages, is_verbose):
    response = client.models.generate_content(model = "gemini-2.0-flash-001", contents = messages)
    print(response.text)
    
    if is_verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")




if __name__ == "__main__":
    main()
