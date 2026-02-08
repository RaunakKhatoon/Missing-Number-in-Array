def only_num(arr):
    len1=len(arr)
    xor1=0
    xor2=0
    for j in arr:
        xor1=(j^xor1)
    for i in range(0,len1+1):
        xor2=(i^xor2)
    c=xor1^xor2
    return ("THE MISSING NUMBER IS==",c)
        
n=int(input('ENTER NO. OF N DISTINCT NUMBERS TO PUT IN ARRAY')) #asking the user for n distinct numbers to put in array
arr=[]         
print("YOU CAN ADD NUMBERS FROM 0 TO",  n)
for i in range(n):
        items=int(input('Enter numbers'))
        arr.append(items)
result=only_num(arr)
print(result)

