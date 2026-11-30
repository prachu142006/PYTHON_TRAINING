#student list
student_list = ['neha','amit','john','seema']
print(student_list)

#print student at position 2 ->john
print(student_list[2])

#updated student name at position 2
student_list[2] = "janvi"
print(student_list[2])

# printing students one by one
for student in student_list:
    print(student)

#employee list
employees = ['raj','diya','yash','meera','sam']
print(employees)

#adding new value in list
employees.append('Ram')
print(employees)
#remove value form list
employees.remove('diya')
print(employees)
del employees[1]

#print values one by one
for emp in employees:
    print(emp)

#print largest number from list
list = [23,60,32,5,21]
largest= list[0]

for num in list:
    if num > largest:
      largest = num
      
print(largest,"is largest")

#print smallest number from list
list = [23,60,32,5,21]
smallest= list[0]

for num in list:
    if num < smallest:
      smallest = num
      
print(smallest,"is smallest")

#print even and odd numbers from list
list = [23,60,32,7,21,4,34,9,33]
evencount =0
oddcount = 0

for num in list:
    if num % 2 == 0:
      evencount+=1
    else:
       oddcount+=1

print("even:",evencount)
print("odd:",oddcount)

#no divisible by 2
num_list = [10,20,55,43,79,60,60,60,67,50]
lst_2 = []
for num in num_list :
    if num%2 == 0:
        print(f"{num} is divisible by 2")
        lst_2.append(num)
    else:
        print(f"{num} is not divisible by 2")

lst_2 = set(lst_2)
print(f'The numbers divisible by 5 are:{lst_2}')



#no divisible by 5
num_list = [34,45,90,55,80,12]
lst_5 =[]
for nums in num_list:
    if nums %5 == 0:
        lst_5.append(nums)
print(lst_5)
       
