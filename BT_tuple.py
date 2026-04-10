# Bài 1
_tuple = ('a', 'b', 'd', 'e')
# Chuyển sang list
temp = list(_tuple)
# Thêm 'c' vào vị trí index 2
temp.insert(2, 'c')
# Chuyển lại thành tuple
new_tuple = tuple(temp)
print("Tuple mới:", new_tuple)

# Bài 2
_tuple = ('ab', 'b', 'e', 'c', 'd', 'e', 'ab')

new_list = []

for item in _tuple:
    if _tuple.count(item) == 1:
        new_list.append(item)

new_tuple = tuple(new_list)

print("Tuple mới:", new_tuple)