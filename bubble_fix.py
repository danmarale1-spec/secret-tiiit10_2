# bubble_fix.py — сортировка пузырьком (исправленная версия bubble.cpp)

arr = [64, 34, 34, 25, 61, 12, 22, 11, 90, 42, 99]
n = len(arr)

print("Original: ", end="")
for x in arr:
    print(x, end=" ")
print()

for i in range(n - 1):
    for j in range(n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Output: ", end="")
for x in arr:
    print(x, end=" ")
print()
