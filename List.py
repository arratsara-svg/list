def add_task(): 
   #get task from user
   task=input("enter task:")
   #define task status
   task_info = {"task":task,"completed":False}
   #add task tothe list of task
   tasks.append(task_info)
   print("Task added to the list successfuly")

def mark_task_complete():
   #get list of incomplete tasks
   incomplete_tasks = []
   for task in tasks:
      if task["completed"]==False:
         incomplete_tasks.append(task)
   #show them to the user
   for i,task in enumerate(incomplete_tasks):
      print(f"{i+1}- {task['task']}") 
      print("+++++++++++++++") 
   #get the task from the user
   task_number = int(input("choose the task to complete:"))
   #mark the task as complete
   incomplete_tasks[task_number -1]["completed"]=True
def view_tasks():
   pass
   
message=" 1- add tasks to a list   2-mark task as complete  3-view tasks  4-quite"
tasks=[]
while True:
    print(message) 
    choice = input("enter your choics:")
    if choice == "1":
      add_task() 
    elif choice =="2":
       mark_task_complete()
    elif choice == "3":
       view_tasks()
    elif choice == "4":
       break
    else:
       print("invalid choice")
          
         


