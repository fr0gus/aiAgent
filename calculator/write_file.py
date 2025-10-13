import os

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