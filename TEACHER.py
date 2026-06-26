import os
import pandas as pd
# Giving credits to the developer of file
print("Hello To The Question Bank Manager Made By SHAURYA GARG.\n")


class Teacher :
    #Defining "Teacher" as Class 
    def __init__(self,standard,subject):
            
            self.subject=subject
            self.standard= standard
        # using constructor
    def add_ch(self,chname):
        # Adding Chapter
        path=f"{ self.standard }\\allsub\\{ self.subject }"  #path for particular subject
        folder=os.path.join(path,chname)  #joining chapter name to the path by os module
        if not os.path.exists(folder) :  #if the folder with the chapter name given does not exist
            os.makedirs(folder)          #then making a new folder of that chapter name
            print("Created Chapter:",chname)# for confirming user that the chapter has been created
        else:                                 #if the folder with the chapter name given already exist
             print("Chapter Already Exists.")    #then printing that the chapter already exists
    
    def add_ques(self,chname):
        # Adding Questions
        while True: #using while loop so that user can add as many question he/she wanted to add
             stpcmdi=input("Enter 'Stop' to Stop , Else Press Any Key.:")  #using input function to know if user no more wants to add questions 
             stp=["st","stp","stop","stopp"]   #getting a list of possible inputs that can be entered in try of entering "stop" in the input function
             if stpcmdi.lower() in stp: #checking if user entered "stop" to stop loop , if so, 
                  break  #then break the loop
             else:       #if the user did not entered "stop" then,
                  if os.path.exists(f"{ self.standard }\\allsub\\{self.subject}\\{chname}") :   # checking if the chapter in which the questions are to be added really exist 
                        ques=input("Question : ")  # asking for question by input function
                        if ques=="":
                             print("Please First Type The Question.")
                        else:
                            opt1=input("(a) ")          #asking for 1st option by input function
                            opt2=input("(b) ")#asking for 2nd option by input function
                            opt3=input("(c) ")#asking for 3rd option by input function
                            opt4=input("(d) ")#asking for 4rth option by input function
                            ans=input("Enter Complete Option( With / Without Its Option Number ) :")# asking for actual answer
                            q={"Question":[ques],
                                "Option A": [opt1],
                                "Option B": [opt2],
                                "Option C": [opt3],
                                "Option D": [opt4],
                                "Answer": [ans]}# defining a dictionary "q" which have "questions" & options as seprate keys with their respecive values taken from the input functions used above 
                            table=pd.DataFrame(q)# generateing a dataframe or table form of dictionary by help of pandas modules
                            if os.path.exists(f"{ self.standard }\\allsub\\{self.subject}\\{chname}\\questions.csv") : # if the question file of the chapter already exists then
                                    data=pd.read_csv(f"{ self.standard }\\allsub\\{self.subject}\\{chname}\\questions.csv") # reading the file that exist so that its data can be used 
                                    merged=pd.merge(table, data , how="inner",on="key") # merging the table created by pandas and the already existing data such that only those rows will be added which have same key i.e only rows consisting question and option numbers as their keys will be added others will be ignored
                                    merged.to_csv(f"{ self.standard }\\allsub\\{self.subject}\\{chname}\\questions.csv",index=False) # changing the merged tables in csv form, also it does not include the index of questions as whenever new questions will be added it can create mess in numbers
                            else: #if the question file do not already exist then we don't need to merge the data we can simply write new data
                                table.to_csv(f"{ self.standard }\\allsub\\{self.subject}\\{chname}\\questions.csv",index=False) # changing the table generated with help of pandas in csv form without indexes 
                                print("Question Added.")   #    confirms the user that question has been added      
                            
                  else:   #if the chapter in which questions are to be added do not exists , then
                        print("""Oops !!!
                            
                            The Chapter In Which You Are Trying To Add Question Is Not Listed.
                            First Please Add The Chapter To Add The Questions.  """) #tell user that add the chapter to add questions to it
    
    def check_ch(self):
            # Checking Chapter
            chl=os.listdir(f"{ self.standard }\\allsub\\{self.subject}\\") #to list all the folders present in that subject's folder 
            mchl=[]#empty list to store masin chapters list
            for ch in chl: #using for loop to check each folder's name
                
                 if ch==f"{self.subject}.py" or ch=="__pycache__":# if the chapter's name is either pychache or it is just the main python file of that subject,then    
                      pass# let them pass  
                 else: #if chapter's names is other than pychache and subject's python file then,
                      mchl.append(ch)# append that chapter to main chapters list
            if mchl!=[]: # checking if main chapterlist is not empty
                 print(mchl) # printing main chapter list if not empty
            elif mchl==[]:# if the main chapter list is empty
                 print("\nNo Chapter Listed Yet.\n")  # print that no chapters are listed till the date 
            else:
                 print("Please Try Again Later.")             
            
    def check_ques(self,chname):
            # Checking Questions
            if os.path.exists(f"{ self.standard }\\allsub\\{self.subject}\\{chname}"):# checking if the chapter in which user want to check the questions actually exists
                    if os.path.exists(f"{ self.standard }\\allsub\\{self.subject}\\{chname}\\questions.csv") :#checking if chapter existes then are questions also added to the chapter
                        dataframe=pd.read_csv(f"{ self.standard }\\allsub\\{self.subject}\\{chname}\\questions.csv")# reading the csv to fetch the questions
                        print(dataframe) #printing the data of csv
                        
                        
                    else:# checking if chapter exists but the question are not added
                        print("No Questions Have Been Added To The Chapter Till Now.") #telling user that questions are not add yet
            else:#if the chapter does not exist
                print("""Oops !!!
                    
                    The Chapter In Which You Are Trying To Check Question Is Not Listed.
                    First Please List The Chapter To Check The Questions.  """)           #suggesting user to add the chapter before checking its questions
            
