from tkinter import *
from PIL import Image, ImageTk  # pip install pillow
from tkinter import ttk, messagebox
import sqlite3
import os

class reportClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg="purple")
        self.root.focus_force()

        # ===title====
        title = Label(self.root, text="View Student Results", font=("goudy old style", 20, "bold"),
                      bg="orange", fg="#262626").place(x=10, y=15, width=1700, height=50)

        # ===search====
        self.var_search = StringVar()
        self.var_id = ""
        lbl_search = Label(self.root, text="Search By Roll No:", font=("goudy old style", 20, "bold"),
                           bg="white").place(x=280, y=100)
        txt_search = Entry(self.root, textvariable=self.var_search, font=("goudy old style", 20),
                           bg="lightyellow").place(x=520, y=100, width=150)
        btn_search = Button(self.root, text="Search", font=("goudy old style", 15, "bold"),
                            bg="#03a9f4", activebackground="#03a9f4",
                            fg="white", cursor="hand2", command=self.search).place(x=680, y=100, width=100, height=35)
        btn_clear = Button(self.root, text="Clear", font=("goudy old style", 15, "bold"),
                           bg="grey", activebackground="#03a9f4",
                           fg="white", cursor="hand2", command=self.clear).place(x=800, y=100, width=100, height=35)

        # ===LABELS======
        lbl_roll = Label(self.root, text="Roll No", font=("goudy old style", 15, "bold"),
                         bg="white", bd=2, relief=GROOVE).place(x=100, y=180, width=150, height=50)
        lbl_name = Label(self.root, text="Name", font=("goudy old style", 15, "bold"),
                         bg="white", bd=2, relief=GROOVE).place(x=250, y=180, width=150, height=50)

        # ===Table frame for multiple courses===
        frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        frame.place(x=420, y=180, width=650, height=250)

        scroll_y = Scrollbar(frame, orient=VERTICAL)
        scroll_x = Scrollbar(frame, orient=HORIZONTAL)
        self.CourseTable = ttk.Treeview(frame, columns=("cid", "course", "marks", "full", "per"),
                                        yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.CourseTable.xview)
        scroll_y.config(command=self.CourseTable.yview)

        self.CourseTable.heading("cid", text="Course ID")
        self.CourseTable.heading("course", text="Course Name")
        self.CourseTable.heading("marks", text="Marks Obtained")
        self.CourseTable.heading("full", text="Full Marks")
        self.CourseTable.heading("per", text="Percentage")
        self.CourseTable["show"] = "headings"

        self.CourseTable.column("cid", width=90)
        self.CourseTable.column("course", width=160)
        self.CourseTable.column("marks", width=120)
        self.CourseTable.column("full", width=120)
        self.CourseTable.column("per", width=100)
        self.CourseTable.pack(fill=BOTH, expand=1)

        # ===showing result====
        self.roll = Label(self.root, font=("goudy old style", 15, "bold"), bg="white", bd=2, relief=GROOVE)
        self.roll.place(x=100, y=230, width=150, height=50)
        self.name = Label(self.root, font=("goudy old style", 15, "bold"), bg="white", bd=2, relief=GROOVE)
        self.name.place(x=250, y=230, width=150, height=50)

        # ===delete button=========
        btn_delete = Button(self.root, text="Delete", font=("goudy old style", 15, "bold"),
                            bg="red", activebackground="#03a9f4",
                            fg="white", cursor="hand2", command=self.delete).place(x=520, y=440, width=150, height=35)

    # ===========================================================================================
    def search(self):
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            if self.var_search.get() == "":
                messagebox.showerror("Error", "Roll No should be required", parent=self.root)
                return

            # Get student info
            cur.execute("SELECT roll, name FROM student WHERE roll=?", (self.var_search.get(),))
            student = cur.fetchone()
            if student is None:
                messagebox.showerror("Error", "No student found with this Roll No", parent=self.root)
                return

            self.roll.config(text=student[0])
            self.name.config(text=student[1])

            # Fetch course results
            cur.execute("""
                SELECT c.cid, c.name, r.marks_ob, r.full_marks, r.per
                FROM result r
                JOIN course c ON r.course_id = c.cid
                WHERE r.student_id = ?
            """, (self.var_search.get(),))
            rows = cur.fetchall()

            self.CourseTable.delete(*self.CourseTable.get_children())

            if rows:
                for cid, cname, marks_ob, full_marks, per in rows:
                    try:
                        # Convert to float safely
                        marks = float(marks_ob)
                        total = float(full_marks)
                        if (per is None or per == "") and total > 0:
                            per = round((marks / total) * 100, 2)
                        elif total == 0:
                            per = 0
                    except:
                        per = "N/A"

                    self.CourseTable.insert('', END, values=(cid, cname, marks_ob, full_marks, per))  #Adds the calculated or original values into the Treeview table
            else:
                messagebox.showinfo("Info", "No results found for this student", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def clear(self):
        self.var_id = ""
        self.roll.config(text="")
        self.name.config(text="")
        self.var_search.set("")
        self.CourseTable.delete(*self.CourseTable.get_children())

    def delete(self):
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            selected = self.CourseTable.focus() #gets the currently selected row in the Treeview table
            if not selected:
                messagebox.showerror("Error", "Select a course result to delete", parent=self.root)
                return

            data = self.CourseTable.item(selected)['values']
            if not data:
                messagebox.showerror("Error", "Invalid selection", parent=self.root)
                return

            course_id = data[0]
            op = messagebox.askyesno("Confirm", f"Do you really want to delete result for Course ID {course_id}?", parent=self.root)
            if op:
                cur.execute("DELETE FROM result WHERE student_id=? AND course_id=?", (self.var_search.get(), course_id))
                con.commit()
                messagebox.showinfo("Delete", "Result deleted successfully", parent=self.root)
                self.search()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()


if __name__ == "__main__":
    root = Tk()
    obj = reportClass(root)
    root.mainloop()
