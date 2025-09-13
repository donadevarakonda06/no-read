def area_rectangle(length,width=1):
    return length*widthprint ("case1: using only length")
print("case 1:using ovly length")
print ("area:",area_rectangle(length=5))
print("\ncase2: using both length and width")
print ("area:",area_rectangle(length=5,width=3))
print ("\ncase 3: using keyword arguments in different orders")
print ("area:", area_rectangle(width=4,length=6))
print ("\n---user Input ---")
length = int (input("enter the length of the rectangle: "))
choice = input ("do you want to enter width (w/n): ")
if choice .lower()=="y":
    width= int (input("Enter the width of the rectangle :"))
    print ("Area:",area_rectangle(length=length,width=width))
else:
    print ("area (using default width=1):",area_rectangle(length=length,width=width))