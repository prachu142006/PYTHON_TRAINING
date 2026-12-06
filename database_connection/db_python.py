import mysql.connector
from mysql.connector import Error

try:
   connection = mysql.connector.connect(
      host = "localhost",
      user = "root",
      password = "14@prachu#2006",
      database = "EmployeeDB"
    )

   if connection.is_connected():
      cursor = connection.cursor()
      # insert_query = "INSERT INTO Employees(FirstName,LastName,Email,Salary,Gender,DepartmentID) VALUES('virat','kohli','abc@gmail.com',20000,'m',1)"
      # cursor.execute(insert_query)
      # connection.commit()
      
      #insert single value
      # insert_query = """INSERT INTO Departments( DepartmentID,DepartmentName,Location)         
      #                   VALUES(%s,%s,%s)"""
      # values = ("7","comp","Delhi")
      # cursor.execute(insert_query,values)
      # connection.commit()

      # #   insert multiple values ##
      # insert_query = """INSERT INTO Departments( DepartmentID,DepartmentName,Location)         
      #                         VALUES(%s,%s,%s)"""
      # values = [
      #           ("8","PR","pune"),
      #           ("9","social media","Mumbai"),
      #           ("10","NGO","Bangalore")
      # ]
      # cursor.executemany(insert_query,values)
      # connection.commit()

      ######### UPDATE row ####################
      # query = "UPDATE Employees SET LastName = 'Sharma' where FirstName = 'virat'"
      # cursor.execute(query)
      # connection.commit()


      ######### Delete  row  ##############t
      # parent_query = "DELETE FROM Employee_Project  where EmployeeID = 1"
      # cursor.execute(parent_query)
      # connection.commit()
      # query = "DELETE from Employees where FirstName = 'Rahul'"
      # cursor.execute(query)
      # connection.commit()


      ############## FETCH ALL ########################
      # cursor.execute("SELECT *FROM Departments")
      # myresult = cursor.fetchall()
      # for data in myresult:
      #    print(data)


      ########## fetch using where clause ############
      # query=("SELECT *FROM Departments where Location='Delhi'")
      # cursor.execute(query)
      # myresult = cursor.fetchall()
      # for data in myresult:
      #       print(data)


      ######### ORDER BY ##########
      # cursor.execute("SELECT *FROM Employees ORDER BY FirstName")
      # result = cursor.fetchall()
      # for data in result:
      #    print(data)


      ########## JOIN ################33
      query = """ select e.EmployeeID,
                    e.FirstName , e.LastName ,
                    p.ProjectID,
                    p.ProjectName
                    from employees e
                    join employee_project ep
                    on e.EmployeeID = ep.EmployeeID
                    join projects p
                    on p.ProjectID= ep.ProjectID;"""
      cursor.execute(query)
      myresult = cursor.fetchall()
      for data in myresult:
            print(data)

except Error as e:
   print(f"Error occurred - {e}")


finally:
   if 'connection' in locals() and connection.is_connected():
      cursor.close()
      connection.close()
      print("connection closed")
    