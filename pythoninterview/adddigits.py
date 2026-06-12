nums=[123,44,55,666]
result=[]
for num in nums:
    n=str(num)
    res=0
    for nu in n:
        res+=int(nu)
    result.append(res)
print(result)