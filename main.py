import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


def main():
    if api_key == None:
        raise RuntimeError("api key not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    user_prompt = args.user_prompt

    # print(f"User prompt: {user_prompt}")

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            # model="gemini-3-flash-preview",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )

        if len(response.candidates) > 0:
            for item in response.candidates:
                messages.append(item.content)

        if response.usage_metadata != None:
            if args.verbose:
                print(f"User prompt: {user_prompt}")
                print(
                    f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}"
                )
        else:
            raise RuntimeError("API Request failed")

        if response.function_calls is not None:
            function_results = []
            for function_call in response.function_calls:
                function_call_result = call_function(
                    function_call, verbose=args.verbose
                )

                if len(function_call_result.parts) == 0:
                    raise Exception("The function call result parts are empty")

                if function_call_result.parts[0].function_response is None:
                    raise Exception("The function call response is None")

                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("The function call response result is None")

                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )

            messages.append(types.Content(role="user", parts=function_results))

        else:
            print(response.text)
            break
    else:
        print("Max iterations reached without a final response")
        exit(1)


if __name__ == "__main__":
    main()
