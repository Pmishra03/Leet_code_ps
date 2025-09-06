num1 = [1, 2, 3]
num2 = [8, 9, 6, 7]
n = len(num1)
m = len(num2)

num1.extend(num2)
num1.sort()
print(f"the number of element in num1 is: {n} and the number of element in num2 is: {m}")

print(num1)
