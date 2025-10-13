import os

def get_file_content(working_directory, file_path): 
    MAX_CHAR = 10000
    abs_working_dir = os.path.abspath(working_directory)
    abs_file = os.path.abspath(os.path.join(abs_working_dir, file_path))

    if not abs_file.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        file_content_string = ""
        with open(abs_file, "r") as f:
            file_content_string = f.read()
            
        if len(file_content_string) > MAX_CHAR:
            file_content_string = file_content_string[0:MAX_CHAR+1] + f'\n[...File "{file_path}" truncated at 10000 characters]'

        return file_content_string
    except Exception as err:
        return f"Error:{err}"

    

