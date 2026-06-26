import pandas as pd
import os
import sys
import importlib

# Giving credits to the developer of file

while True:
        # optl is line containing options to select the subject
    optl=""""Select Your Subject's Series Number To Store Questions In The Question Bank:\n
    English            :    1\n
    Physics            :    2\n
    Biology            :    3\n
    Chemistry          :    4\n
    Fine Arts          :    5\n
    Computer science   :    6\n
    Physical Education :    7\n 
    To Stop Bot        :    8\n
    Enter Your Subject's Subject Series Number With Respect To Above Specified List :     """
    sub=input(optl)  
    subname=""
    # print(optl) #Debug Statement 1
    if sub == "1":
        sys.path.insert(1,"class11\\allsub\\english")
        if 'english' in sys.modules:
            importlib.reload(sys.modules['english'])
        else:
            import english
    elif sub == "2":
       sys.path.insert(1,"class11\\allsub\\physics")
       if 'physics' in sys.modules:
            importlib.reload(sys.modules['physics'])
       else:
            import physics
        
    elif sub == "3" :
        sys.path.insert(1,"class11\\allsub\\biology")
        if 'biology' in sys.modules:
            importlib.reload(sys.modules['biology'])
        else:
            import biology
    elif sub == "4":
        sys.path.insert(1,"class11\\allsub\\chemistry")
        if 'chemistry' in sys.modules:
            importlib.reload(sys.modules['chemistry'])
        else:
            import chemistry

    elif sub == "5":
        sys.path.insert(1,"class11\\allsub\\finearts")
        if 'finearts' in sys.modules:
            importlib.reload(sys.modules['finearts'])
        else:
            import finearts

    elif sub == "6":
        sys.path.insert(1,"class11\\allsub\\computer")
        if 'computer' in sys.modules:
            importlib.reload(sys.modules['computer'])
        else:
            import computer

    elif sub == "7":
        sys.path.insert(1,"class11\\allsub\\physical")
        if 'physical' in sys.modules:
            importlib.reload(sys.modules['physical'])
        else:
            import physical

    elif sub == "8":
        break
    elif sub=='.py"':
        break
    else:
          print("Oops ! ,Something Went Wrong.")  