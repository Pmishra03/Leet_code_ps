def cube():
    n = int(input("Enter the number: "))
    total_sum = 0
    for i in range(1, n+1):
        total_sum += i**3
    print(f"The Sum of cubes of {n} is {total_sum}")

cube()
