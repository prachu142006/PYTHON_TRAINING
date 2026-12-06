#swapping

a= 10
b=20
print("Before swapping", a,b)
temp = a
a=b
b=temp
print("after swapping:",a ,b)


#greatest number in 3 numbers
a= int(input("Enter first number"))
b= int(input("Enter second number"))
c= int(input("Enter third number"))

print("greatest number:",max(a,b,c))

if (a>b & a>c):
    print(f'{a} is a greatest number')

elif(b>a & b>c):
    print(f'{b} is a greatest number')

else:
    print(f'{c} is a greatest number')


#conversion of celcius to farenhit 
celcius = float(input("Enter the temparature in celcius:"))
fahrenheit = (celcius*9/5)+32
print(f"{celcius}°C is equal to {fahrenheit}°F ")



#conversion of farenhit to celcius
fahrenheit= float(input("Enter temperature in Fahrenheit:"))
celsius =  (fahrenheit - 32) * 5/9
print("Temperature in Celsius =", celsius)


#vowel in string
text =str(input("Enter the text you wan tto count the vowels for:"))
vowels= "aeiou"
count=0
vowellist = []


for char in text.lower():
    if char in vowels:
        if char not in vowellist:
         vowellist.append(char)
         count=count+1
print("list of vowels:" ,vowellist)
print("no. of vowels:" ,count)


#check leap year
year = int(input("Enter a year:"))

if year % 400 ==0:
    print(year,"is leap year")
elif year % 100 == 0:
    print(year,"is not a leap year")
elif year % 4 == 0:
    print(year,"is a leap year")
else:
    print(year,"is not a leap year")

#Reversed a string
text = input("Enter a string:")
rev = text[::-1]
print("The reversed string is:",rev)


#reverse a no
num = int(input("Enter a number"))
rev_num = 0
while num > 0:
     digit = num%10
     rev_num = rev_num *10+digit
     num =num//10

print("rev no =" ,rev_num)


#palindrome number
num = int(input("Enter a number"))
rev_num = 0
temp = num
while num > 0:
     digit = num%10
     rev_num = rev_num *10+digit
     num =num//10

print("temp")
print("rev no =" ,rev_num)
if temp == rev_num:
     print (temp,"is a palindrome number")
     




