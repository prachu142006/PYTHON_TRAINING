CREATE Database db_temp1;
drop Database db_temp1;
CREATE Database University_db;
use University_db;

CREATE TABLE Department(
dept_id INT Primary key,
dept_name VARCHAR(50) UNIQUE NOT NULL,
hod VARCHAR(50)
);

CREATE TABlE Students(
student_id INT PRIMARY KEY,
student_name VARCHAR(50) NOT NULL,
gender ENUM('Male','Female'),
city VARCHAR(50),
dept_id INT,
admission_year INT,
Foreign KEY (dept_id)
REFERENCES Department(dept_id)
);

CREATE TABLE Courses(
course_id INT PRIMARY KEY,
course_name VARCHAR(50),
credits INT CHECK(credits Between 2 AND 6)
);

CREATE TABLE Enrollments(
email_id INT PRIMARY KEY,
student_id INT,
course_id INT,
marks INT CHECK(marks BETWEEN 0 AND 100),
FOREIGN KEY (student_id)
REFERENCES Students(student_id),
FOREIGN KEY (course_id)
REFERENCES Courses(course_id)
);

INSERT INTO Department VALUES
(1, 'Computer Engineering', 'Dr Sharma'),
(2, 'Information Technology', 'Dr Patil'),
(3, 'Electronics', 'Dr Gupta'),
(4, 'Mechanical', 'Dr Singh'),
(5, 'Civil Engineering', 'Dr Deshmukh'),
(6, 'Electrical Engineering', 'Dr Kulkarni'),
(7, 'Artificial Intelligence', 'Dr Joshi'),
(8, 'Data Science', 'Dr Mehta'),
(9, 'Chemical Engineering', 'Dr Verma'),
(10, 'Automobile Engineering', 'Dr Shah');

INSERT INTO Students VALUES
(101,'Amit','Male','Mumbai',1,2023),
(102,'Priya','Female','Pune',2,2023),
(103,'Rahul','Male','Nashik',1,2022),
(104,'Sneha','Female','Mumbai',3,2021),
(105,'Rohan','Male','Nagpur',2,2023),
(106,'Neha','Female','Pune',4,2022),
(107,'Ajay','Male','Thane',1,2021),
(108,'Pooja','Female','Mumbai',7,2023),
(109,'Vikas','Male','Pune',7,2022),
(110,'Kiran','Female','Nashik',8,2021),
(111,'Arjun','Male','Mumbai',3,2023),
(112,'Reema','Female','Nagpur',4,2022),
(113,'Sagar','Male','Pune',5,2021),
(114,'Anjali','Female','Thane',6,2023),
(115,'Mohit','Male','Mumbai',8,2022);



INSERT INTO Courses VALUES
(1,'DBMS',4),
(2,'Operating Systems',4),
(3,'Java Programming',4),
(4,'Python Programming',4),
(5,'Data Structures',5),
(6,'Computer Networks',4),
(7,'Machine Learning',5),
(8,'AI Fundamentals',5),
(9,'Software Engineering',4),
(10,'Cloud Computing',4),
(11,'Cyber Security',4),
(12,'Big Data',5),
(13,'Statistics',3),
(14,'IoT',4),
(15,'Compiler Design',4);

INSERT INTO Enrollments VALUES
(1,101,1,85),
(2,102,2,90),
(3,103,3,78),
(4,104,4,88),
(5,105,5,76),
(6,106,6,81),
(7,107,7,93),
(8,108,8,89),
(9,109,9,72),
(10,110,10,84),
(11,111,11,67),
(12,112,12,91),
(13,113,13,86),
(14,114,14,79),
(15,115,15,95);

INSERT INTO students VALUES
(180,'Raj','Male','Delhi',1,2024);

SELECT *FROM students;

-- read operation --
SELECT *FROM students WHERE student_name = 'Raj';

SELECT *FROM students WHERE admission_year = 2021 ;

SELECT *FROM students WHERE city = 'Mumbai';

SELECT *FROM students WHERE student_id = 180;

SELECT  *FROM students WHERE student_name = 'Rahul';

SELECT *FROM students WHERE student_name LIKE 'A%';

SELECT *FROM students WHERE student_name LIKE '%A%';

SELECT *FROM students WHERE student_name LIKE 'K%';

SELECT student_name FROM students WHERE gender = 'Female';

SELECT Count(*) FROM students WHERE gender = "Female";

SELECT *FROM students WHERE gender ="Female" AND city ="Mumbai";

/*update operation*/
UPDATE students SET city = "Mumbai" WHERE student_id = 180;
UPDATE students SET admission_year = 2021 Where student_name = 'Rahul';

/*Delete operation*/
DELETE FROM students
WHERE student_id = 180;

/*order by*/
SELECT *FROM students order by student_name;

/* Arrange data in desc order by student name.*/
SELECT *FROM students order by student_name desc;

SELECT *FROM enrollments order by marks;
SELECT *FROM enrollments order by marks desc;

# find highest marks from table
SELECT MAX(marks)
FROM enrollments;

# find lowest marks from table
SELECT MIN(marks)
FROM enrollments;

#find average of marks
SELECT avg(marks)
FROM enrollments;

#find sum of marks
SELECT SUM(marks)
FROM enrollments;

#Group by 
SELECT dept_id,
COUNT(*) AS total_students
FROM students 
GROUP BY dept_id;

SELECT student_id , dept_id from students;

SELECT course_id,
COUNT(*) AS total_students
FROM enrollments 
GROUP BY course_id;

#avg marks of each course grouped by course_id
SELECT course_id,
avg(marks)
FROM enrollments 
GROUP BY course_id;

#total students as per city
SELECT city ,
COUNT(*) as Total_students
FROM students
GROUP BY city;

#Having - which dept has more than 2 students.
SELECT dept_id,
count(*)
FROM students
GROUP BY dept_id
HAVING COUNT(*)>1;

#how many students has marks greater than 80 per course_id
SELECT course_id,
count(*)
FROM enrollments
GROUP BY course_id
HAVING count(*) > 0;

#course which has avg marks greater than 80
SELECT course_id,
avg(marks)
FROM enrollments
GROUP BY course_id
HAVING AVG(marks) >80;

SELECT *FROM enrollments WHERE student_id = 104;
SELECT  *FROM  students where student_id=104;

DELETE from students where student_id=104;
DELETE from enrollments WHERE student_id = 104;

#SUBQUERY
SELECT *
FROM enrollments
WHERE marks=
(SELECT MAX(marks)
FROM enrollments
);

#get student data from student table : students from amit's dept
SELECT *FROM
students
WHERE dept_id = 
(SELECT dept_id
FROM students
WHERE student_name = 'Amit'
);

SELECT *FROM
students
WHERE city = 
(SELECT city
FROM students
WHERE student_name = 'Amit'
);


#joins
#INNER JOIN
SELECT s.student_name,
d.dept_name
from students s
INNER JOIN department d
ON s.dept_id=d.dept_id;

#LEFT JOIN
SELECT s.student_name,
d.dept_name
from students s
LEFT JOIN department d
ON s.dept_id=d.dept_id;

#RIGHT JOIN
SELECT s.student_name,
d.dept_name
from students s
RIGHT JOIN department d
ON s.dept_id=d.dept_id;


#multiple join
SELECT s.student_name,
       c.course_name,
	   e.marks
FROM students s
JOIN enrollments e
ON s.student_id = e.student_id
JOIN Courses c
ON c.course_id = e.course_id;





