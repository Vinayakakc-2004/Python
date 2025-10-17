str=input("enter the string")
newstr=""
i=0
while(i<=len(str)-1):
    data=str[i]
    if(data!= " "):
        newstr=newstr+data
    i=i+1
print(newstr)

