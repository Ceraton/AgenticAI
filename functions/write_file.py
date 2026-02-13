import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes file content in a specified directory relative to the working directory, overriding file string contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="String data that is used to write into the file's contents"
            )
        },
    ),
)

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory) # Absolute Working Directory
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path)) # Remove double slashes
    valid_target_path = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    MAX_CHARS = 10000

    if not valid_target_path:
        print(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
    elif os.path.isdir(target_dir) or not target_dir:
        print(f'Error: Cannot write to "{file_path}" as it is a directory')
    else:
        try:
            with open(target_dir, "w") as f:
                file_content_string = f.write(content)
            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
)
        except:
            raise Exception("Error: Something went wrong.")
