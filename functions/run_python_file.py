import os, subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Writes file content in a specified directory relative to the working directory, overriding file string contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Arguments to run in subprocess.run() that would pipe towards running a program"
            )
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory) # Absolute Working Directory
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path)) # Remove double slashes
    valid_target_path = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    output = ""

    if not valid_target_path:
        print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
    elif not os.path.isfile(target_dir) or not target_dir:
        print(f'Error: "{file_path}" does not exist or is not a regular file')
    elif not file_path.endswith(".py"):
        print(f'Error: "{file_path}" is not a Python file')
    else:
        try:
            command = ["python", target_dir]
            completed_progress = subprocess.run(args=command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
            if completed_progress.returncode != 0:
                output += f"Process exited with code {completed_progress.returncode}"
            elif not completed_progress.stderr and not completed_progress.stdout:
                output += f"No output produced"
            else:
                output += f"STDOUT: {completed_progress.stdout}\nSTDERR: {completed_progress.stderr}"
            print(output)
        except Exception as e:
            print(f"Error: executing Python file: {e}")