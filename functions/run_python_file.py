import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the given file_path Python file relative to the working directory,with optinal args parameters to help in the run of the program",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get content from, relative to the working directory (default is nothing)",
            ),
             "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="File path to get content from, relative to the working directory (default is nothing)",
            ),
        },
    ),
)
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        cwd = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(cwd, file_path))
        valid_target_file_path = os.path.commonpath([cwd, target_file_path]) == cwd
        if not valid_target_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist:'
        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file_path]
        if args!= None and len(args) > 0 :
            command.extend(args)
        process_res = subprocess.run(command,text=True,timeout=30,capture_output=True)
        output_str = ""
        if process_res.returncode != 0:
            output_str+=f"Process exited with code {process_res.returncode}\n"
        if process_res.stdout == None and process_res.stderr == None:
            output_str+="No output produced"
        else:
            output_str+=f"STDOUT: {process_res.stdout}\nSTDERR: {process_res.stderr}"
        return output_str
    except Exception as e:
        return f"Error: executing Python file: {e}"