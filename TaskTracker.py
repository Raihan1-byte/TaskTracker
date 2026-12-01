import argparse
import json
from tabulate import tabulate
import time


def UpdateStatus():
    Status = int(input("Type 1 for Done, type 2 for yet to start, and type 3 for in progress"))
    if Status == 1:
        return "Done"
    elif Status == 2:
        return "Not Done"
    elif Status == 3:
        return "In Progress"

def AddTask():

    item_data = {}
    with open ("tasks.json", "r") as f:
        data = json.load(f)

    #UserInputID = input("What is the id number you desire for this task(Must not repeat ID numbers with other tasks)")

    #if UserInputID in temp["task"]:
        #UserInputID = input("ID Number already in use, pick again.")

    ItemDataList = data["task"]

    item_data["id"] = max(id["id"] for id in ItemDataList) + 1
    item_data["Description"] = input("Describe this task ")
    item_data["Status"] = UpdateStatus()
 
    item_data["CreatedAt"] = time.ctime(time.time())
    item_data["Updated At"] = time.ctime(time.time())
    
    data["task"].append(item_data)
    with open ("tasks.json", "w") as f:
        json.dump(data, f, indent=4)

def UpdateTask():

    with open ("tasks.json", "r") as f:
        data = json.load(f)
    ItemDataList = data["task"]
    ListTasks()

    SelectedID = int(input("What is the ID number of the task you wish to update?"))
    

    TaskToBeUpdated = next((task for task in ItemDataList if task.get("id") == SelectedID), None)

    if TaskToBeUpdated == None:
        print("Task with ID does not exist")
        return "Task with ID does not exist"
    print(TaskToBeUpdated)

    SelectedField = int(input("Would you like to change the description, or status, 1 for description, and 2 for status."))

    if SelectedField == 2:
        TaskToBeUpdated["Status"] = UpdateStatus()
        TaskToBeUpdated["Updated At"] = time.ctime(time.time())
        print(TaskToBeUpdated)

    elif SelectedField == 1:
        TaskToBeUpdated["Description"] = input("Type the description of the task")
        TaskToBeUpdated["Updated At"] = time.ctime(time.time())
        print(TaskToBeUpdated)

    for i, task in enumerate(ItemDataList):
        if task.get("id") == SelectedID:
            ItemDataList[i] = TaskToBeUpdated

    MergedDataList = {"task":ItemDataList}

    with open ("tasks.json", "w") as f:
        json.dump(MergedDataList, f, indent=4)

    

    ListTasks()

def DeleteTask():
    with open ("tasks.json", "r") as f:
        data = json.load(f)
    ItemDataList = data["task"]
    ListTasks()

    SelectedID = int(input("What is the ID number of the task you wish to delete?"))
        
    
    TaskToBeDeleted = next((task for task in ItemDataList if task.get("id") == SelectedID), None)

    if TaskToBeDeleted == None:
        print("Task with ID does not exist")
        return "Task with ID does not exist"
    print(TaskToBeDeleted)


    for index, item in enumerate(data["task"]):
        if item["id"] == SelectedID:
            removed_task = data["task"].pop(index)
            print(f"Removed task {removed_task['id']}")



    with open ("tasks.json", "w") as f:
        json.dump(data, f, indent=4)

    ListTasks()


def ListTasks():
    with open("tasks.json", "r") as file:
        data = json.load(file)
        data = data["task"]
        rows = [id.values() for id in data]
        print(tabulate(rows, headers=data[0].keys(), tablefmt="grid"))

        
if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="CLI Tool that helps track tasks"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # 2. Define expected command-line arguments
    # Positional argument (required)
 
    
    parser_list = subparsers.add_parser("list", help="lists your tasks")
    parser_list.set_defaults(func=ListTasks)

    parser_Update = subparsers.add_parser("update", help="Update your tasks")
    parser_Update.set_defaults(func=UpdateTask)

    parser_Add = subparsers.add_parser("add", help="Add a task")
    parser_Add.set_defaults(func=AddTask)

    parser_Delete = subparsers.add_parser("delete", help="Delete a task")
    parser_Delete.set_defaults(func=DeleteTask)

    
   # parser.add_subparsers(
  #      "list", 
  #      help="List Tasks"
 #   )
    
 #   parser.add_subparsers(
 #       "Update", 
 #       help="Update Tasks"
 #   )
     
    # 3. Parse the arguments provided by the user
    args = parser.parse_args()
    # if args.list:
    #     ListTasks()

    # if args.Update:
    #     UpdateTask()
    args.func() 