print("---- Rail Fence Cipher Decryption ----")

cipherText = str(input("Enter Cipher Text For Decryption : ")).strip().replace(" ", "").upper()
key = 3

def zigZagIndexGenerator(key, length):
    x = list(range(0, key))
    j = 0
    increment = -1
    
    for i in range(length):
        if j == len(x) - 1 or j == 0:
            increment *= -1
        yield x[j]
        j += increment

zigZagIndex = list(zigZagIndexGenerator(key, len(cipherText)))

rail_counts = [0] * key
for rail in zigZagIndex:
    rail_counts[rail] += 1

rails = []
start = 0
for count in rail_counts:
    rails.append(list(cipherText[start:start + count]))
    start += count

plainText = ''
for rail_num in zigZagIndex:
    plainText += rails[rail_num].pop(0)

print("Cipher Text:", cipherText)
print("Plain Text:", plainText)