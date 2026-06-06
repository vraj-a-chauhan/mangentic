import os
from google.genai import types
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the provided string content to the given file_path relative to the working directory providing status of file writting as string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write content to, relative to the working directory (default is nothing)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Optional arguments needed to run the python program.",
            ),
        },
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        cwd = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(cwd, file_path))
        valid_target_file_path = os.path.commonpath([cwd, target_file_path]) == cwd
        if not valid_target_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        with open(target_file_path, "w") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"