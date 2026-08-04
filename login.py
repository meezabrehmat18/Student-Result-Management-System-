def load_image(filename):
    """Load an image from the images folder relative to this script."""
    base_path = os.path.dirname(__file__)  # folder where this script is
    image_path = os.path.join(base_path, "images", filename)
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")
    return Image.open(image_path)

from tkinter import*
from tkinter import messagebox, ttk
from PIL import Image, ImageTk 
#import pymysql
import os
import sqlite3 

class Login_System:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.geometry("1350x700+0+0")

        #======================ALL IMAGES==============
        base_path = os.path.dirname(__file__)
        image_path = os.path.join(base_path, "images", "bg3.jpg")
        self.bg_icon = Image.open(image_path)
        self.bg_icon = self.bg_icon.resize((1350, 700), Image.Resampling.LANCZOS)
        self.bg_icon = ImageTk.PhotoImage(self.bg_icon)

        self.user_icon = load_image("studenticon.jpg")
        self.user_icon = Image.open(image_path)
        self.user_icon = self.user_icon.resize((40, 40), Image.Resampling.LANCZOS)  # Resize as needed
        self.user_icon = ImageTk.PhotoImage(self.user_icon)

        self.pass_icon = load_image("passwordicon.png")
        self.pass_icon = self.pass_icon.resize((40, 40), Image.Resampling.LANCZOS)  # Resize to 40x40 pixels
        self.pass_icon = ImageTk.PhotoImage(self.pass_icon)        
        
        self.logo_icon   = load_image("studentlogo.png")
        self.logo_icon = self.logo_icon.resize((150, 150), Image.Resampling.LANCZOS)  # Resize to 150x150 pixels
        self.logo_icon = ImageTk.PhotoImage(self.logo_icon)        

        bg = Label(self.root, image=self.bg_icon)
        bg.place(x=0, y=0, relwidth=1, relheight=1)


        #=================VARIABLES===============
        
        #================LABELS==============
        title = Label(self.root, text="Login System", font=("times new roman", 40, "bold"), bg ="yellow", fg="red", bd=10, relief=GROOVE)
        title.place(x=0, y=0, relwidth=1)

        Login_Frame = Frame(self.root, bg="white")
        Login_Frame.place(x=450, y=150)
        
        logolbl = Label(Login_Frame, image=self.logo_icon, bd=0).grid(row=0, columnspan=2, pady=20)
        lblemail = Label(Login_Frame, text="Email", image=self.user_icon, compound=LEFT, bg="white",font=("times new roman", 20, "bold")).grid(row=1, column=0, padx=20, pady=10) 
        self.txt_email = Entry(Login_Frame, bd=5, relief=GROOVE, font=("", 15))
        self.txt_email.grid(row=1, column=1,padx=20)

        lblpass = Label(Login_Frame, text="Password", image=self.pass_icon, compound=LEFT, bg="white",font=("times new roman", 20, "bold")).grid(row=2, column=0, padx=20, pady=10) 
        self.txt_pass = Entry(Login_Frame, bd=5, relief=GROOVE, font=("", 15), show="*")
        self.txt_pass.grid(row=2, column=1,padx=20)

        btn_log=Button(Login_Frame, cursor="hand2", text="Login", width=15, font=("times new roman", 14, "bold"), bg="blue", fg="white", command=self.login)
        btn_log.grid(row=3, column=1, pady=10) #changes the mouse cursor to a hand when hovering.
        
        btn_forget = Button(Login_Frame, cursor="hand2",command=self.forget_password_window, text="Forget Password?", font=("times new roman", 10), bg="white", bd=0, fg="red")
        btn_forget.grid(row=4, column=0, pady=10, padx= 5)
        btn_reg = Button(Login_Frame, cursor="hand2", text="Register new Account?", font=("times new roman", 10), bg="white", bd=0, fg="red", command=self.register_window)
        btn_reg.grid(row=3, column=0, pady=10, padx=5)
    
    def reset(self):
        self.cmb_quest.current(0)
        self.txt_new_pass.delete(0,END)
        self.txt_answer.delete(0,END)
        self.txt_pass.delete(0,END)
        self.txt_email.delete(0,END)
        
    def forget_password(self):
        if self.cmb_quest.get()== "Select" or self.txt_answer.get()=="" or self.txt_new_pass.get()=="":
            messagebox.showerror("Error", "All fields are required", parent= self.root2) 
        else:
            try:
                db_path = os.path.join(os.path.dirname(__file__), "rms.db")
                con = sqlite3.connect(db_path)
                #cursor helps executing query
                cur = con.cursor()
                cur.execute("select * from employee where email= ? and question=? and answer=?",(self.txt_email.get(), self.cmb_quest.get(), self.txt_answer.get()))   
                row = cur.fetchone()
                if row ==  None:
                    messagebox.showerror("Error", "Please select the correct security Question/ Enter Answer!", parent=self.root2)    
                else:
                    cur.execute("update employee set password= ? where email=? ",(self.txt_new_pass.get(), self.txt_email.get())) 
                    con.commit()
                    con.close()
                    messagebox.showinfo("Success", "Your Password has been reset, Please login with new password!", parent=self.root2)
                    self.reset()
                    self.root2.destroy()
            except Exception as es: 
                    messagebox.showerror("Error", f"Error due to: {str(es)}", parent=self.root)    

    def forget_password_window(self):
        if self.txt_email.get() == "":
            messagebox.showerror("Error", "Please enter the email address to reset your password!", parent=self.root)
        else:
            try:
                db_path = os.path.join(os.path.dirname(__file__), "rms.db")
                con = sqlite3.connect(db_path)
                #cursor helps executing query
                cur = con.cursor()
                cur.execute("select * from employee where email= ?",(self.txt_email.get(),))  
                row = cur.fetchone()
                if row ==  None:
                    messagebox.showerror("Error", "Please enter the valid email address to reset your password!", parent=self.root)
    
                else:
                    con.close()
                    self.root2 = Toplevel()
                    self.root2.title("Forget Password")
                    self.root2.geometry("350x400+495+150")
                    #bringing focus to this
                    self.root2.focus_force()
                    self.root2.grab_set()
                    self.root2.config(bg="white")
                    t = Label(self.root2, text="Forget Password", font=("times new roman", 20, "bold"), bg="white", fg="red").place(x=0, y=10, relwidth=1)
                    #=======================================Forget Password==========================================
                    question = Label(self.root2, text="Security Question:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=50, y=100)
                    self.cmb_quest = ttk.Combobox(self.root2, font=("times new roman", 13),state="readonly", justify=CENTER)
                    self.cmb_quest['values']=("Select", "Your first Pet Name", "Your Birth Place", "Your Best Friend Name")
                    self.cmb_quest.place(x=50,y=130, width= 250)
                    self.cmb_quest.current(0)

                    answer = Label(self.root2, text="Answer:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=50, y=180)
                    self.txt_answer = Entry(self.root2, font=("times new roman", 15),bg="lightgray" )
                    self.txt_answer.place(x=50,y=210, width= 250)

                    new_password = Label(self.root2, text="New Password:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=50, y=260)
                    self.txt_new_pass = Entry(self.root2, font=("times new roman", 15),bg="lightgray" )
                    self.txt_new_pass.place(x=50,y=290, width= 250)
                    btn_change_password = Button(self.root2, text="Reset Password",command=self.forget_password, bg="green", fg="white", font=("times new roman", 15, "bold")).place(x=90, y=340)
    
            except Exception as es:
                messagebox.showerror("Error", f"Error due to: {str(es)}", parent=self.root)    
            

    def register_window(self):
        self.root.destroy()
        os.system("python register.py")  # Run login.py as a separate script
            
    def login(self):
        if self.txt_email.get()== ""or self.txt_pass.get()=="":
            messagebox.showerror("Error", "All fields are required!", parent=self.root)    
        else:
            try:
                db_path = os.path.join(os.path.dirname(__file__), "rms.db")
                con = sqlite3.connect(db_path)
                cur = con.cursor()
                cur.execute("select * from employee where email= ? and password=?",(self.txt_email.get(), self.txt_pass.get()))  
                row = cur.fetchone()
                if row ==  None:
                    messagebox.showerror("Error", "Invalid Username and Password", parent=self.root)
                else:
                    messagebox.showinfo("Success", f"Welcome!: {self.txt_email.get()}", parent=self.root)
                    self.root.destroy()
                    os.system("python dashboard.py")
            except Exception as es:
                messagebox.showerror("Error", f"Error due to: {str(es)}", parent=self.root)    
            finally:
                if 'con' in locals():
                    con.close()
        
def main():
    root = Tk()
    obj = Login_System(root)
    root.mainloop()

if __name__ == "__main__":
    main()
#ensure program runs when file runs directly
