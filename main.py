import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file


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

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )

    system_prompt = """c
        You are a helpful AI coding agent.

        When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

        - List files and directories
        - Read file contents
        - Execute Python files with optional arguments
        - Write or overwrite files
        - Assume the user refers to a 

        All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
        You can assume the user refers to files or folders inside the working directory if not specified otherwise. Make sure to search the current working directory for any specified files or directories before asking for the path.
    """
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    MAX_PROMPTS = 20
    i = 0

    while i < MAX_PROMPTS:
        try:
            result = generate_content(client, messages, is_verbose,
                                      system_prompt, available_functions)
            print(result)
            if result != None:
                break 

            i+=1
                
        except Exception as err:
            print(f"Error:{err}")
    
            
    


def generate_content(client, messages, is_verbose, system_prompt, functions):
    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages,
                                              config=types.GenerateContentConfig(tools=[functions], system_instruction=system_prompt))

    for candidate in response.candidates:
        messages.append(candidate.content)

    if is_verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(
            f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if not response.function_calls:
        return response.text

    function_responses = []
    for function_call_part in response.function_calls:
        function_result = call_function(function_call_part, is_verbose)

        if not function_result.parts[0] or \
                not function_result.parts[0].function_response.response:
            raise Exception('Error: Fatal Error no response')

        if is_verbose:
            print(f"-> {function_result.parts[0].function_response.response}")

        function_responses.append(function_result.parts[0])
        messages.append(function_result)


def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    args = function_call_part.args

    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")

    functions = {
        'get_files_info': get_files_info,
        'get_file_content': get_file_content,
        'run_python_file': run_python_file,
        'write_file': write_file
    }

    if function_name not in functions:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    function_result = functions[function_call_part.name](
        './calculator', **args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": function_result},
            )
        ],
    )


if __name__ == "__main__":
    main()
