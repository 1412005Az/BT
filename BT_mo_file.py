import os
# mở file
f = open("vanban.txt")
#đọc bộ file
str = f.read(20)
#in kết quả
print(str)

# mở file
t = open("vanban2.txt", "a")
#đọc bộ file
ste = "Mã SV: 0002\nHọ tên: Nguyễn Văn B\n Ngày sinh: 27/03/2005\n"
#in kết quả
t.write(ste)
