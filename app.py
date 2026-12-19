# creating a mvp (minimal viable product) of our capstone project
from pathlib import Path


print("Hello sir, Good Morning!")
file_path = input("Enter the file name = ")

curr_dir = Path.cwd()

Path(f"{curr_dir}/{file_path}").touch()

print("---this is the menu---")
print("1) add task\n2) show tasks\n3) delete task")
user_input = int(input("enter you choosen option = "))

# print(f"who have choosen this option {user_input}")

if(user_input == 1):
    
    user_input_task = input("enter your task = ")
    
    with open(f"{curr_dir}/{file_path}",mode="w",encoding="utf-8") as file:
        file.write(f"{user_input_task}")

elif (user_input == 2):
    with open(f"{curr_dir}/{file_path}",mode="r",encoding="utf-8") as file:
        file_data = file.read()
        print(f"task list is below\n{file_data}")

elif (user_input == 3):

    # user_input_task = input("enter the ")

    print("deleting the task")

    with open(f"{curr_dir}/{file_path}",mode="w",encoding="utf-8") as file:
        pass




#------------------------ learning material from comment ------------
# Path(f"{curr_dir}/{file_path}").mkdir(parents=True,exist_ok=True)
# print(file_path,"check current dir",curr_dir)

# custom_path = file_path/"demo.json"

# with open(custom_path,mode="w",encoding="utf-8") as file:
#     print(file)