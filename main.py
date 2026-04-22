#from app_services import class name
import menu
#from menu import POR_HACER 

print("Bienvenido a tú JUST DO IT \n tú gestor de tareas favorito")


user_request = input("¿Qué desea hacer?\n:")


def validate(user_request):
    new_task = menu.input_new_task()
    show_pendings = menu.show_pendings()
    quit_all = menu.quit_all()
    add_many = menu.add_many()
    if user_request == 2: 
      new_task
      if new_task in menu.POR_HACER:
          print("The task it's already into you TO-DO TASK")
          return new_task
      elif new_task not in menu.POR_HACER: menu.POR_HACER.append(new_task)     
      #ERROR HANDLING, NOT OVERALL RELEVANT
      elif int(new_task):
            print("The task must be text, not integer")
            return new_task
      else: 
            print("Value Empty, enter a new one")
            return new_task
        
    elif user_request == 3: 
     try:
       show_pendings()
     except IndexError:
        traceback = ("Your TO DO LIST it's empty, enter at least task or leave the program \n enter ADD to add a new one or LEAVE o exit the program").upper()
        if traceback == "ADD": 
          return (menu.s_menu(), new_task) 
        else:
           return "Break"
    elif user_request == 4: quit_all
    elif user_request == 5: 
       add_many
       if add_many:
         list(add_many)
         menu.POR_HACER.append(add_many)
       else:
            return 
           
menu.show_pendings() if user_request == 1 else validate(user_request)