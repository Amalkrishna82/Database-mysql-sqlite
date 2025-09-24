import mysql.connector

#connecting to db server

con=mysql.connector.connect(user="amal",password="root",host="localhost",database="company" )
# print("connected")

#create cursor object

c=con.cursor()

#create a dbfile
# c.execute("create database company")
# print("file created")

# c.execute('''create table department(dept_id int primary key,
#             d_name varchar(20),
#             d_head varchar(30))''')
#
# c.execute('''create table employee(empid int primary key,
#             name varchar(20),
#             age int,
#             gender varchar(20),
#             place varchar(20),
#             dept_id int,
#             foreign key(dept_id) references department(dept_id))''')

# c.execute('insert into department values(101,"marketing","Arun")')
# c.execute('insert into department values(102,"IT","subin")')
# c.execute('insert into department values(103,"Health","dinkan")')
#
#
#
# c.execute('insert into employee values(1,"don",36,"male","kuttipuram",101)')
# c.execute('insert into employee values(2,"kuttan",33,"male","ollur",102)')
# c.execute('insert into employee values(3,"aparna",31,"female","kochi",103)')
# c.execute('insert into employee values(4,"ali",46,"male","vadi",101)')
#
#
# con.commit()

# i=int(input("Enter the id"))
# n=input("Enter the name")
# a=int(input("Enter the age"))
# g=input("Enter the gender")
# p=input("Enter the place")
# d=int(input("Enter the dp-id"))
# c.execute('insert into employee values(%s,%s,%s,%s,%s,%s)',(i,n,a,g,p,d))
# con.commit()


#reading

c.execute('select * from employee')
print(c.fetchall())

