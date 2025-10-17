str=input("enter the string")
i=0
newstr=""
while(i<=len(str)-1):
    data=str[i]
    asciiv=ord(data)
    if(asciiv>=65 and asciiv<=90):
        newchar=asciiv+32
        convchar=chr(newchar)
        newstr=newstr+convchar
    else:
        newchar = asciiv - 32
        convchar = chr(newchar)
        newstr = newstr + convchar
    i=i+1
print(newstr)
