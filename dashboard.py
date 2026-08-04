import os
from tkinter import*
from PIL import Image,ImageTk  #pip install pillow
from course import CourseClass
from student import studentClass
from result import resultClass
from report import reportClass
from login import Login_System
from tkinter import messagebox, ttk
import sqlite3
class RMS:
    def __init__(self,root):
       self.root=root
       self.root.title("Student Result Management System")
       self.root.geometry("1530x780+0+0")
       self.root.config(bg="#322053")
       self.con = sqlite3.connect(database="rms.db")
       self.cur = self.con.cursor()

       #icons
       script_dir=os.path.dirname(os.path.abspath(__file__))
       image_path=os.path.join(script_dir,"images","student.png")
       print("Image path:",image_path)
       self.logo_dash=ImageTk.PhotoImage(file=image_path) #load image into photoimage to display on GUI

       #title
       title=Label(self.root,text="STUDENT RESULT MANAGEMENT SYSTEM",compound=LEFT,padx=10,image=self.logo_dash,font=("Bahnschrift",20,"bold"),bg="black",fg="white")
       title.place(x=0,y=0,relwidth=1,height=50)
       
       #Menu
       M_Frame=LabelFrame(self.root,text="Menu",font=("times new roman",15),bg="orange")
       M_Frame.place(x=10,y=70,width=1490,height=80)

       btn_course=Button(M_Frame,text="COURSE",font=("Bahnschrift",15,"bold"),bg="yellow",fg="black",cursor="hand2",command=self.add_course).place(x=20,y=5,width=200,height=40)
       btn_student=Button(M_Frame,text="STUDENT",font=("Bahnschrift",15,"bold"),bg="yellow",fg="black",cursor="hand2", command=self.add_student).place(x=270,y=5,width=200,height=40)
       btn_result=Button(M_Frame,text="RESULT",font=("Bahnschrift",15,"bold"),bg="yellow",fg="black",cursor="hand2", command=self.add_result).place(x=520,y=5,width=200,height=40)
       btn_view=Button(M_Frame,text="VIEW RESULTS",font=("Bahnschrift",15,"bold"),bg="yellow",fg="black",cursor="hand2", command=self.add_report).place(x=770,y=5,width=200,height=40)
       btn_logout=Button(M_Frame,text="LOGOUT",command=self.logout, font=("Bahnschrift",15,"bold"),bg="yellow",fg="black",cursor="hand2").place(x=1020,y=5,width=200,height=40)
       btn_exit=Button(M_Frame,text="EXIT",command=self.exit,font=("Bahnschrift",15,"bold"),bg="yellow",fg="black",cursor="hand2").place(x=1270,y=5,width=200,height=40)

       #content window
       script_dir=os.path.dirname(os.path.abspath(__file__))
       image_path=os.path.join(script_dir,"images", "rms front pic.png")
       print ("Looking for image at:", image_path)
       print("File exists:",os.path.exists(image_path))
       if os.path.exists(image_path):
           self.bg_img=Image.open(image_path)
           self.bg_img = self.bg_img.resize((920,350), Image.Resampling.LANCZOS)
           self.bg_img=ImageTk.PhotoImage(self.bg_img)
           self.lbl_bg=Label(self.root,image=self.bg_img,bd=0).place(x=550,y=200) 
       else:
           print("Image not found at:",image_path)
       
       #update_details
       self.lbl_course=Label(self.root,text="Total Courses\n[0]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#e4064c",fg="white")
       self.lbl_course.place(x=550,y=600,width=300,height=100)
       self.lbl_student=Label(self.root,text="Total Students\n[0]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#069ae4",fg="white")
       self.lbl_student.place(x=870,y=600,width=300,height=100)
       self.lbl_result=Label(self.root,text="Total Results\n[0]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#ce06e4",fg="white")
       self.lbl_result.place(x=1190,y=600,width=300,height=100)
 
       #footer #section at the bottom of a window that usually contains information
       footer=Label(self.root,text="SRMS-Student Result Management System\nContact Us for any Queries: +923367452757",font=("goudy old style",12),bg="black",fg="white").pack(side=BOTTOM,fill=X)
       self.update_details()
       
    def update_details(self):
        db_path = os.path.join(os.path.dirname(__file__), "rms.db")
        con = sqlite3.connect(db_path)
        cur=con.cursor()
        try:
            cur.execute("select * from course")
            cr=cur.fetchall()
            self.lbl_course.config(text=f"Total Courses\n[{str(len(cr))}]")

            cur.execute("select * from student")
            cr=cur.fetchall()
            self.lbl_student.config(text=f"Total Students\n[{str(len(cr))}]")

            cur.execute("select * from result")
            cr=cur.fetchall()
            self.lbl_result.config(text=f"Total Result\n[{str(len(cr))}]")

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}") 

        self.root.after(5000, self.update_details)
    
    def add_course(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=CourseClass(self.new_win)

    def add_student(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=studentClass(self.new_win) 
    
    def add_result(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=resultClass(self.new_win)

    def add_report(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=reportClass(self.new_win)

    def logout(self):
        op = messagebox.askyesno("Confirm", "Do you really want to logout?", parent=self.root)
        if op==True:
            self.root.destroy()
            os.system("python login.py")

    def exit(self):
        op = messagebox.askyesno("Confirm", "Do you really want to Exit?", parent=self.root)
        if op==True:
            self.root.destroy()

def main():
     root = Tk()
     obj = RMS(root)
     root.mainloop()

if __name__ == "__main__":
     main()
# if __name__=="__main__":
#      root=Tk()
#      obj=RMS(root)
#      root.mainloop()
