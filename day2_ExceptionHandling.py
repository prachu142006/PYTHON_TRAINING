try:
   num = int(input("Enter any number:"))
   result = 100/ num

   print ("Result:" , result)
except ZeroDivisionError:
   print("Error:Division by zero not allowed")
except ValueError:
   print("Error:Invallid input,please enter numeric value")
except NameError:
   print("Variable is not defined")
finally:
   print("In finally block")