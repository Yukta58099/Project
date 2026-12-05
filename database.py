import pymysql

# -------------------- DATABASE CONFIGURATION --------------------


# Database connection details
a = "localhost"       # MySQL server host
b = "root"            # MySQL username
c = "Yukta@2708"      # MySQL password
d = "Purchase"        # Database name
e = 3306              # MySQL default port

# -------------------- DATABASE CONNECTION --------------------

def get_con():

    """
    Establish and return a connection to the MySQL database.

    Returns:
        pymysql.connections.Connection: Active MySQL database connection.

    Raises:
        pymysql.MySQLError: If the database connection fails.
    """

    # Connect to MySQL using the configured database credentials

    return pymysql.connect(
        host= a,
        user= b,
        password= c,
        database= d,
        port= e,

    # Use the standard cursor to fetch query results as tuples
        cursorclass=pymysql.cursors.Cursor
    )


    

