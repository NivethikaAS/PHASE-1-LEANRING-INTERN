import sqlite3
from pathlib import Path
from employees import Employees
conn=sqlite3.connect(Path(__file__).resolve().with_name('employees.db'))

c=conn.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS employees (name TEXT, age INTEGER, pay REAL)""")

emp1=Employees('nivi',22,30000)
emp2=Employees('dhanu',25,60000)
print(emp1.name)
print(emp1.pay)

print(emp2.name)
print(emp2.pay)
'''c.execute("INSERT INTO employees VALUES(?,?,?)",(emp1.name,emp1.age,emp1.pay))
c.execute("INSERT INTO employees VALUES(:name,:age,:pay)",{'name':emp2.name,'age':emp2.age,'pay':emp2.pay})'''

c.execute("select * from employees")
print(c.fetchone())
print(c.fetchmany(2))
print(c.fetchall())


conn.commit()
conn.close()