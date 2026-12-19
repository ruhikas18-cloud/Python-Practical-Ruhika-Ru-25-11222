# Global variable
total_operations = 0


# Recursive Fibonacci
def fibonacci(n):
    global total_operations
    total_operations += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    global total_operations
    total_operations += 1

    if n <= 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum
def recursive_sum(numbers, index=0):
    global total_operations
    total_operations += 1

    if index == len(numbers):
        return 0

    return numbers[index] + recursive_sum(numbers, index + 1)


# Recursive Binary Search
def binary_search(arr, target, low=0, high=None):
    global total_operations
    total_operations += 1

    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)

    else:
        return binary_search(arr, target, mid + 1, high)


# Default argument function
def student_details(name, course="Python"):
    print("Student Name:", name)
    print("Course:", course)


# Keyword argument demonstration
def calculate_bill(price, quantity=1):
    return price * quantity


# Local and global scope
def operation_tracker():
    global total_operations
    local_count = 5

    total_operations += local_count

    print("Local Count:", local_count)
    print("Global Operations:", total_operations)


# Data transformation pipeline
def data_pipeline():
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

    # Remove negative numbers
    clean_numbers = list(filter(lambda x: x >= 0, numbers))

    # Extract even numbers
    even_numbers = list(filter(lambda x: x % 2 == 0, clean_numbers))

    # Apply 10% discount
    discounted = list(map(lambda x: x * 0.90, even_numbers))

    # Square the numbers
    squared = list(map(lambda x: x ** 2, clean_numbers))

    print("Original List:", numbers)
    print("Clean List:", clean_numbers)
    print("Even Numbers:", even_numbers)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


# Main Menu
while True:

    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter number of terms: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

    elif choice == "2":
        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers")
        else:
            print("Factorial:", factorial(n))

    elif choice == "3":
        numbers = list(map(int, input("Enter list numbers: ").split()))

        print("Sum:", recursive_sum(numbers))

    elif choice == "4":
        arr = list(map(int, input("Enter sorted numbers: ").split()))
        target = int(input("Enter number to search: "))

        result = binary_search(arr, target)

        if result == -1:
            print("Element not found")
        else:
            print("Element found at index:", result)

    elif choice == "5":
        student_details("Ruhika")
        student_details("Ruhika", "Data Science")

        print("Bill:", calculate_bill(quantity=3, price=500))

    elif choice == "6":
        operation_tracker()

    elif choice == "7":
        data_pipeline()

    elif choice == "8":
        print("Total Operations:", total_operations)
        print("Program Ended")
        break

    else:
        print("Invalid Choice")