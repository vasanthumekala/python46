try:
	num = int(input("Enter a number: "))
	factorial = 1
	i = 1

	if num < 0:
		print("Factorial is not possible for negative numbers.")
	elif num == 0:
		print("Factorial of 0 is 1")
	else:
		while i <= num:
			factorial = factorial * i
			i = i + 1
		print("Factorial of", num, "is", factorial)
except ValueError:
	print("Please enter only a whole number.")
