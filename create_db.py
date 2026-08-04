import sqlite3
def create_db():
    con=sqlite3.connect(database="rms.db") 
    con.execute("PRAGMA foreign_keys = ON")
    cur=con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS course(cid INTEGER PRIMARY KEY , name text, duration text, charges text, description text)")
    con.commit()

    cur.execute("CREATE TABLE IF NOT EXISTS student(roll INTEGER PRIMARY KEY ,name text,email text,gender text,dob text,contact text,admission text,course text,state text,city text,pin text,address text, max_courses INTEGER DEFAULT 5)")
    con.commit()

    #cur.execute("DROP TABLE IF EXISTS result")
    cur.execute("CREATE TABLE IF NOT EXISTS result(rid INTEGER PRIMARY KEY , student_id INTEGER, course_id INTEGER, marks_ob text, full_marks text, per text, FOREIGN KEY(student_id) REFERENCES student(roll), FOREIGN KEY(course_id) REFERENCES course(cid))")
    con.commit()

    cur.execute("CREATE TABLE IF NOT EXISTS employee(eid INTEGER PRIMARY KEY, f_name text, l_name text, contact text,email text,question text,answer text,password text)")
    con.commit()

    #JUNCTION TABLE FOR MANY TO MANY RELATIONSHIP
    cur.execute("CREATE TABLE IF NOT EXISTS student_courses (student_id TEXT, course_id TEXT, FOREIGN KEY(student_id) REFERENCES student(roll), FOREIGN KEY(course_id) REFERENCES course(cid), PRIMARY KEY(student_id, course_id))")
    con.commit()
    
    con.close()

create_db()
