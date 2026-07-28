
def triangle():
    "Вибір юзером трикутника"
    a = float(input("Введіть довжину сторони (основи) трикутника:"))
    h = float(input("Введіть довжину висоти, опущеної на цю сторону:"))
    triangle_area=(0.5*a)*h
    return triangle_area

def circle():
    "Вибір юзером кругу"
    circle_choice=input("Що у вас є?\n"
        "1 — радіус\n"
        "2 — діаметр\n"
        "Введіть номер:")
    if circle_choice == "1":
        r = float(input("Введіть радіус круга (відстань від центру до краю):"))

    elif circle_choice == "2":
        d = float(input("Введіть діаметр: "))
        r = d/2

    else:
        return "Такої опції немає"
    
    p = 3.14
    circle_area=p*(r**2)
    return circle_area

def rectangle():
   "Вибір юзером прямокутника"
   a = float(input("Введіть довжину однієї сторони:"))
   b = float(input("Введіть довжину іншої сторони:"))
   rectangle_area=a*b
   return rectangle_area

print("Оберіть завдання:")
print("1 — Площа трикутника")
print("2 — Площа круга")
print("3 — Площа прямокутника")

choice = input("Введіть номер опції: ")

if choice == "1":
    result = triangle()
    print("Результат:", result)
elif choice == "2":
    result = circle()
    print("Результат:", result)
elif choice == "3":
    result = rectangle()
    print("Результат:", result)
else:
    print("Ткої опції немає")

