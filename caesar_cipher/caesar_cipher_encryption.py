print("--- Caesar Cipher Encryption ---")

plainText = str(input("Enter Plain Text For Encryption : ")).upper()
key = int(input("Enter Shift Key: "))
cipherText = ''

data = {
    "A": 0, "B": 1, "C": 2, "D": 3, "E": 4, "F": 5, "G": 6, "H": 7, "I": 8,
    "J": 9, "K": 10, "L": 11, "M": 12, "N": 13, "O": 14, "P": 15, "Q": 16,
    "R": 17, "S": 18, "T": 19, "U": 20, "V": 21, "W": 22, "X": 23, "Y": 24, "Z": 25
}

values = {}
for letter, num in data.items():
    values[num] = letter

for char in plainText:
    if char.upper() in data: 
        original_pos = data[char.upper()]
        
        shifted_pos = (original_pos + key) % 26
        
        encrypted_char = values[shifted_pos]
        
        if char.isupper():
            cipherText += encrypted_char
        else:
            cipherText += encrypted_char.lower()
    else:
        cipherText += char

print(f"Plain Text:  {plainText}")
print(f"Cipher Text: {cipherText}")

