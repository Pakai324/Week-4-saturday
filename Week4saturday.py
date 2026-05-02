print("welcome to saturday class week 4")
print(5 > 3)
print(5 < 3)
print(5 == 3)
print(5 == 5)
print(5 != 3)
print("apple" < "banana")

age = 20
is_girl = True
score = 91
raining = False

if age >= 20 and is_girl:
    print("you are a big girl now")

if age >= 20 or is_girl:
    print("you are a big girl now")

if age <= 19 or is_girl:
    print("you are not girl")

if not raining:
    print("go outside")

#learning about if

if score >= 90:
    print("A")

#Learning about else

if score >= 90:
    print("A")
else:
    print("You nor pass")

#Learning about elif

if score >= 90:
    print("A")
elif score >= 80 or score >= 89:
    print("B")
elif score >= 70 or score >= 79:
    print("C")
elif score >= 60 or score >= 69:
    print("D")
else:
    print("Fail")

#Learning about nested if

if score >= 90:
    print("A")
    if score == 91:
        print("na 91 you get")
    elif score == 92:
        print("na 92 you get")
elif score >= 80 or score >= 89:
    print("B")
    if score == 80:
        print("na 80 you get")
    elif score == 89:
        print("na 89 you get")
elif score >= 70 or score >= 79:
    print("C")
    if score == 70:
        print("na 70 you get")
    elif score == 79:
        print("na 79 you get")
elif score >= 60 or score >= 69:
    print("D")
    if score == 60:
        print("na 60 you get")
    elif score == 69:
        print("na 69 you get")
else:
    print("Fail")



