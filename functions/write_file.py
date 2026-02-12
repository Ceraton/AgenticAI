import os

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
