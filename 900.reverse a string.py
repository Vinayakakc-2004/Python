str=input("enter the string")
i=0
newstr=""
while(i<=len(str)-1):
    data=str[i]
    newstr=data+newstr
    i=i+1
print(newstr)
