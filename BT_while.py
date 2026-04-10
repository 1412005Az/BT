#Bài 1
tich=1
dem=0
while dem < 10:
    dem += 1
    tich *= dem
print(tich)
#Bài 2
n=0
while True:
    n=int(input('nhập n > 0: '))
    if n > 0:
        break
#Tính giai thừa n
gt=1
for i in range(1,n+1):
    gt*=i
print(f'{n}!={gt}')
#Bài 3
n = int(input("Nhập số nguyên dương n: "))
if n <= 1:
    print("Không phải số nguyên tố.")
else:
    i = 2
    is_prime = True
    while i <= n // 2:
        if n % i == 0:
            is_prime = False
            break
        i += 1
    if is_prime:
        print("Đây là số nguyên tố.")
    else:
        print("Không phải số nguyên tố.")
#Bài 4
n = int(input("Nhập số nguyên n: "))
i = 0
tong = 0
while i < n:
    if i % 2 == 0:
        tong += i
    i += 1
print("Tổng các số chẵn nhỏ hơn", n, "là:", tong)