#Dynamic input

import sqlite3
con=sqlite3.connect("mydb.db")
# con.execute('create table Person(id int primary key,name varchar(20),age int)')
print('table created')
i=int(input("enter the id"))
n=input("enter the name")
a=int(input("enter the age"))

con.execute('insert into Person(id,name,age)values(?,?,?)',(i,n,a))
con.commit()
print('inserted')

#to read a record a particular person
i=int(input("enter the id"))
k=con.execute('select * from Person where id=?',(i,))
print(k.fetchall())