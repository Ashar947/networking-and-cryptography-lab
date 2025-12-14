print("--- Caesar Cipher Decryption---")

cipherText = str(input("Enter Cipher Text For Decryption : ")).upper()
key = int(input("Enter Shift Key: "))

data = {
    "A": 0, "B": 1, "C": 2, "D": 3, "E": 4, "F": 5, "G": 6, "H": 7, "I": 8,
    "J": 9, "K": 10, "L": 11, "M": 12, "N": 13, "O": 14, "P": 15, "Q": 16,
    "R": 17, "S": 18, "T": 19, "U": 20, "V": 21, "W": 22, "X": 23, "Y": 24, "Z": 25
}

values = {}
for letter, num in data.items():
    values[num] = letter


decryptedText = ''
for char in cipherText:
    if char in data:
        original_pos = data[char]
        shifted_pos = (original_pos - key) % 26
        decryptedText += values[shifted_pos]
    else:
        decryptedText += char

print(f"Cipher Text: {cipherText}")
print(f"Decrypted Text: {decryptedText}")