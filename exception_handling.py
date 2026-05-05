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
       super().__init__(first_number=0, second_number=0)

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

    def continue_program(self):
        while True:
            user_choice = input("Do you want to continue? [y/n]: ").lower().strip()
            if user_choice == "y":
                return True
            elif user_choice == "n":
                print("Thank you!")
                return False
            else:
                print("Please enter y or n.")

    def get_input_numbers(self):
        try:
            self.first_number = float(input("Enter your first number: "))
            self.second_number = float(input("Enter your second number: "))
            return True
        except ValueError:
            print("Invalid input. Please try again.")
            return False

    def run_program(self):
        while True:
            try:
                self.display_menu()
                user_choice = input("Enter your choice: ")

                if user_choice == "5":
                    print("Thank you!")
                    break

                if user_choice in ["1","2","3","4"]:
                    if self.get_input_numbers():
                        if user_choice == "1":
                            user_answer = self.adding_numbers()
                            print("Your answer is: ", user_answer)
                        elif user_choice == "2":
                            user_answer = self.subtracting_numbers()
                            print("Your answer is: ", user_answer)
                        elif user_choice == "3":
                            user_answer = self.multiplying_numbers()
                            print("Your answer is: ", user_answer)
                        elif user_choice == "4":
                            user_answer = self.divide_numbers()
                            print("Your answer is: ", user_answer)

                        if not self.continue_program():
                            break
                    else:
                            print("Invalid input. Please try again.")

            except ValueError:
                print("Invalid input. Please try again.")