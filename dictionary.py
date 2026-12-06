#student dictonary
student_dict = {
    "roll_no" : 12,
    "name" : "Ram",
    "std" : 9,
    "marks" :90,
    "marks": 100#it will not give any error but overlaps the previous 90
}

student_dict["marks"] = 100

#print all dictionary
print(student_dict)

#print value of roll no.
roll = student_dict["roll_no"]
print("roll no is: ",roll)

#print value of roll no using get function
roll_get = student_dict.get("roll_no")
print("by using get function roll no =",roll_get)

print("\n")

#Adding new key value pair
student_dict["school"] = "saraswati"
print(student_dict)

#getting all key
allKeys = student_dict.keys()
print(allKeys)

print("\n")

#getting all values
allValues = student_dict.values()
print(allValues)

print("\n")

#print all keys one by one
for student_key in student_dict.keys():
    print(student_key)

print("\n")

#print all values one by one
for student_values in student_dict.values():
    print(student_values)
    

#employee dictionary
employee_dict = {
    "emp_id": 101,
    "emp_name":"john",
    "emp_dept":"IT",
    "emp_salary":40000,
    "emp_exp":3
}

#print all dictionary
print(employee_dict)

print("\n")

#add new key pair
employee_dict["emp_joinDt"] = 2025
print(employee_dict)

print("\n")

#print all keys one by one
for emp_keys in employee_dict.keys():
    print(emp_keys)

print("\n")

#print all values one by one
for emp_values in employee_dict.values():
    print(emp_values)

print("\n")

#print employee dept name
dept_name = employee_dict["emp_dept"]
print("employee department name is:",dept_name)

#country dictionary
country_dict ={
   "India" : "Delhi",
   "Japan" : "Tokyo",
   "France": "Paris",
   "Australia" : "Canberra",
   "United States" : "Washington,D.C."

}

#print keys of dictionary
print(country_dict.keys())
#print values of dictionary
print(country_dict.values())
#print all items of dictionary
print(country_dict.items())

print(country_dict)#print entire dictionary

#print keys of dictionary
allkeys = country_dict.keys()
print(allkeys)

#print values of dictionary
allValues = country_dict.values()
print(allValues)

#print capital of india
India = country_dict["India"]
print("country's capital name is:",India)

#print capital of france
France = country_dict.get("France")
print("by using get function capital of France is",France)

#print value of capital using fucntion
def get_capital(country_dict,country):
    capital = country_dict.get(country)
    print(capital)

get_capital(country_dict,"india")


#student dictonary

student_dict = {
   "name" : "join",
   "age" : 20,
   "roll_no" : 80,
   "std" : 10
}

#printing value of name,marks 
name = student_dict["name"]
print("name of student is",name)


marks = student_dict["marks"]
print("marks of student is",marks)

print(student_dict.get("age"))

