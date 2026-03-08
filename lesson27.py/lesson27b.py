def Oddoccurringnumbers(arr):
    freq = {}

    for num in arr:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

    print("\nOdd occurring numbers are: ")

    for key in freq:
        if freq[key] % 2 != 0:
            print(key)

arr = []

n = int(input("Enter array size: "))

for i in range(n):
    num = int(input("Enter number: "))
    arr.append(num)

Oddoccurringnumbers(arr)