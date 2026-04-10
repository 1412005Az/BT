# Nhập danh sách số nguyên
list = list(map(int, input("Nhập các số nguyên (cách nhau bởi dấu cách): ").split()))
print("Danh sách ban đầu:", list)

# 1. Loại bỏ số lẻ
list = [x for x in list if x % 2 == 0]
print("Sau khi loại bỏ số lẻ:", list)

# 2. Tách thành L1 (dương) và L2 (âm)
L1 = [x for x in list if x > 0]
L2 = [x for x in list if x < 0]
print("Danh sách số dương (L1):", L1)
print("Danh sách số âm (L2):", L2)

# 3. Sắp xếp
L1.sort()
L2.sort(reverse=True)
print("L1 sau khi sắp xếp tăng dần:", L1)
print("L2 sau khi sắp xếp giảm dần:", L2)

# 4. Thêm số 0
L1.insert(0, 0)
L2.append(0)
print("L1 sau khi thêm 0 vào đầu:", L1)
print("L2 sau khi thêm 0 vào cuối:", L2)

# 5. Nối danh sách
new_list = L2 + L1
print("Danh sách sau khi nối (L2 trước, L1 sau):", new_list)

# 6. Loại bỏ phần tử trùng
result = []
for x in new_list:
    if x not in result:
        result.append(x)

print("Danh sách sau khi loại bỏ trùng:", result)