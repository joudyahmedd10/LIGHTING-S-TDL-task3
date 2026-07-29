import json
import os

filename="TDL.json"
def load_data(files=filename):
    if os.path.exists(files):
        with open(files, "r") as file:
            return json.load(file)
    return []
     

def save_data(tdl,files=filename):
    with open(files, "w") as file:
      json.dump(tdl,file)



 
def main_page():
    print("Back to main page,please enter yes :)")
    option=input().lower() # to accept every form of yes
    if option=="yes":
        print("1. Add a new task" )
        print("2. View my to-do list")
        print( "3. Mark a task as done")
        print("4. Remove a task")
        print("5. Quit" )
        decision=int(input("Make up ur mind speed: "))
        return decision
    return 5
        
  

print("LIGHTNING MCQUEEN'S TO-DO LIST")
print("1. Add a new task")
print("2. View my to-do list")
print( "3. Mark a task as done")
print("4. Remove a task")
print("5. Quit" )
decision=int(input("Make up ur mind speed: "))
tdl = load_data()
while decision != 5:
  # adding a task
  if decision==1:
    task=input("Add the task:")
    tdl.append({"Task":task,"Status":"Pending"})
    print(f"{task} has been added to ur list ;)")
    save_data(tdl)
    decision=main_page()

#view the list code
  elif decision==2:
    print("Your TO-DO LIST is here ,speed")
    for index,task in enumerate(tdl,1): # to make the list numbered
        print(f"{index}:{task['Task']}-{task['Status']}")
    print("\n")
    decision=main_page()

   #marking task done
  elif decision == 3:
        search_num=int(input("Enter the number of the task u got done,speed: "))-1
        if 0<= search_num< len(tdl):
                  tdl[search_num]['Status']='done'
                  print(f"{tdl[search_num]['Task']} has been marked as done ;)")
                  print("Good job speed,Keep going!")
                  save_data(tdl)
        decision = main_page()

  # removing a task
  elif decision == 4:
        search_num=int(input("Enter the number of the task u want removed,speed: "))-1
        if 0<= search_num< len(tdl):
          task_rem=tdl.pop(search_num)
          print(f"{task_rem['Task']} has been removed from ur list ;)")
          save_data(tdl)
        decision = main_page()

  else:
      print("Invalid number please choose a number from 1-5")
      decision=main_page()
  
print("It was nice helping u speed,see u next time,KACHOW!")

