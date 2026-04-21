a = int(input("Nhập số a: "))
b = int(input("Nhập số b: "))

if 0 <= a <= 2 and 0 <= b <= 2:
    if a == b:
        print("HOA")
    elif (a == 0 and b == 1) or (a == 1 and b == 2) or (a == 2 and b == 0):
        print("BAC")
    else:
        print("NAM")