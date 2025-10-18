import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description='Writes content to a file, related to the working directory.',
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            'working_directory': types.Schema(
                type=types.Type.STRING,
                description="The working directory of the file to write.",
            ),
           'file_path': types.Schema(
                type=types.Type.STRING,
                description="The path of the file to write.",
            ),
            'content': types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file."
            )
        }
    )
)

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file = os.path.join(abs_working_dir, file_path)

    if not abs_working_dir in abs_file:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        with open(abs_file, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as err:
        return f"Error:{err}"