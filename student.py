import os
import sqlite3
from tkinter import *
from tkinter import ttk, messagebox

class studentClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management Dashboard")
        self.root.geometry("1100x600+200+50")
        self.root.config(bg="#1e1e2f")

        # ========= Variables =========
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_contact = StringVar()
        self.var_search = StringVar()

        # Bind focus to auto-refresh courses
        self.root.bind("<FocusIn>", lambda e: self.load_courses()) #Whenever this window becomes active, run the load_courses() function to refresh the table

        # ========= Title =========
        title = Label(self.root, text="Manage Student Details", font=("Bahnschrift", 20, "bold"),
                      bg="#15152b", fg="white", pady=10)
        title.pack(fill=X)

        # ========= Frame for Form =========
        form_frame = Frame(self.root, bg="#1e1e2f", padx=20, pady=10)
        form_frame.place(x=20, y=70, width=1000, height=700)

        # Labels + Entries
        labels = ["Roll No.", "Name", "Email", "Gender", "D.O.B", "Contact", "Courses"]
        for i, text in enumerate(labels):
            Label(form_frame, text=text, font=("Bahnschrift", 13), bg="#1e1e2f", fg="white").grid(row=i, column=0, sticky="w", pady=8)

        Entry(form_frame, textvariable=self.var_roll, font=("Bahnschrift", 13), bg="#a5d8ff").grid(row=0, column=1)
        Entry(form_frame, textvariable=self.var_name, font=("Bahnschrift", 13), bg="#a5d8ff").grid(row=1, column=1)
        Entry(form_frame, textvariable=self.var_email, font=("Bahnschrift", 13), bg="#a5d8ff").grid(row=2, column=1)

        self.gender_combo = ttk.Combobox(form_frame, textvariable=self.var_gender, state="readonly",
                                         values=("Select", "Male", "Female"), font=("Bahnschrift", 12))
        self.gender_combo.current(0)
        self.gender_combo.grid(row=3, column=1)

        Entry(form_frame, textvariable=self.var_dob, font=("Bahnschrift", 13), bg="#a5d8ff").grid(row=4, column=1)
        Entry(form_frame, textvariable=self.var_contact, font=("Bahnschrift", 13), bg="#a5d8ff").grid(row=5, column=1)

        # ======== Course Listbox with Scrollbar ========
        course_frame = Frame(form_frame, bg="#1e1e2f")
        course_frame.grid(row=6, column=1, sticky="w") #places the frame next to the "Courses" label.

        self.course_listbox = Listbox(course_frame, selectmode=MULTIPLE, height=5,
                                    font=("Bahnschrift", 12), bg="#a5d8ff", width=22)
        self.course_listbox.pack(side=LEFT, fill=BOTH, expand=1)

        scroll_course = Scrollbar(course_frame, orient=VERTICAL, command=self.course_listbox.yview)
        scroll_course.pack(side=RIGHT, fill=Y)

        self.course_listbox.config(yscrollcommand=scroll_course.set)

        # ========= Buttons for CRUD =========
        btn_frame = Frame(form_frame, bg="#1e1e2f")
        btn_frame.grid(row=7, column=0, columnspan=2, pady=20)

        Button(btn_frame, text="Save", command=self.add, width=8, font=("Bahnschrift", 12, "bold"), bg="#0078D7", fg="white").grid(row=0, column=0, padx=5)
        Button(btn_frame, text="Update", command=self.update, width=8, font=("Bahnschrift", 12, "bold"), bg="#00B050", fg="white").grid(row=0, column=1, padx=5)
        Button(btn_frame, text="Delete", command=self.delete, width=8, font=("Bahnschrift", 12, "bold"), bg="#C00000", fg="white").grid(row=0, column=2, padx=5)
        Button(btn_frame, text="Clear", command=self.clear, width=8, font=("Bahnschrift", 12, "bold"), bg="#FFC000", fg="black").grid(row=0, column=3, padx=5)

        # ========= Search Frame =========
        search_frame = Frame(self.root, bg="#1e1e2f", padx=10, pady=10)
        search_frame.place(x=520, y=70, width=1060, height=60)

        Label(search_frame, text="Search by Roll No:", font=("Bahnschrift", 13), bg="#1e1e2f", fg="white").grid(row=0, column=0)
        Entry(search_frame, textvariable=self.var_search, font=("Bahnschrift", 13), bg="#a5d8ff").grid(row=0, column=1, padx=5)
        Button(search_frame, text="Search", command=self.search, width=10, font=("Bahnschrift", 12, "bold"), bg="#FF007F", fg="white").grid(row=0, column=2, padx=10)

        # ========= Table Frame =========
        table_frame = Frame(self.root, bg="#1e1e2f")
        table_frame.place(x=520, y=150, width=560, height=400)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.student_table = ttk.Treeview(table_frame, columns=("roll", "name", "email", "gender", "dob", "contact", "courses"),
                                          xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        for col in ["roll", "name", "email", "gender", "dob", "contact", "courses"]:
            self.student_table.heading(col, text=col.title()) #set the text at the top of each column
        self.student_table["show"] = "headings" #show only the column headings
        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease-1>", self.get_data) #happens when the user clicks and releases the left mouse button on a table row.

        # Load initial data
        self.load_courses()
        self.show()

    # ======== Database Functions ========
    def validate_course_limit(self):
        selected = self.course_listbox.curselection()
        if len(selected) > 5:
            messagebox.showerror("Limit Exceeded", "You can select up to 5 courses only.")
            return False
        return True
    
    def load_courses(self):
        self.course_listbox.delete(0, END)
        try:
            db_path = os.path.join(os.path.dirname(__file__), "rms.db")
            con = sqlite3.connect(db_path)
            cur = con.cursor()
            cur.execute("SELECT name FROM course")
            for row in cur.fetchall():
                self.course_listbox.insert(END, row[0])
        finally:
            con.close()

    def add(self):
        if not self.validate_course_limit():
            return  # Stop if course selection exceeds limit

        if not self.var_roll.get().strip():
            messagebox.showerror("Error", "Roll No is required", parent=self.root)
            return
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            # Check duplicate roll
            cur.execute("SELECT roll FROM student WHERE roll=?", (self.var_roll.get(),))
            if cur.fetchone():       #record is found, it means the same roll number already exists
                messagebox.showerror("Error", "Roll No already exists", parent=self.root)
                return

            cur.execute("""
                INSERT INTO student (roll, name, email, gender, dob, contact, admission, state, city, pin, address)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                self.var_roll.get(), self.var_name.get(), self.var_email.get(),
                self.var_gender.get(), self.var_dob.get(), self.var_contact.get(),
                "", "", "", "", ""
            ))

            selected_courses = [self.course_listbox.get(i) for i in self.course_listbox.curselection()]
            for course_name in selected_courses:
                cur.execute("SELECT cid FROM course WHERE name=?", (course_name,))
                course_id = cur.fetchone()[0] #retrieves the first column of the first row
                cur.execute("INSERT INTO student_courses (student_id, course_id) VALUES (?, ?)", (self.var_roll.get(), course_id))

            con.commit()
            messagebox.showinfo("Success", "Student added successfully", parent=self.root)
            self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error: {str(ex)}", parent=self.root)
        finally:
            con.close()
        self.load_courses()

    def show(self):
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        # con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute("""
                SELECT s.roll, s.name, s.email, s.gender, s.dob, s.contact,
                GROUP_CONCAT(c.name, ', ') AS courses
                FROM student s
                LEFT JOIN student_courses sc ON s.roll = sc.student_id
                LEFT JOIN course c ON sc.course_id = c.cid
                GROUP BY s.roll
            """)
            rows = cur.fetchall()
            self.student_table.delete(*self.student_table.get_children())
            for row in rows:
                self.student_table.insert("", END, values=row)
        finally:
            con.close()

    def get_data(self, ev):
        f = self.student_table.focus()
        row = self.student_table.item(f)["values"]
        if row:
            self.var_roll.set(row[0])
            self.var_name.set(row[1])
            self.var_email.set(row[2])
            self.var_gender.set(row[3])
            self.var_dob.set(row[4])
            self.var_contact.set(row[5])

            db_path = os.path.join(os.path.dirname(__file__), "rms.db")
            con = sqlite3.connect(db_path)
            cur = con.cursor()
            try:
                cur.execute("SELECT course_id FROM student_courses WHERE student_id=?", (row[0],))
                course_ids = [r[0] for r in cur.fetchall()] #creating a list of course IDs
                if course_ids:
                    cur.execute("SELECT name FROM course WHERE cid IN ({})".format(",".join("?"*len(course_ids))), course_ids)
                    course_names = [r[0] for r in cur.fetchall()]
                else:
                    course_names = []
            finally:
                con.close()

            self.course_listbox.selection_clear(0, END)
            for name in course_names:
                try:
                    idx = self.course_listbox.get(0, END).index(name)
                    self.course_listbox.selection_set(idx)
                except ValueError:
                    pass

    def update(self):
        if not self.validate_course_limit():
            return  # Stop if course selection exceeds limit
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            student_id = self.var_roll.get() 
            cur.execute("""
                UPDATE student SET name=?, email=?, gender=?, dob=?, contact=? WHERE roll=?
            """, (self.var_name.get(), self.var_email.get(), self.var_gender.get(),
                  self.var_dob.get(), self.var_contact.get(), student_id))

            cur.execute("DELETE FROM student_courses WHERE student_id=?", (student_id,))
            selected_courses = [self.course_listbox.get(i) for i in self.course_listbox.curselection()]
            for course_name in selected_courses:
                cur.execute("SELECT cid FROM course WHERE name=?", (course_name,))
                course_id = cur.fetchone()[0]
                cur.execute("INSERT INTO student_courses (student_id, course_id) VALUES (?, ?)", (student_id, course_id))

            con.commit()
            messagebox.showinfo("Success", "Student updated successfully", parent=self.root)
            self.show()
        finally:
            con.close()

    def delete(self):
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            cur.execute("DELETE FROM student_courses WHERE student_id=?", (self.var_roll.get(),))
            cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
            con.commit()
            messagebox.showinfo("Deleted", "Record Deleted Successfully", parent=self.root)
            self.show()
        finally:
            con.close()

    def clear(self):
        self.var_roll.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_dob.set("")
        self.var_contact.set("")
        self.course_listbox.selection_clear(0, END)

    def search(self):
        search_val = self.var_search.get().strip()
        if search_val == "":
            self.show()
            return
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            cur.execute("""
                SELECT s.roll, s.name, s.email, s.gender, s.dob, s.contact,
                GROUP_CONCAT(c.name, ', ') AS courses
                FROM student s
                LEFT JOIN student_courses sc ON s.roll = sc.student_id
                LEFT JOIN course c ON sc.course_id = c.cid
                WHERE s.roll=?
                GROUP BY s.roll
            """, (search_val,))
            rows = cur.fetchall()
            self.student_table.delete(*self.student_table.get_children())
            for row in rows:
                self.student_table.insert("", END, values=row)
        finally:
            con.close()


# ========= MAIN LOOP =========
if __name__ == "__main__":
    root = Tk()
    obj = studentClass(root)
    root.mainloop()
