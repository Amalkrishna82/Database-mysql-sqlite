import sqlite3

from dataclasses import field

#
# 1).write a sql query to find the nobel prize winners for the year 1970(return year,subject and winner)

k=con.execute('select year,subject,winner from nobel_price where year=1970')

# 2).write a sql query to find the nobel prize winnerin literature for 1971

k=con.execute('select * from nobel_price where year=1971 and subject=literature')

# 3).sql to find the winners in the field of physics since 1978(return winner)

k=con.execute('select winner from nobel_price where year>=1978 and subject=physics')

# 4)sql query to find the winners in chemistry between 1970 and 1980

k=con.execute('select winner from nobel_price where year between 1970 and 1980 and subject=chemisty')

# 5)sql query to find the details of the winners whose firstname match with string 'Louis'

k=con.execute('select * from nobel_price where winner like "louis%"')

# 6).sql query to find the winners excluding subjects physiology and Economics.

k=con.execute('select winner from nobel_price where subject not in ("physiology" , "Economics")')