import os
from google.genai import types



schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    abs_dir = os.path.abspath(os.path.join(abs_working_dir, directory))

    if not abs_dir.startswith(abs_working_dir):
        return f'Error: Cannot list directory "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(abs_dir):
        return f'Error: "{directory}" is not a directory'

    try:
        dir_str = f""
        files = os.listdir(abs_dir)

        for file in files:
            current_file = os.path.join(abs_dir, file)
            size = os.path.getsize(current_file) 
            is_dir = os.path.isdir(current_file)

            dir_str = dir_str + f"  - {file}: file_size={size} bytes, is_dir={is_dir}\n" 
        
        return dir_str
    except Exception as err:
        return f"Error:{err}"
        

 