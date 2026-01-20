from functions.write_file import write_file


def run_test(title, working_dir, directory, content):
    print(f"Result for {title}:")
    result = write_file(working_dir, directory, content)
    for line in result.split("\n"):
        print(f"  {line}")
    print()


if __name__ == "__main__":
    run_test("lotem.txt", "calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    run_test(
        "pkg/morelorem.txt",
        "calculator",
        "pkg/morelorem.txt",
        "lorem ipsum dolor sit amet",
    )
    run_test(
        "/tmp/temp.txt", "calculator", "/tmp/temp.txt", "this should not be allowed"
    )
