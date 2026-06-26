import pandas as pd
import os
import sys
import importlib
# Giving credits to the developer of file

while True:
        # optl is line containing options to select the subject
    optl=""""Select Your Subject's Series Number To Store Questions In The Question Bank:\n
    English            :    1\n
    Hindi              :    2\n
    Maths              :    3\n
    Science            :    4\n
    Social Studies     :    5\n
    Computer science   :    6\n
    To Stop Bot        :    7\n
    Enter Your Subject's Subject Series Number With Respect To Above Specified List :     """
    sub=input(optl)  
    
    # print(optl) #Debug Statement 1
    if sub == "1":
        sys.path.insert(1,"class10\\allsub\\english")
        if 'english' in sys.modules:
            importlib.reload(sys.modules['english'])
        else:
            import english

    elif sub == "2":
       sys.path.insert(1,"class10\\allsub\\hindi")
       if 'hindi' in sys.modules:
            importlib.reload(sys.modules['hindi'])
       else:
            import hindi

        
    elif sub == "3" :
        sys.path.insert(1,"class10\\allsub\\maths")
        if 'maths' in sys.modules:
            importlib.reload(sys.modules['maths'])
        else:
            import maths


    elif sub == "4":
        sys.path.insert(1,"class10\\allsub\\science")
        if 'science' in sys.modules:
            importlib.reload(sys.modules['science'])
        else:
            import science

    elif sub == "5":
        sys.path.insert(1,"class10\\allsub\\ss")
        if 'ss' in sys.modules:
            importlib.reload(sys.modules['ss'])
        else:
            import ss


    elif sub == "6":
       sys.path.insert(1,"class10\\allsub\\computer")
       if 'computer' in sys.modules:
            importlib.reload(sys.modules['computer'])
       else:
            import computer


    elif sub == "7":
        break
    elif sub=='.py"':
        break
    else:
          print("Oops ! ,Something Went Wrong.")  