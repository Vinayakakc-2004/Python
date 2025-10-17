def outer():
    print("entering outer")
    def inner():
        print("entering inner")
        print("processing")
        print("leaving inner")
    print("calling inner")
    inner()
    print("leaving outer")
outer()
print("ended")