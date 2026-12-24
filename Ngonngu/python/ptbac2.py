import math

a = float(input("Nhap a: "))
b = float(input("Nhap b: "))
c = float(input("Nhap c: "))

if a == 0:
    if b == 0:
        print("Phuong trinh vo nghiem." if c != 0 else "Phuong trinh vo so nghiem.")
    else:
        print(f"Phuong trinh bac nhat, nghiem x = {-c / b}")
else:
    delta = b**2 - 4*a*c
    if delta < 0:
        print("Phuong trinh vo nghiem.")
    elif delta == 0:
        print(f"Phuong trinh co nghiem kep x = {-b / (2*a)}")
    else:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        print(f"Phuong trinh co 2 nghiem phan biet: x1 = {x1}, x2 = {x2}")
