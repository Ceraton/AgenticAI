import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads file content in a specified directory relative to the working directory, providing file string contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory) # Absolute Working Directory
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path)) # Remove double slashes
    valid_target_path = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    MAX_CHARS = 10000
    content = ""

    if not valid_target_path:
        print(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
    elif not os.path.isfile(target_dir) or not target_dir:
        print(f'Error: File not found or is not a regular file: "{file_path}"')
    else:
        try:
            with open(target_dir, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                if f.read(1):
                    content += f'[...File \"{file_path}\" truncated at {MAX_CHARS} characters]'
            print(file_content_string)
        except:
            raise Exception("Error: Something went wrong.")
    print("\n")