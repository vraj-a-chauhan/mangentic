# calculator/pkg/render.py

import json # Import the json module for JSON formatting


def format_json_output(expression: str, result: float, indent: int = 2) -> str:
    # Convert float result to int if it's an integer to avoid .0 in output
    if isinstance(result, float) and result.is_integer():
        result_to_dump = int(result)
    else:
        result_to_dump = result

    # Create a dictionary for JSON output
    output_data = {
        "expression": expression,
        "result": result_to_dump,
    }
    # Convert the dictionary to a JSON formatted string
    return json.dumps(output_data, indent=indent)