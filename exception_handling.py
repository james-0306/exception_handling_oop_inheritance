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













    
