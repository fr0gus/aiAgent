import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="List contents of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "filePath": types.Schema(
                type=types.Type.STRING,
                description="The file to list contents of, relative to the working directory.",
            ),
        },
    ),
)

def get_file_content(working_directory, filePath): 
    MAX_CHAR = 10000
    abs_working_dir = os.path.abspath(working_directory)
    abs_file = os.path.abspath(os.path.join(abs_working_dir, filePath))

    if not abs_file.startswith(abs_working_dir):
        return f'Error: Cannot read "{filePath}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_file):
        return f'Error: File not found or is not a regular file: "{filePath}"'

    try:
        file_content_string = ""
        with open(abs_file, "r") as f:
            file_content_string = f.read()
            
        if len(file_content_string) > MAX_CHAR:
            file_content_string = file_content_string[0:MAX_CHAR+1] + f'\n[...File "{filePath}" truncated at 10000 characters]'

        return file_content_string
    except Exception as err:
        return f"Error:{err}"

    

