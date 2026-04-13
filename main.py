print("Welcome to my first project")
print("My project is a CRUD System")
name = input("What is your name? ")
print(f"Nice to meet you, {name}")

tasks = []

while True:
    print("What do you like to do?")
    print("1 add a task")
    print("2 ahow Tasks")
    print("3 delete")
    print("4 update")
    print("5 EXIT")

    choice = input("What is your choice? ")

    if choice == "1":
        newtask = input("What is your task? ")
        tasks.append(newtask)
        print("Your task has been added")

    elif choice == "2":
        if tasks == []:
            print("You have no tasks")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == "3":
        if tasks == []:
            print("Nothing to delete!")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")
            index = int(input("Enter the task number to delete: "))
            removed = tasks.pop(index - 1)
            print(f"Task '{removed}' has been deleted!")

    elif choice == "4":
        if tasks == []:
            print("nothing to update!")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")
            index = int(input("Enter the task number to update: "))
            newvalue = input("Enter the new task description: ")
            tasks[index - 1] = newvalue
            print("task updated successfully")

    elif choice == "5":
        print("see you again soon!")
        break

    else:
        print("try again")
