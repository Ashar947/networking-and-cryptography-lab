import numpy as np
print("--- Hill Cipher ---")

key = "HELL"
cipherText = ''
plainText = str(input("Enter Plain Text For Encryption : ")).strip().replace(" ", "").upper()

cnvtNum = lambda char: ord(char) - ord('A')
cnvtChr = lambda Num: chr(Num + ord('A'))
column = int(len(key)**(1/2))
lengthPt = len(plainText)

arrayKey = np.array(list(map(cnvtNum, list(key)))).reshape(-1, column)
plainText += 'X' * (((lengthPt // column) + 1) * column - lengthPt if (lengthPt % column != 0) else 0)

length = len(plainText) // column
row = column

pttlist = list(map(cnvtNum, list(plainText)))
arrayPt = np.array(pttlist).reshape(length, row, 1)

for i in range(length):
    arrayPt[i] = np.matmul(arrayKey, arrayPt[i]) % 26

cipherText = "".join(list(map(cnvtChr, arrayPt.reshape(1, -1)[0])))

print("Plain Text:", plainText[:lengthPt])
print("Cipher Text:", cipherText)