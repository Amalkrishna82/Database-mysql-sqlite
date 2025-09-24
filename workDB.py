import sqlite3
from dataclasses import field

con=sqlite3.connect('library.db')

# con.execute("""create table Books(bookno int primary key,title varchar(20),author_id varchar(20),
#             price int, pages int,published_year int,
#             foreign key (author_id) references Author(author_id))""")
# con.execute("create table Author(author_id int primary key,name varchar(20),nationality varchar(20),birthyear int)")
#
# print("table created")

# con.execute('ALTER TABLE Books RENAME COLUMN published TO published_year')
#
# con.commit()

# con.execute('insert into Author(author_id,name,nationality,birthyear)values(1,"oda","Japanese",1985)')
# con.execute('insert into Author(author_id,name,nationality,birthyear)values(2,"Arthur","England",1875)')
# con.execute('insert into Author(author_id,name,nationality,birthyear)values(3,"stan-Lee","American",1948)')
# con.execute('insert into Author(author_id,name,nationality,birthyear)values(4,"R R J Martin","Swiss",1975)')
#
#
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(1,"One piece",1,1000,68,1999)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(2,"One piece-wano",1,1000,68,2019)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(3,"One piece-Egg head",1,1000,68,2025)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(4,"One piece-mareinford",1,1000,68,2014)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(5,"sherlock holmes",2,900,120,1901)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(6,"sherlock holmes-moriarty",2,950,120,1915)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(7,"spiderman",3,750,110,1973)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(8,"iron man",3,880,110,1980)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(9,"Dance of ice and fire 1",4,1880,200,2000)')
# con.execute('insert into Books(bookno,title,author_id,price,pages,published_year)values(10,"Dance of ice and fire 2",4,1880,200,2005)')
# con.commit()
# print("inserted")

# 1,Find all books of specific author
k=con.execute('select title from Books inner join Author on Author.author_id = Books.author_id where Author.author_id=1')
print(k.fetchall())

# 2.Find the publication year of a particular book
k=con.execute('select published_year from Books  where bookno=5')
print(k.fetchall())


# 3.Find the youngest author
k=con.execute('select name from Author  order by birthyear desc limit 1')
print(k.fetchall())


# 4.List books with their corresponding author where booktitle contains a specific keyword

k=con.execute('select title,name from Books inner join Author on Author.author_id = Books.author_id where Books.title like "%holmes%" ')
print(k.fetchall())

# 5.list all authors who have written books published after a particular year.

k=con.execute('select distinct(name) from Books inner join Author on Author.author_id = Books.author_id where Books.published_year>1990')
print(k.fetchall())












