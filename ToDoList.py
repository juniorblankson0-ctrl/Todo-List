tasks = []


def display_menu():
  print("1. Add a New Task")
  print("2. View Tasks")
  print("3. Edit Task")
  print("4. Delete Task")
  print("5. Exit App")

while True:
  display_menu
  choice = input("Select an option")

  if choice == '1':
    task = input("Enter task to be added")
    tasks.append(task)
    print("Task added successfully.")

  elif choice == '2':
    if tasks:
      print("Your To-Do List:")
      for i, task in enumerate(tasks):
        print(f"{i+1}. {task}")
    else:
        print("No tasks added")
  
  elif choice == '3':
    if tasks:
      for i, task in enumerate(tasks):
        print(f"{i+1}. {task}")
      try:
        number_to_edit = int(input("Input the task number that you want to edit"))-1
        new_task = input("Edit the task:")
        tasks[number_to_edit] = new_task
        print("The selected Task edited successfully")
      except(ValueError, IndexError):
        print("Enter a valid task number to edit")
    else:
      print("No Task to be edited")
  
  elif choice == '4':
    if tasks:
      for i,task in enumerate(tasks):
        print(f"{i+1}.{task}")
      try:
        number_to_delete = int(input("Enter the task number to delete"))-1
        del tasks[number_to_delete]
        print("The selected task number has been deleted sucessfully")
      except(ValueError, IndexError):
          print("Enter a valid task number to be deleted")
    else:
      print("No Task to be deleted")

  elif choice == '5':
    print("EXITING APP...........")
    break

  else:
    print("Invalid choice. Please select a valid option.")
  

