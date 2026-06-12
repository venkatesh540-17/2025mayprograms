str="a1b2c3"
num=""
alp=""

for n in str:
    if n.isdigit():
        num+=n
    else:
        alp+=n
print(alp+num)