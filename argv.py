import sys
if len(sys.argv)!=3:
    print("Please Enter Your Name and Age:-")
    sys.exit(1)
name=sys.argv[1]
age=sys.argv[2]
print(name + "  is "  + age +" Years old")
