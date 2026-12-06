import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "14@prachu#2006",
        database = "university_db"

    )


    if connection.is_connected():
        cursor =  connection.cursor()
        # #        INSERT QUERY       ##
        # insert_query = "INSERT INTO Students (student_id,student_name,gender,city,dept_id,admission_year) values (116,'sohan','Male','Delhi',4,2021)"
        # cursor.execute(insert_query)
        # connection.commit()

        # #   INSERT SINGLE VALUE      ##
        # insert_query = """INSERT INTO Department(dept_id,dept_name,hod) 
        #                 VALUES (%s,%s,%s)"""
        # VALUES = (11,'Biotechnology','Dr.Jadhav')
        # cursor.execute(insert_query,VALUES)
        # connection.commit()
        

        # # INSERT MULTIPLE VALUES     ##
        # insert_query = """INSERT INTO Department (dept_id,dept_name,hod)
        #                VALUES(%s,%s,%s)"""
        # VALUES = [
        #     (12, 'Robotics Engineering', 'Dr Iyer'),
        #     (13, 'Aerospace Engineering', 'Dr Menon')
        # ]
        # cursor.executemany(insert_query,VALUES)
        # connection.commit()

        # ##  UPDATE QUERY         ##
        # update_query = "UPDATE Students SET student_name = 'Diya' where student_id= 110 "
        # cursor.execute(update_query)
        # connection.commit()


        ##      DELETE ROW      ##
        # parent_query = "DELETE FROM Enrollments where student_id = 110"
        # cursor.execute(parent_query)
        # connection.commit()
        # delete_query = "DELETE from Students where student_name = 'Diya'"
        # cursor.execute(delete_query)
        # connection.commit()


        ## FETCH ALL       ##
        # cursor.execute("SELECT *FROM Department")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # ##   FETCH USING WHERE CLAUSE     ##
        # query = ("SELECT *FROM Department WHERE dept_name = 'Information Technology'")
        # cursor.execute(query)
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # ##    ORDER BY     ##
        # cursor.execute("SELECT *FROM Students ORDER BY student_name")
        # result = cursor.fetchall()
        # for data in result:
        #     print(data)


        ##     JOIN      ##
        query ="""SELECT s.student_name,
                  d.dept_name
                  from students s
                  INNER JOIN department d
                  ON s.dept_id=d.dept_id;"""
        cursor.execute(query)
        result =cursor.fetchall()
        for data in result:
            print(data)



except Error as e:
    print(f"Error occured - {e}")


finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("connection closed")


