import math

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Calculation history
history = []


# Calculator Functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return math.pow(a, b)


def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Cannot find square root of negative number")
    return math.sqrt(a)


def logarithm(a):
    return math.log(a)


def sine(a):
    return math.sin(math.radians(a))


def cosine(a):
    return math.cos(math.radians(a))


def tangent(a):
    return math.tan(math.radians(a))


# Main Calculator
def calculator():

    while True:

        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Tangent")
        print("11. View History")
        print("12. Exit")

        try:

            choice = int(input("Enter your choice: "))

            if choice == 12:
                print("Exiting Calculator...")
                break

            if choice == 11:
                print("\nCalculation History:")
                for item in history:
                    print(item)
                continue

            if choice < 1 or choice > 10:
                print("Invalid choice")
                continue

            if choice in [6, 7, 8, 9, 10]:

                a = float(input("Enter a number: "))

                if choice == 6:
                    result = square_root(a)
                    expression = f"sqrt({a})"

                elif choice == 7:
                    result = logarithm(a)
                    expression = f"log({a})"

                elif choice == 8:
                    result = sine(a)
                    expression = f"sin({a})"

                elif choice == 9:
                    result = cosine(a)
                    expression = f"cos({a})"

                else:
                    result = tangent(a)
                    expression = f"tan({a})"

            else:

                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == 1:
                    result = add(a, b)
                    expression = f"{a} + {b}"

                elif choice == 2:
                    result = subtract(a, b)
                    expression = f"{a} - {b}"

                elif choice == 3:
                    result = multiply(a, b)
                    expression = f"{a} * {b}"

                elif choice == 4:
                    result = divide(a, b)
                    expression = f"{a} / {b}"

                elif choice == 5:
                    result = power(a, b)
                    expression = f"{a} ** {b}"

            # Check result
            if not math.isfinite(result):
                raise OverflowError("Result is too large")

        except ValueError:
            print("Error: Please enter valid numbers.")

        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

        except OverflowError:
            print("Error: Calculation overflow occurred.")

        except NegativeSqrtError as e:
            print("Custom Error:", e)

        except (ValueError, OverflowError) as e:
            print("Math Error:", e)

        else:
            print("Result:", result)

            history.append({
                "Expression": expression,
                "Result": result
            })

        finally:
            print("Audit Status: Calculation attempt completed.")
            print("Valid calculations stored:", len(history))


# Run Calculator
calculator()