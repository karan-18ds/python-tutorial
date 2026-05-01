# using command

import sys

if len(sys.argv) !=2:
    print("Usage: python cube.py <number>")

else:
    try:
          num = float(sys.argv[1])
          cube = num ** 3
          print("cube of" , num , "is", cube)
    except ValueError:
        print("Please enter a valid number.")      