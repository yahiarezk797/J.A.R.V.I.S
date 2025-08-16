import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import functions.schema
import instractors
from functions.write_file import write_file
from functions.get_file_content import get_file_content
from functions.run_python import run_python_file
from functions.get_files_info import get_files_info

def main():
    if len(sys.argv) < 2:
        print('Usage: uv run main "your question"')
        sys.exit(1)
    available_funcs = types.Tool(
        function_declarations=[
            functions.schema.schema_get_files_info,
            functions.schema.schema_get_file_content,
            functions.schema.schema_run_python_file,
            functions.schema.schema_write_file,
        ]
    )

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    messages = [
            types.Content(role="user", parts=[types.Part(text=sys.argv[1])],)
        ]
    verbose = len(sys.argv) > 2 and sys.argv[2] == "--verbose"
    for i in range(20):
        stop = False
        try:
            respond = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, config=types.GenerateContentConfig(tools=[available_funcs] ,system_instruction=instractors.system_prompt),)
            for candidate in respond.candidates:
                messages.append(candidate.content)
                for part in candidate.content.parts:
                    if hasattr(part, "function_call") and part.function_call:
                        stop = True
                        function_call_result = call_function(part.function_call, verbose)
                        if not function_call_result.parts[0].function_response.response:
                            raise Exception("couldn't call the function")
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                        messages.append(function_call_result)
                if stop:
                    break
            if respond.text:
                if verbose:
                    print("User prompt:", sys.argv[1])
                    print("Final response:")
                    print(respond)
                    print("Prompt tokens:", respond.usage_metadata.prompt_token_count)
                    print("Response tokens:", respond.usage_metadata.candidates_token_count)
                else:
                    print("Final response:")
                    print(respond.text)
                
        except Exception as e:
            print(f"Error: {e}")
            break
    else:
        print("Max iterations reached.")
            
    

def call_function(function_call_part, verbose=False):
    str_to_func = {
        "write_file": write_file,
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file
    }
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    if function_call_part.name not in str_to_func:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    else:
        function_call_part.args["working_directory"] = "./calculator"
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": str_to_func[function_call_part.name](**function_call_part.args)},
                )
            ],
        )


if __name__ == "__main__":
    main()