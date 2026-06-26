import pandas as pd
import os
import sys
# Giving credits to the developer of file
print("Hello To The Class 11th Question Bank Manager Made By SHAURYA GARG.\n")

while True:
        # optl is line containing options to select the subject
    optl=""""Select Your Subject's Series Number To Store Questions In The Question Bank:\n
    Mathematics(PCM)    :    1\n
    Biology(PCB)        :    2\n
    Commerce            :    3\n
    Humanities          :    4\n
    To Stop             :    5\n
    
    Enter Your Subject's Subject Series Number With Respect To Above Specified List :     """
    sub=input(optl)  
    subname=""
    # print(optl) #Debug Statement 1
    if sub == "1":
        sys.path.insert(1,"class11\\pcm")
        import pcmmain

    elif sub == "2":
       sys.path.insert(1,"class11\\pcb")
       import pcbmain
        
    elif sub == "3" :
        sys.path.insert(1,"class11\\commerce")
        import commercemain

    elif sub == "4":
        sys.path.insert(1,"class11\\humanities")
        import humanitiesmain

    elif sub == "5":
        break
    elif sub=='.py"':
        break
    else:
          print("Oops ! ,Something Went Wrong.")  