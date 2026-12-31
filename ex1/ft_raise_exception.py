def input_temperature(temp_str: str) -> int:
    temp: int = int(temp_str)
    if (temp < 0):
        raise Exception(f"{temp}°C is too cold for plants (min 0°C)")
    if (temp > 40):
        raise Exception(f"{temp}°C is too hot for plants (max 40°C)")
    return temp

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
    
    try:
        print()
        temp = "100"
        print(f"Input data is '{temp}'")
        input_temperature(temp)
        print(f"Temperature is now {temp}°C")

    except Exception as e:
        print(f"Caught input_temperature error: {e}")

    try:
        print()
        temp = "-50"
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
