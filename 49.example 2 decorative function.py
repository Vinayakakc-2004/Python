def print_msg():
    msg="hello everyone"
    return msg
def outer(print1):
    print("entering outer")
    def inner():
        print("entering inner")
        msg2=print1()
        new_v=msg2.upper()
        print(new_v)
        print("leaving inner")
    return inner
ref=outer(print_msg)
ref()