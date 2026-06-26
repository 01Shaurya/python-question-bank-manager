import os
import sys
import pandas as pd
# Giving credits to the developer of file
print("Hello To The Question Bank Manager Made By SHAURYA GARG.\n")


pt="\\question bank manager\\class11"#path where teacher.py is located
sys.path.insert(1,pt) #inserting this path as main functional part
from TEACHER import Teacher #importing "teacher" class from teacher.py
tsub=Teacher("biology")# defining teachers subject
while True:#using while loop so that  user can do different tasks one after another without running the file again to perform task 
    oprl="""Choose Operation To Perform:
    
    Add Chapter In The Subject              : 1
    Add Question To A Chapter               : 2
    
    Check Chapter List                      : 3
    Check Question List Of A Chapter        : 4
    
    Stop Functioning For Subject( For Now ) : 5
    : """ #string containing all options 
    opr=input(oprl)#input function used to get the operation
    if opr == "1": #if operation selected is numbered as 1,then
        ch=input("Enter Chapter Name:    ")#take chapter name which is to be added by input function
        tsub.add_ch(ch)#adds a folder with the name same as of the chapter name entered
    elif opr == "2":#if option 2 is selected
        ch=input("Enter Chapter Name In Which You Want To Add Questions. :   ")#take chapter name in which the questions are to be added , by input function
        tsub.add_ques(ch)#adds the questions to the chapter 
    elif opr == "3":#if option 3 is selected
        tsub.check_ch()# then check which chapters are currently present in the subject
    elif opr == "4":#if option 4 is selected
        ch=input("Enter Chapter Name In Which You Want To Check Questions. :   ")#asks for the chapter name in which the question are to be checked , by input function
        tsub.check_ques(ch)       #checks the questions
        
    elif opr == "5": #if option 5 is selected 
        break   #stops the loop 
    elif opr.endswith(f'.py"'):#if the option endswith python extension then the user must hsave tried to execute the code file again ,however this is no neccesary as it is possible that the user is just entering it to see the response but we cant take the error 
        break    #stops the loop 
    else:# if nothing goes well or user is typing just random things or wrong options
        print("Oops ! ,Something Went Wrong.\n Looks Like You Hve Choosen A Wrong Option.") #then print an error message     
           


