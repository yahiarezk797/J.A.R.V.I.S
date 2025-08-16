import os
from . import config
    
def get_file_content(working_directory, file_path):
    try:
        path = os.path.join(working_directory, file_path)
    except Exception as x:
        return str(x)
    if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(path, "r") as f:
            content = f.read(config.max_char)
            if len(f.read()) > config.max_char:
                return content + f'[...File "{file_path}" truncated at 10000 characters]'
        return content
    except Exception as x:
        return str(x)