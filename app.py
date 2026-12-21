# creating a mvp (minimal viable product) of our capstone project
from pathlib import Path

import json

YELLOW = "\033[93m"
RESET = "\033[0m"



print("Hello sir, Good Morning!")
file_path = input("Enter the file name = ")
curr_dir = Path.cwd()
Path(f"{curr_dir}/{file_path}").touch()

# global task counter
task_no = 0
 
while(True):
    print(f"{YELLOW}---this is the menu---")
    print(f"1) ADD Task\n2) SHOW Tasks\n3) DELETE Task\n4) EXIT{RESET}")
    user_input = int(input("enter you choosen option = "))



    if(user_input == 1):
        
        while(True):
            
            user_input_task = input("\nenter your task Or typed BACK = ")

            if(user_input_task == "BACK"):
                break
                
            else:
                task_no = task_no + 1
#1) read the file
                with open(f"{curr_dir}/{file_path}",mode="r",encoding="utf-8") as file:
                                    # file.write(f"{user_input_task}")
                            data_json = json.load(file)
                task_no = 1
                while(f"task-{task_no}" in data_json):
                    task_no +=1     
                
                data_json[f"task-{task_no}"] = user_input_task
                
# 3) again open a file and store the data
                with open(f"{curr_dir}/{file_path}",mode="w",encoding="utf-8") as file:
                    # file.write(f"{user_input_task}")
                    json.dump(data_json,file , indent=4)

    elif (user_input == 2):
        with open(f"{curr_dir}/{file_path}",mode="r",encoding="utf-8") as file:
            file_data = file.read()
            print(f"task list is below\n{file_data}")

    elif (user_input == 3):

        # user_input_task = input("enter the ")

        print("deleting the task")

        with open(f"{curr_dir}/{file_path}",mode="w",encoding="utf-8") as file:
            pass
            json.dump({},file,indent=4)

    elif (user_input == 4):
        print("Love to see you again in our program")
        print("closing the program in few seconds...")
        break
