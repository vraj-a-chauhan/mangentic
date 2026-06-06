
from functions.get_file_content import get_file_content

def print_test(filename, result):
    print(f"{filename} length: {len(result)} \n{filename} truncated: {'truncated' in result}")
          
def test():
    print_test("lorem.txt", get_file_content("calculator", "lorem.txt"))
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    test()