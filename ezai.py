def reverse_bits(n):
    binary = bin(n)[2:]
    reversed_binary = binary[::-1]
    return int(reversed_binary, 2)
num = int(input("Enter your original number: "))
print("Reversed Number:", reverse_bits(num))