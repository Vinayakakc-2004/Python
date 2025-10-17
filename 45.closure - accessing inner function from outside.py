def outer():
    print("inside outer")
    def inner():
        print("isnide inner")
    return inner   #this will send address of inner where th function is called
ref=outer()
print(ref)
ref()