print("---- OTP Cipher Encryption ----")

import random
random.seed(42)

plainText = str(input("Enter Plain Text For Encryption : "))
cipherText = ''
plainText = (plainText.strip().replace(" ", "")).upper()
lowerAscii, upperAscii = ord('A'), ord('Z')

key = ''.join([chr(random.randint(lowerAscii, upperAscii)) for i in range(len(plainText))])

for p, k in zip(plainText, key):
    addition = ((ord(p) - lowerAscii) + (ord(k) - lowerAscii)) % 26
    
    cipherText += chr(addition + lowerAscii)

print("Plain Text:", plainText)
print("Cipher Text:", cipherText)