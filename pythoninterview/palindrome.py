str="madam"
start=0
end=len(str)-1
ispalindrome=True
while start<end:
    if str[start]!=str[end]:
        ispalindrome=false
        break
    start+=1
    end-=1
if ispalindrome:
    print("palindrome")
else:
    print("no palindrome")
