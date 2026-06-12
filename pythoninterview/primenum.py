num=2
count=0
while count<5:
    isprime=True
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            isprime=False
            break
    if isprime:
        print(num)
        count+=1
    num+=1
