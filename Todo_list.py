tasks=[]

def show_menu():
    print("\n---  TO-DO LIST ---")
    print("1. Add task")
    print("2. wiew a task")
    print("3. mark the task")
    print("4. remove task ")
    print("5. exit")

def add_task():
    task=input("Enter your task: ")
    tasks.append({"task":task,"done":False})
    print(f"Task '{task}' added!")

def view_task():
    if not tasks:
        print("No tasks yet!")
        return
    print("\n Your Tasks:")
    for index,task in enumerate(tasks,start=1):
        status="✔" if task ["done"] else "X"
        print(f"{index}. {task['task']} {status}")

def mark_done():
    view_task()
    if not tasks:
        return
    try:
        index=int(input("Enter task number to mark: "))-1
        if 0 <= index <len(tasks):
            tasks[index]["done"]=True
            print("Marked as done")
        else:
            print("Invalid task")
    except ValueError:
        print("WHATTA FUCK ARE YOU TRYING")

def remove_task():
    view_task()
    if not tasks:
        return
    try:
        index=int(input("Enter task number to remove: "))-1
        if 0 <= index <len(tasks):
            removed=tasks.pop(index)
            print(f"Removed task: {removed['task']}")
        else:
            print("Invalid task")
    except ValueError:
        print("WHATTA HELLLLL")

while True:
    show_menu()
    choice=input("Enter your choice(1-5): ")
    if choice=="1":
        add_task()
    elif choice=="2":
        view_task()
    elif choice=="3":
        mark_done()
    elif choice=="4":
        remove_task()
    elif choice=="5":
        print("CANO BİR KURTUN PEŞİNDEN 40 İT HAVLAMIYORSA O KURT KURT DEĞİLDİR CANO")
        break
    else:
        print("Invalid choice.Try again")