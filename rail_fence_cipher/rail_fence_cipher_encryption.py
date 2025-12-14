print("---- Rail Fence Cipher Encryption ----")

plainText = str(input("Enter Plain Text For Encryption : ")).strip().replace(" ", "").upper()
key = 3
cipherText = ''

def zigZagIndexGenerator(key, length):
    x = list(range(0, key))
    j = 0
    increment = -1
    
    for i in range(length):
        if j == len(x) - 1 or j == 0:
            increment *= -1
        yield x[j]
        j += increment

zigZagIndex = list(zigZagIndexGenerator(key, len(plainText)))

paired_chars = list(zip(plainText, zigZagIndex))
sorted_pairs = sorted(paired_chars, key=lambda x: x[1])

cipherText = ''.join([char for char, rail in sorted_pairs])

print("Plain Text:", plainText)
print("Cipher Text:", cipherText)