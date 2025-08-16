import os

def write_file(working_directory, file_path, content):
    try:
        path = os.path.join(working_directory, file_path)
    except Exception as x:
        return str(x)
    if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.exists(path):
        return finish(path, content)
    dir = os.path.dirname(path)
    return finish(path, content)



def finish(file_path, content):
    with open(file_path, "w") as f:
        f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'