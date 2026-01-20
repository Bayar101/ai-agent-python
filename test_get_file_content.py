from functions.get_file_content import get_file_content


def run_test(title, working_dir, file_path):
    print(f"Result for {title}:")
    result = get_file_content(working_dir, file_path)
    for line in result.split("\n"):
        print(f"  {line}")
    print()


if __name__ == "__main__":
    run_test("main.py", "calculator", "main.py")
    run_test("pkg/calculator.py", "calculator", "pkg/calculator.py")
    run_test("/bin/cat", "calculator", "/bin/cat")
    run_test("pkg/does_not_exist.py", "calculator", "pkg/does_not_exist.py")
