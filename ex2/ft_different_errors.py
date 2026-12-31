def garden_operations(operation_number) -> None:
    if operation_number == 0:
        try:
            num: int = int(operation_number)
        except ValueError as e:
            print(f"Caught {e}")

    elif operation_number == 1:
        try:
            num: int = 1/0
        except ZeroDivisionError as e:
            print(f"Caught {e}")

    elif operation_number == 2:
        try:
            open("file/not/found.txt", "r")
        except FileNotFoundError as e:
            print(f"Caught {e}")

    elif operation_number == 3:
        try:
            num: str = "test" + 5
        except TypeError as e:
            print(f"Caught {e}")
    else:
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    print("Testing operation 0...")
    garden_operations(0)
    print("Testing operation 1...")
    garden_operations(1)
    print("Testing operation 2...")
    garden_operations(2)
    print("Testing operation 3...")
    garden_operations(3)
    print("Testing operation 4...")
    garden_operations(4)
    print("Operation completed successfully")
    print("\nAll error types testes successfully")
