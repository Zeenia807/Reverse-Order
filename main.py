def main():
    try:
        number = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    digits = len(str(abs(number)))
    print(f"The number {number} has {digits} digit{'s' if digits != 1 else ''}.")


if __name__ == "__main__":
    main()
