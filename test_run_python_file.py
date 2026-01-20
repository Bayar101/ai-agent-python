from functions.run_python_file import run_python_file


def run_test(title, working_dir, file_path, args=None):
    print(f"Result for {title}:")
    result = run_python_file(working_dir, file_path, args)
    for line in result.split("\n"):
        print(f"  {line}")
    print()


if __name__ == "__main__":
    run_test("main.py (usage)", "calculator", "main.py")
    run_test("main.py (calculation)", "calculator", "main.py", ["3 + 5"])
    run_test("tests.py", "calculator", "tests.py")
    run_test("../main.py", "calculator", "../main.py")
    run_test("nonexistent.py", "calculator", "nonexistent.py")
    run_test("lorem.txt", "calculator", "lorem.txt")
