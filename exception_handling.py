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
       if self.second_number == 0:
           return"cannot divide by zero"
       return self.first_number / self.second_number





    
