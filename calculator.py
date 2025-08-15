print("================")
print("Area Calculator")
print("================")

shapes= ["Square", "Rectangle", "Triangle", "Circle"]

print("What Shape Would You Like To Calculate the Area of?")

print("    1) Square")
print("    2) Rectangle")
print("    3) Triangle")
print("    4) Circle")

answer=int(input("Enter a Answer 1-4):"))
if answer==1:
    side= (int(input("What is the length of one side?")))
    area= side**2
    print("The Area Is "+ str(area))

elif answer==2:
    length= (int(input("What is the length?")))
    width= (int(input("What is the width?")))
    area= length*width
    print("The Area Is "+str(area))

elif answer== 3:
    height= (int(input("What is the height?")))
    base= (int(input("What is the base?")))
    area= (height*base)/2
    print("The Area Is "+str(area))

elif answer==4:
    radius= (int(input("What is the radius?")))
    area= 3.14*radius**2
    print("The Area Is "+str(area))  
    
else:
    print("wrong input")



