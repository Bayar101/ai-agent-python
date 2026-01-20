from functions.get_files_info import get_files_info


def run_test(title, working_dir, directory):
    print(f"Result for {title}:")
    result = get_files_info(working_dir, directory)
    for line in result.split("\n"):
        print(f"  {line}")
    print()


if __name__ == "__main__":
    run_test("current directory", "calculator", ".")
    run_test("'pkg' directory", "calculator", "pkg")
    run_test("'/bin' directory", "calculator", "/bin")
    run_test("'../' directory", "calculator", "../")
