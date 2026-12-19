while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check")
    print("2. Prime Factors")
    print("3. Armstrong Number")
    print("4. Palindrome Number")
    print("5. GCD and LCM")
    print("6. Number Pyramid")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter a number: "))
        if n > 1:
            for i in range(2, n):
                if n % i == 0:
                    print("Not a Prime Number")
                    break
            else:
                print("Prime Number")
        else:
            print("Not a Prime Number")

    elif choice == "2":
        n = int(input("Enter a number: "))
        print("Prime factors:")
        for i in range(2, n + 1):
            while n % i == 0:
                print(i, end=" ")
                n //= i
        print()

    elif choice == "3":
        n = int(input("Enter a number: "))
        temp = n
        total = 0
        power = len(str(n))
        while temp > 0:
            digit = temp % 10
            total += digit ** power
            temp //= 10
        if total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

    elif choice == "4":
        n = input("Enter a number: ")
        if n == n[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == "5":
        import math
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd else 0
        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == "6":
        rows = int(input("Enter number of rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == "7":
        print("Program Ended")
        break

    else:
        print("Invalid choice")
        continue