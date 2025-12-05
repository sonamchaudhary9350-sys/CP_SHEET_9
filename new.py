#calculate the longest palindrome length of the string
a=input()
count1=0
for i in range (len(a)):
    for j in range(i+1,len(a)+1):
        b=a[i:j]
        c=b[::-1]
        if b==c:
            if len(b)>count1:
                count1=len(b)
print(count1)