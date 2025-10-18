import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with the provided arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Arguments to pass to the Python file.",
                ),
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file = os.path.abspath(os.path.join(abs_working_dir, file_path))

    if not abs_working_dir in abs_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file):
        return f'Error: File "{file_path}" not found.'

    if not abs_file[-3:] == ".py":
        return f'Error: "{file_path}" is not a Python file.'

    try:
        complete_process = subprocess.run(["python", abs_file, *args],  timeout=30, capture_output=True, text=True)

        if complete_process.stdout == '' and complete_process.stderr == '':
            return "No output produced"

        return_string = f"STDOUT: {complete_process.stdout}\nSTDERR:{complete_process.stderr}\n"

        if complete_process.returncode:
            return_string = return_string + f"Process exited with code {complete_process.returncode}"

        return return_string
    except Exception as err:
        return f"Error:{err}"
