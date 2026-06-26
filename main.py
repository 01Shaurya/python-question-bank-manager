import pandas as pd
import os 
import sys
import importlib
print("This Bot Is Prepared By Shaurya Garg.\n")
print("Contact Me At : 01shauryagarg@gmail.com ")

while True:
    clsl="""Select The Class :
    Class 9     :   1
    Class 10    :   2

    Class 11    :   3
    Class 12    :   4
    Enter Your Class:     """   
    cls=input(clsl)

    if cls == "1" :
        if 'class9.main9' in sys.modules:
            importlib.reload(sys.modules['class9.main9'])
        else:
            from class9 import main9
    elif cls == "2" :
         
         if 'class10.main10' in sys.modules:
            importlib.reload(sys.modules['class10.main10'])
         else:
            from class10 import main10
        
    elif cls == "3" :
         if 'class11.main11' in sys.modules:
            importlib.reload(sys.modules['class11.main11'])
         else:
            from class11 import main11
    elif cls == "4" :
        if 'class12.main12' in sys.modules:
            importlib.reload(sys.modules['class12.main12'])
        else:
            from class12 import main12
    else:
        print("Oops !!! Something Went Wrong ,\n Try Again Later.")       