
print("---- Play Fair Cipher Encryption / Decryption ---")
import string

encrypt = bool(int(input("1 for encryption, 0 for decryption: ")))


key = "MONARCHYB"
cipherText = ''

plainText = str(input("Enter Cipher Text For Decryption : ")).strip().replace(" ", "").upper()

rows, columns = 5, 5

key = ''.join(sorted(set(key), key = key.index)).replace('J','I')
alphabets = string.ascii_uppercase.replace('J','')

alphacenerate = key + ''.join(letter for letter in alphabets if letter not in key)
table = [list(alphacenerate[i:i+columns]) for i in range(0,25,columns)]

coupleText = []
switch = True
for i in range(len(plainText)):
    if switch:
        switch = False
        couple = ""
        couple += plainText[i]
        if i+1 < len(plainText):
            if i+1 > len(plainText) or plainText[i] == plainText[i+1]:
                switch = True
                couple += 'X'
                coupleText.append(couple)
            else:
                couple += 'X'
                coupleText.append(couple)
        else:
            switch = True
            couple += plainText[i]
            coupleText.append(couple)

def findIndex(array2d, letter):
    for i, array1d in enumerate(array2d):
        for j, value in enumerate(array1d):
            if letter == value:
                return [i,j]

def encryptDecryptRules(index, mode):
    index1, index2 = findIndex(table, index[0]), findIndex(table, index[1])
    if index1[1] == index2[1]:
        index1[0] = (index1[0] + 1*mode) % len(table)
        index2[0] = (index2[0] + 1*mode) % len(table)
    elif index1[0] == index2[0]:
        index1[1] = (index1[1] + 1*mode) % len(table[0])
        index2[1] = (index2[1] + 1*mode) % len(table[0])
    else:
        index1[1], index2[1] = index2[1], index1[1]
    return index1, index2

for i in coupleText:
    idx1, idx2 = encryptDecryptRules(i,1) if encrypt else encryptDecryptRules(i,-1)
    cipherText += table[idx1[0]][idx1[1]] + table[idx2[0]][idx2[1]]
cipherText = cipherText if encrypt else cipherText.replace("X","")

print("Matrix")
for i in table:
    print(i)
print("couple text with letter-filler(X)")
print(coupleText)
print("Plain Text:", plainText)
print("Cipher Text:", cipherText)