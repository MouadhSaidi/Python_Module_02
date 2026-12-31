def input_temperature(temp_str: str) -> int:
    return (int(temp_str))


def test_temperature() -> None:
    try:
        temp: str = "25"
        print(f"Input data is '{temp}'")
        input_temperature(temp)
        print(f"Temperature is now {temp}°C")

    except Exception as e:
        print(f"Caught input_temperature error: {e}")

    try:
        print()
        temp = "abc"
        print(f"Input data is '{temp}'")
        input_temperature(temp)
        print(f"Temperature is now {temp}°C")

    except Exception as e:
        print(f"Caught input_temperature error: {e}")

    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()

    test_temperature()
