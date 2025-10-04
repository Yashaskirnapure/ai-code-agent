import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    if(len(sys.argv) < 2):
        print("Please provide a prompt")
        return
    
    verbose_flag = False
    if len(sys.argv) == 3 and sys.argv[2] == '--verbose':
        verbose_flag = True
    prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]
    response = client.models.generate_content(
        model='gemini-2.0-flash-001', contents=prompt
    )

    print(response.text)
    if verbose_flag:
        print(f"\nprompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"response tokens: {response.usage_metadata.candidates_token_count}")
        print(f"total tokens: {response.usage_metadata.total_token_count}")

if __name__ == "__main__":
    main()