from tkinter import *
from PIL import Image, ImageTk  # pip install pillow
from tkinter import ttk, messagebox
import sqlite3
import os
def load_image(filename):
    """
    Load an image from the 'images' folder relative to this script.
    Raises FileNotFoundError if the file is missing.
    """
    base_path = os.path.dirname(__file__)  # folder where the script is located
    image_path = os.path.join(base_path, "images", filename)
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")
    return Image.open(image_path)

class resultClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg="white")
        self.root.focus_force()

        # ===title====
        title = Label(self.root, text="Add Student Results", font=("goudy old style", 20, "bold"),
                      bg="orange", fg="#262626").place(x=10, y=15, width=1700, height=50)

        # ===variables===
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_course = StringVar()
        self.var_marks = StringVar()
        self.var_full_marks = StringVar()
        self.roll_list = []
        self.course_id_map = {}
        self.fetch_courses()
        self.fetch_roll()

        # ===labels===
        lbl_select = Label(self.root, text="Select Student", font=("goudy old style", 20, "bold"),
                           bg="white").place(x=50, y=100)
        lbl_name = Label(self.root, text="Name", font=("goudy old style", 20, "bold"),
                         bg="white").place(x=50, y=160)
        lbl_course = Label(self.root, text="Course", font=("goudy old style", 20, "bold"),
                           bg="white").place(x=50, y=220)
        lbl_marks_ob = Label(self.root, text="Marks Obtained", font=("goudy old style", 20, "bold"),
                             bg="white").place(x=50, y=280)
        lbl_full_marks = Label(self.root, text="Full Marks", font=("goudy old style", 20, "bold"),
                               bg="white").place(x=50, y=340)

        # ===student combobox===
        self.txt_student = ttk.Combobox(self.root, textvariable=self.var_roll, values=self.roll_list,
                                        font=("goudy old style", 15, "bold"), state='readonly', justify=CENTER)
        self.txt_student.place(x=280, y=100, width=200)
        self.txt_student.set("Select")

        # ===search button=== 
        btn_search = Button(self.root, text="Search", font=("goudy old style", 15, "bold"),
                            bg="#03a9f4", activebackground="#03a9f4", fg="white",
                            cursor="hand2", command=self.search).place(x=500, y=100, width=100, height=28)

        # ===entry fields===
        txt_name = Entry(self.root, textvariable=self.var_name, font=("goudy old style", 20, "bold"),
                         bg='lightyellow', state="readonly")
        txt_name.place(x=280, y=160, width=320)

        # ===course dropdown===
        self.course_menu = ttk.Combobox(self.root, textvariable=self.var_course,
                                        font=("goudy old style", 15, "bold"), state='readonly', justify=CENTER)
        self.course_menu.place(x=280, y=220, width=320)
        self.course_menu['values'] = ['Select Course']
        self.course_menu.current(0)

        txt_marks = Entry(self.root, textvariable=self.var_marks, font=("goudy old style", 20, "bold"),
                          bg='lightyellow')
        txt_marks.place(x=280, y=280, width=320)

        txt_full_marks = Entry(self.root, textvariable=self.var_full_marks, font=("goudy old style", 20, "bold"),
                               bg='lightyellow')
        txt_full_marks.place(x=280, y=340, width=320)

        # ===buttons===
        btn_add = Button(self.root, text="Submit", font=("times new roman", 15), bg="lightgreen",
                         activebackground="lightgreen", cursor="hand2", command=self.add)
        btn_add.place(x=300, y=420, width=120, height=35)

        btn_clear = Button(self.root, text="Clear", font=("times new roman", 15), bg="lightgray",
                           activebackground="lightgray", cursor="hand2", command=self.clear)
        btn_clear.place(x=430, y=420, width=120, height=35)

        # ===image===
        self.bg_img = load_image("result.jpeg")
        self.bg_img = self.bg_img.resize((500, 300), Image.Resampling.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)
        self.lbl_bg = Label(self.root, image=self.bg_img).place(x=630, y=100)

    # ===fetch courses===
    def fetch_courses(self):
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            cur.execute("SELECT cid, name FROM course")
            rows = cur.fetchall()
            for cid, name in rows:
                self.course_id_map[name] = cid
        except Exception as ex:
            messagebox.showerror("Error", f"Error fetching courses: {str(ex)}")
        finally:
            con.close()

    # ===fetch student rolls===
    def fetch_roll(self): 
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            cur.execute("select roll from student")
            rows = cur.fetchall()
            if len(rows) > 0:
                for row in rows:
                    self.roll_list.append(row[0])
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    # ===search student===
    def search(self):
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            cur.execute("SELECT name FROM student WHERE roll=?", (self.var_roll.get(),))
            row = cur.fetchone()
            if row:
                self.var_name.set(row[0])
                self.student_id = self.var_roll.get()

                # Fetch enrolled courses from junction table
                cur.execute("""
                    SELECT c.name FROM course c
                    INNER JOIN student_courses sc ON c.cid = sc.course_id
                    WHERE sc.student_id = ?
                """, (self.student_id,))
                course_rows = cur.fetchall()

                if course_rows:
                    course_names = [r[0] for r in course_rows]
                    self.course_menu['values'] = course_names
                    self.course_menu.current(0)
                    self.var_course.set(course_names[0])
                else:
                    self.course_menu['values'] = ['No Courses Found']
                    self.course_menu.current(0)
                    self.var_course.set('')

            else:
                messagebox.showerror("Error", "No record found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    # ===add result===
    def add(self):
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()
        try:
            if self.var_name.get() == "":
                messagebox.showerror("Error", "Please first search student record!", parent=self.root)
                return
            if self.var_course.get() == "" or self.var_course.get() == "Select Course":
                messagebox.showerror("Error", "Please select a course!", parent=self.root)
                return

            course_name = self.var_course.get()
            course_id = self.course_id_map.get(course_name)

            cur.execute("SELECT * FROM result WHERE student_id=? AND course_id=?", (self.var_roll.get(), course_id))
            row = cur.fetchone()
            if row:
                messagebox.showerror("Error", "Result already present", parent=self.root)
            else:
                cur.execute("""
                    INSERT INTO result (student_id, course_id, marks_ob, full_marks, per)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    self.var_roll.get(),
                    course_id,
                    self.var_marks.get(),
                    self.var_full_marks.get(),
                    ""  # percentage handled elsewhere
                ))
                con.commit()
                messagebox.showinfo("Success", "Result Added Successfully", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            con.close()

    # ===clear fields===
    def clear(self):
        self.var_roll.set("Select")
        self.var_name.set("")
        self.var_course.set("")
        self.var_marks.set("")
        self.var_full_marks.set("")
        self.course_menu['values'] = ['Select Course']
        self.course_menu.current(0)
        self.student_id = None

if __name__ == "__main__":
    root = Tk()
    obj = resultClass(root)
    root.mainloop()
