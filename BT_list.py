import math
def nguyento(n):
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return False
    return True
# Bài 1: Tính tổng các phần tử trong list
_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
tong = sum(_list)
print("Tổng =", tong)

# Bài 2: Tính tích các phần tử trong list
_list = [1, 2, 3, 4, 5]
tich = 1
for x in _list:
    tich *= x
print("Tích =", tich)

# Bài 3: Tách list thành số chẵn và số lẻ
_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
chan = [x for x in _list if x % 2 == 0]
le = [x for x in _list if x % 2 != 0]
listnhan2 = [x*2 for x in _list]
listnguento = [i for i in _list if nguyento(i)]
print("List chẵn:", chan)
print("List lẻ:", le)
print("List nhân 2:", listnhan2)
print("Số nguyên tố: ", listnguento)

# Bài 4: Lấy phần tử ở vị trí thứ 2 và 3
_list = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
_new = _list[2:4]
print("Danh sách mới:", _new)

# Bài 5: Thêm phần tử để tạo list mới
_list = ['zero', 'three']
_new = ['zero', 'one', 'two', 'three']
print("Danh sách mới:", _new)

# Bài 6: Đếm số chuỗi thỏa mãn điều kiện
_list = ['abc', 'xyz', 'aba', '1221', 'ii', 'ii2', '5hy5']
n = 4
dem = 0
for s in _list:
    if len(s) >= n and s[0] == s[-1]:
        dem += 1
print("Số chuỗi thỏa mãn điều kiện:", dem)

# Bài 7: Loại bỏ phần tử trùng lặp
_list = ['abc', 'xyz', 'abc', '12', 'ii', '12', '5a']
_new = []
for x in _list:
    if _list.count(x) == 1:   # chỉ giữ phần tử xuất hiện đúng 1 lần
        _new.append(x)
print("List mới sau khi loại bỏ trùng:", _new)

# Bài 8: Lấy số lớn nhất trong list
_list = [11, 2, 23, 45, 6, 9]
print("Số lớn nhất:", max(_list))

# Bài 9: Lấy số nhỏ nhất trong list
print("Số nhỏ nhất:", min(_list))

# Bài 10: Copy một list sang list mới
_list = [1, 2, 3, 4, 5]
_new = _list.copy()
print("List gốc:", _list)
print("List copy:", _new)

# Bài 11: Nhập n và tìm các từ có độ dài lớn hơn n
_list = ['abc', 'xyz', 'aba', '1221', 'ii', 'ii2', '5hy5']
n = int(input("Nhập số n: "))
_new = [s for s in _list if len(s) > n]
print("Các từ có độ dài lớn hơn", n, ":", _new)
