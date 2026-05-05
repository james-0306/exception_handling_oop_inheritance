class CalculatorApp:
   def __init__(self, first_number, second_number):
     self.first_number = first_number
     self.second_number = second_number

   def adding_numbers(self):
       return self.first_number + self.second_number

   def subtracting_numbers(self):
       return self.first_number - self.second_number

   def multiplying_numbers(self):
       return self.first_number * self.second_number

   def divide_numbers(self):
      try:
          return self.first_number / self.second_number
      except ZeroDivisionError:
          return "You can't divide by zero"

class CalculatorMenu(CalculatorApp):
    def __init__(self):
       super().__init__(0,0)
       self.run_program()

    def display_menu(self):
        print("|====================|")
        print("|    Calculator      |")
        print("|====================|")
        print("|[1]. Addition       |")
        print("|[2]. Subtraction    |")
        print("|[3]. Multiplication |")
        print("|[4]. Division       |")
        print("|[5]. Exit           |")
        print("|====================|")

    def get_input_numbers(self):
        try:
            first_number = float(input("Enter your first number: "))
            second_number = float(input("Enter your second number: "))

    def run_program(self):
        while True:
            try:
                self.display_menu()
                user_choice = input("Enter your choice: ")
                if user_choice == "5":
                    print("Thank you!")


















    
