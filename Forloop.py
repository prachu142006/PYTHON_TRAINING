for x in range(5):
     print("Hello world")
     print(x) #it will start from 0 to 4

#sum of numbers
sum = 0
for x in range(10,21):
    sum = sum + x
print("sum =",sum)  #print sum inside for loop calculate sum for every iteration like 10 21 33 46...


#print even number
for x in range(10,21,2):#starting point,ending point and even no menas +2 
    print(x)


#print odd number
for x in range(11,21,2):
    print(x)

#print even,odd numbers
for x in range(10,21):
    if x % 2 == 0:
        print(x,"is even")
    else:
        print(x,"is odd")


#print multiplication table of 5
for i in range (1,11):
    print("5 X",i, "=" , 5*i)

#print pattern 
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
for row in range(1,6):
    for num in range(row):
         print(num+1,end=" ")
    print("\n")

    print("\n")

#print pattern
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
for row in range(1,6):
    for num in range(row):
         print(row,end=" ")
    print("\n")


#sum of numbers
sum=0
for i in range(1,11):
  
    sum+=i
print("sum:",sum)

#sum of numbers upto given input
num = int(input("Enter a number:"))
sum = 0
for i in range(1,num+1):
    sum += i
print("sum :",sum)     