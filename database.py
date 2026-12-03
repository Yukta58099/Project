import pymysql

a = "localhost" 
b = "root"
c = "Rajat@2708"
d = "Purchase"
e = 3306

def get_con():
    return pymysql.connect(
        host= a,
        user= b,
        password= c,
        database= d,
        port= e,
        cursorclass=pymysql.cursors.Cursor
    )


    

