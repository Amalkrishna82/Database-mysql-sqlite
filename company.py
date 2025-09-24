import sqlite3 #build in module

from dataclasses import field

con=sqlite3.connect('company.db') #if db file already exists then return connection reference to con
#else it creates an empty db file and return connection reference to con

#To create a table
# create table tablename(field1 type1,field2 type2,.....)

# sql_command="""create table
#             employee(empid int primary key,
#             name varchar(20),
#             age int,
#             place varchar(20),
#             salary int,
#             gender varchar(20))"""
# con.execute(sql_command)
#
# print("Table Create Successfully")

# #To insert data SQL query
# # insert into tablename(field1,field2....)values(value1,value2...)
#
# # sql_commands="insert into employee(empid,name,age,place,salary,gender)values(100,'Arun',25,'ekm',,30000,'male')"
# # con.execute("insert into employee(empid,name,age,place,salary,gender)values(100,'Arun',25,'ekm',30000,'male')")
# # con.execute("insert into employee(empid,name,age,place,salary,gender)values(101,'Anu',21,'tvm',25000,'female')")
# # con.execute("insert into employee(empid,name,age,place,salary,gender)values(102,'Aju',24,'tsr',35000,'male')")
# # con.execute("insert into employee(empid,name,age,place,salary,gender)values(103,'Ash',22,'ekm',30000,'male')")
# # con.execute("insert into employee(empid,name,age,place,salary,gender)values(104,'Aron',25,'knr',20000,'male')")
# # con.commit()
# # print("Inserted Data successfully")
#
# #To read records from table
# #sql query to read records from table
#             #select attributes from table
#
# k=con.execute('select * from employee limit 1')
# print(k.fetchall())
#
# k=con.execute('select * from employee limit 2')
# print(k.fetchall())
#
# k=con.execute('select * from employee limit 2 offset 1')
# print(k.fetchall())
#
# k=con.execute('select * from employee limit 2 offset 2')
# print(k.fetchall())
#
#
# #Aggregate functions
#
k=con.execute('select name,max(salary) from employee')
print(k.fetchall())
#
# #Group by having
#
# k=con.execute('select gender,sum(salary) from employee group by gender' )
# print(k.fetchall())
#
# k=con.execute('select gender,sum(salary) from employee group by gender' )
# print(k.fetchall())
#
# k=con.execute('select place,sum(salary) from employee group by place' )
# print(k.fetchall())
#
# k=con.execute('select gender,sum(salary) from employee group by gender having gender=male' )
# print(k.fetchall())


#update
# con.execute('update employee set salary=45000 where empid=101')
#
# con.commit()
#
# k=con.execute('select * from employee where empid=101')
# print(k.fetchall())
#
#
# #Delete
#
# con.execute('delete from employee where empid=101')
# con.commit()
#
# print("Deleted")

# k=con.execute('select * from employee where empid=101')
# print(k.fetchall())
#
#
#
# con.execute('update employee set email="hello@gamil.com" where empid=100 ' )
# con.commit()


# con.execute('alter table employee columnname')
#
# k=con.execute('select * from employee')
# print(k.fetchall())




