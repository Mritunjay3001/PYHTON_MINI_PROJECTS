# Area calculator

print("********AREA CALCULATOR*********")
while True:
    print("""press 1 for square
      press 2 for rectangel
      press 3 for circle
      press 4 foe triangle""")
    choice = int(input("you can chose any number 1 to 4 "))
    if choice == 1:
        while True:
            side = float(input("enter side "))
            print("Area :",(side*side))
            repeat = input("do you want to repeat ")
            if repeat == "no":
                break
    elif choice == 2:
        while True:
            length = float(input("enter length "))
            width = float(input("enter width "))
            print("Area :",(length*width))
            repeat = input("do you want to repeat ")
            if repeat == "no":
                break
    elif choice == 3:
        while True:
            radius = float(input("enter radius "))
            print("Area :",((22/7)*(radius*radius)))
            repeat = input("do you want to repea ")
            if repeat == "no":
                break
    elif choice == 4:
        while True:
            base = float(input("enter base "))
            hight = float(input("enter hight "))
            print("Area :",(0.5*base*hight))
            repeat = input("do you want to repeat ")
            if repeat == "no":
                break
    repeat = input("do you want to calculate more ")
    if repeat == "no":
        break