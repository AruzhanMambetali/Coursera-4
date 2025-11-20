def exercise1():
    filename = input("Enter filename: ")
    with open(filename, 'w') as f:
        while True:
            line = input()
            if line == "":
                break
            f.write(line + "\n")
    print(f"Data written to {filename}")


def exercise2():
    while True:
        filename = input("Enter filename: ")
        try:
            with open(filename, 'r') as f:
                contents = f.read()
            break
        except FileNotFoundError:
            print("File does not exist, try again.")

    search_string = input("Enter string to search: ")
    count = contents.count(search_string)
    print(f"The string '{search_string}' appears {count} times.")


def option1_task1():
    with open("input.txt", 'r') as f:
        a = int(f.readline())
        b = int(f.readline())

    with open("output.txt", 'w') as f:
        f.write(str(a + b) + "\n")
    print("Result written to output.txt")


def option1_task2():
    with open("input.txt", 'r') as f:
        text = f.readline().strip()

    with open("output.txt", 'w') as f:
        f.write(text[::-1] + "\n")
    print("Reversed string written to output.txt")



def main():
    while True:
        print("\n=== MENU ===")
        print("1. Exercise 1")
        print("2. Exercise 2")
        print("3. Option 1 - Task 1 (sum of 2 integers, each on new line)")
        print("4. Option 1 - Task 2 (reverse string)")
        print("0. Exit")

        choice = input("Choose task: ")

        if choice == "1":
            exercise1()
        elif choice == "2":
            exercise2()
        elif choice == "3":
            option1_task1()
        elif choice == "4":
            option1_task2()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()


