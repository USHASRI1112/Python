def is_palindrome(number: int) -> bool:
	if number < 0:
		return False

	number_text = str(number)
	return number_text == number_text[::-1]


if __name__ == "__main__":
	sample = int(input("Enter a number: "))
	if is_palindrome(sample):
		print("Palindrome")
	else:
		print("Not a palindrome")
