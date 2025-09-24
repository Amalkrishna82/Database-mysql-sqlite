import sqlite3

from dataclasses import field

con=sqlite3.connect('shop.db')


# con.execute("create table product  (p_id int primary key,p_name varchar(20),p_price int)")



# con.execute("""
# CREATE TABLE order_details (
#     order_id INT PRIMARY KEY,
#     p_id INT,
#     quantity INT,
#     ordered_date DATE,
#     FOREIGN KEY (p_id) REFERENCES product(p_id)
# )
# """)
#
# con.execute('insert into product(p_id,p_name,p_price)values(1,"proA",200)')
# con.execute('insert into product(p_id,p_name,p_price)values(2,"proB",100)')
#
# con.execute('insert into product(p_id,p_name,p_price)values(3,"proC",1000)')
# con.execute('insert into product(p_id,p_name,p_price)values(4,"proD",500)')
# con.execute('insert into order_details(order_id,p_id,quantity,ordered_date)values(1,2,1,"2025-6-12")')
# con.execute('insert into order_details(order_id,p_id,quantity,ordered_date)values(2,3,2,"2025-7-18")')
# con.commit()
# print("inserted")

k=con.execute('select * from product inner join order_details on product.p_id=order_details.p_id')
print(k.fetchall())

k=con.execute('select p_name,p_price,order_id from product inner join order_details on product.p_id=order_details.p_id')
print(k.fetchall())


k=con.execute('select * from product left join order_details on product.p_id=order_details.p_id')
print(k.fetchall())

k=con.execute('select * from product cross join order_details ')
print(k.fetchall())


