import os
from constants import MAX_FILE_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="get file content from the given file_path relative to the working directory,limitting it to 10000 characters and providing file content in string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get content from, relative to the working directory (default is nothing)",
            ),
        },
    ),
)
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        cwd = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(cwd, file_path))
        valid_target_file_path = os.path.commonpath([cwd, target_file_path]) == cwd
        if not valid_target_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file_path, "r") as file:
            content = file.read(MAX_FILE_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_FILE_CHARS} characters]'
        return content
    

    except Exception as e:
        return f"Error: {e}"