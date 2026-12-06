name = str(input("Enter your name:"));
marks1 = int(input("Enter marks for English:"));
marks2 = int(input("Enter marks for Maths:"));
marks3 = int(input("Enter marks for Marathi:"));
marks4 = int(input("Enter marks for Science:"));

total_marks = marks1+marks2+marks3+marks4;
print("Total marks:",total_marks);

percentage = (total_marks/400)*100;
print("percentage:",percentage,"%");

if percentage >= 90:
    grade = "A";
elif percentage >= 75:
    grade = "B";
elif percentage >= 60:
    grade = "C";
elif percentage >= 50:
    grade ="D";
else:
    grade = "Fail";
print("grade:",grade);