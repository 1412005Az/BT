import os
#bài 1
n = int(input())
f=open("vanban.txt", "r")
for i in range(n):
    s=f.readline()
    print(s)
#bài 2
# Ghi văn bản vào tập tin
f = open("vanban.txt", "w")
f.write("Đây là đoạn văn bản được ghi vào tập tin.\nChúc bạn học Python vui vẻ!")

# Đọc và hiển thị nội dung từ tập tin
f=open("vanban.txt", "r")
noi_dung = f.read()
print("Nội dung trong tập tin:")
print(noi_dung)
#bài 3
# Tạo và ghi nội dung vào file demo_bile1.txt
f=open("demo_bile1.txt", "w")
f.write("Thuc \n hanh \n voi \n bile\n IO\n")

# Đọc nội dung từ file
f=open("demo_bile1.txt", "r") 
noi_dung = f.read()

# a) In ra màn hình nội dung file trên một dòng
print("Nội dung trên một dòng:")
print(noi_dung.replace("\n", " "))

# b) In ra màn hình nội dung file theo từng dòng
print("\nNội dung theo từng dòng:")
f=open("demo_bile1.txt", "r")
for dong in f:
    print(dong.strip())
#bài 4
ten=input('nhập tên: ')
tuoi=input('nhập tuổi: ')
email=input('nhập email: ')
f=open ('setInfor.txt', 'w+')
f.write(f'Tên:{ten}\n Tuoi:{tuoi}\n Email:{email}\n')
