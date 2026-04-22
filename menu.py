class Menu:
    POR_HACER = [""]
    def __init__(self, tarea_actual, new_task,):
     self.tarea_actual = tarea_actual
     self.new_task = new_task
    def s_menu(self):
        print("======JUST DO IT=====\n|1. Show pendent tasks| |2. Input a new task|")
        print("|3. Consult your to-do list  |4. Quit all the tasks| \n   5. Add a group of tasks")   
        return self.s_menu()

    def input_new_task(self):
        self.new_task = input("Enter your new task\n:") 
        
    def show_pendings(self):
        for tasks in self.POR_HACER:
            print(f"\n · {tasks}")
        print(f"Here are your pending tasks:\n {tasks}")
        
    def quit_all(self):
        del (self.POR_HACER)
        print("Now, as it looks your list \n Pending tasks: · \n · \n ·")
    def add_many(self):
        input(["Add taks separated by comas (,)"])
    

tarea_actual = Menu("Estudiar python", "")
print(Menu.tarea_actual)