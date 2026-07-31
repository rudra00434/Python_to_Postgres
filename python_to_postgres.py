import psycopg2
hostname="localhost"
database = " Database_name "
port = 5432 
username = " Your Default Username "
password = " Your password "
conn = None
cur = None
try:
    conn = psycopg2.connect(
        host=hostname,
        database=database,
        port=port,
        user=username,
        password=password
    )
    
    print("connection established")
    
    cur = conn.cursor()
    
    create_query = '''
        CREATE TABLE IF NOT EXISTS STUDENT (
         student_id INT PRIMARY KEY,
         name VARCHAR(20) NOT NULL,
         age INT NOT NULL
        );
     '''
    insert_query = '''
        INSERT INTO STUDENT(student_id, name, age) VALUES
              (4,'RUDRA',25),
            (5,'RUDRANIL',26)
        ;
        
        '''
    cur.execute(create_query)
    conn.commit()
    cur.execute(insert_query)
    conn.commit()
    
    read_query = '''
        SELECT * FROM STUDENT;
        
        '''
    cur.execute(read_query)
    rows = cur.fetchall()
    for row in rows:
        print(row) 
    
    print("table created successfully")
    print("data inserted successfully")
    print(" data fetched successfully ")
except Exception as error:
    print(error)

finally:
    if cur is not None:
        cur.close()
    
    if conn is not None:
        conn.close()
