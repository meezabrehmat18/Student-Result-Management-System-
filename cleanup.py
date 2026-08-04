import sqlite3

# Connect to the database
con = sqlite3.connect("rms.db")
cur = con.cursor()

# Enable foreign key enforcement
con.execute("PRAGMA foreign_keys = ON")

# Delete results linked to missing courses
cur.execute("""
    DELETE FROM result
    WHERE course_id NOT IN (SELECT cid FROM course)
""")

# Delete results linked to missing students
cur.execute("""
    DELETE FROM result
    WHERE student_id NOT IN (SELECT roll FROM student)
""")

# Optional: Show how many results remain
cur.execute("SELECT COUNT(*) FROM result")
print("Remaining valid results:", cur.fetchone()[0])

# Commit and close
con.commit()
con.close()