import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    try:
        path = os.path.join(working_directory, file_path)
    except Exception as x:
        return str(x)
    if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(path):
        return f'Error: File "{file_path}" not found.'
    if not path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        resulte = subprocess.run(["python3", file_path] + args, capture_output=True, text=True, timeout=30, cwd=working_directory)
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    if resulte.returncode != 0:
        return f"STDOUT:\n{resulte.stdout}\nSTDERR:\n{resulte.stderr}\nProcess exited with code {resulte.returncode}"
    if resulte.stdout == "" and resulte.stderr == "":
        return "No output produced."
    return f"STDOUT:\n{resulte.stdout}\nSTDERR:\n{resulte.stderr}"