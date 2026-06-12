word  = "venkatesh"
result={}
for char in word:
    result[char]=result.get(char,0)+1
print(result)