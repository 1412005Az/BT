
n=int(input())
for i in range (0,n):
    print(f'2*{i}={2*i}')

n=int(input('nhập n: '))
if n>10:
    print('nhập số > 10')
else:
    for i in range(2,n,2):
        print(i)
for i in range(80,100):
    if i%2 == 0 and i%3 == 0:
        print(i)
        
n=int(input())
for i in range(0,n):
    if(i%5==0)or(i%7==0):
        print(i)