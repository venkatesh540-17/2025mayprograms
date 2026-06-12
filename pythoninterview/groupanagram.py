arr=["cat","act","tac","mat","atm","tam"]
res={}
for word in arr:
    key="".join(sorted(word))
    res.setdefault(key,[]).append(word)
print(res)


