def outer():
    print("entering outer")
    def inner():
        print("entering inner")
        print("processing")
        print("leaving inner")
    return inner
ref=outer()
print("after executing outer")
ref()
print("after executing inner using ref")