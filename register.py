def load_image(filename):
    """Load an image from the images folder relative to this script."""
    base_path = os.path.dirname(__file__)  # folder where this script is located #Find the folder where the script is
    image_path = os.path.join(base_path, "images", filename)
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")
    return Image.open(image_path)

from tkinter import*
from tkinter import ttk, messagebox #provides combobox
#pip install pillow (pillow is a library which deals with images)
from PIL import Image, ImageTk 
#import pymysql 
import sqlite3
import os

#ImageTk helps deal with jpeg

class Register:
    def __init__(self,root):
        self.root = root
        self.root.title("Registration Window")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="#f9f9f3")
        #============background image===================
        bg_image = load_image("bg.jpeg")
        bg_image = bg_image.resize((1350, 700), Image.Resampling.LANCZOS)
        self.bg = ImageTk.PhotoImage(bg_image)
        bg = Label(self.root, image=self.bg).place(x=0, y=0, relwidth=1, relheight=1)

        #==== Resize and Set Left Image ====
        left_image = load_image("left.jpeg")
        left_image = left_image.resize((400, 500), Image.Resampling.LANCZOS)
        self.left = ImageTk.PhotoImage(left_image)
        left = Label(self.root, image=self.left).place(x=80, y=100, width=400, height=500)

        #====register frame====
        frame1 = Frame(self.root, bg="white")
        frame1.place(x=480, y=100, width=700, height= 500)

        title = Label(frame1, text="REGISTER HERE", font=("times new roman", 20, "bold"), bg="white", fg="brown").place(x=50, y=30)

        #======creating entry fields    Row1==================================
        f_name = Label(frame1, text="First Name:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=50, y=100)
        self.txt_fname = Entry(frame1, font=("times new roman", 15),bg="lightgray")
        self.txt_fname.place(x=50,y=130, width= 250)

        l_name = Label(frame1, text="Last Name:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=370, y=100)
        self.txt_lname = Entry(frame1, font=("times new roman", 15),bg="lightgray" )
        self.txt_lname.place(x=370,y=130, width= 250)
        #=============================Row2===================================================================
        contact = Label(frame1, text="Contact No:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=50, y=170)
        self.txt_contact = Entry(frame1, font=("times new roman", 15),bg="lightgray" )
        self.txt_contact.place(x=50,y=200, width= 250)

        email = Label(frame1, text="Email:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=370, y=170)
        self.txt_email = Entry(frame1, font=("times new roman", 15),bg="lightgray" )
        self.txt_email.place(x=370,y=200, width= 250)
       #=======================================Row3==========================================

        question = Label(frame1, text="Security Question:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=50, y=240)
        self.cmb_quest = ttk.Combobox(frame1, font=("times new roman", 13),state="readonly", justify=CENTER)
        self.cmb_quest['values']=("Select", "Your first Pet Name", "Your Birth Place", "Your Best Friend Name")
        self.cmb_quest.place(x=50,y=270, width= 250)
        self.cmb_quest.current(0)

        answer = Label(frame1, text="Answer:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=370, y=240)
        self.txt_answer = Entry(frame1, font=("times new roman", 15),bg="lightgray" )
        self.txt_answer.place(x=370,y=270, width= 250)
        #=============================Row4=====================================================================
        password = Label(frame1, text="Password:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=50, y=310)
        self.txt_password = Entry(frame1, font=("times new roman", 15),bg="lightgray" )
        self.txt_password.place(x=50,y=340, width= 250)
 
        cpassword = Label(frame1, text="Confirm Password:", font=("times new roman", 15, "bold"), bg="white", fg="grey").place(x=370, y=310)
        self.txt_cpassword = Entry(frame1, font=("times new roman", 15),bg="lightgray" )
        self.txt_cpassword.place(x=370,y=340, width= 250)
        
        #============================terms==========================================================================
        # Load and resize the image
        original_img = load_image("register.jpeg")
        resized_img = original_img.resize((180, 50))  # Set your desired width and height

        # Convert to Tkinter-compatible image
        self.btn_img = ImageTk.PhotoImage(resized_img)

        # Create button with resized image
        self.var_chk = IntVar()
        chk= Checkbutton(frame1, text="I Agree to The Terms & Conditions",variable= self.var_chk,  onvalue=1, offvalue=0,  bg= "white", font=("times new roman", 12)).place(x=50, y=380)
       
        btn_register = Button(frame1, image=self.btn_img, bd=0, cursor="hand2", command=self.register_data)
        btn_register.place(x=50, y=420)
        
        btn_login = Button(self.root, text="Sign In", command=self.login_window, font=("times new roman", 15, "bold"),bd=5, relief=SOLID, bg = "#f3eee8", cursor="hand2")
        btn_login.place(x=170, y=550, width = 200)

        #========================================Functions=============================
    def login_window(self):
        self.root.destroy()
        os.system("python login.py")  # Run login.py as a separate script
        
    def clear(self):
        self.txt_fname.delete(0, END)
        self.txt_lname.delete(0, END)
        self.txt_contact.delete(0, END)
        self.txt_email.delete(0, END)
        self.txt_password.delete(0, END)
        self.txt_cpassword.delete(0, END)
        self.txt_answer.delete(0, END)
        self.cmb_quest.current(0)

    def register_data(self):
            if self.txt_fname.get() == "" or self.txt_contact.get()=="" or self.txt_email.get()=="" or self.cmb_quest.get()=="Select" or self.txt_answer.get()=="" or self.txt_password.get()=="" or self.txt_cpassword.get()=="":
                messagebox.showerror("Error","All Fields are required", parent=self.root)
            elif self.txt_password.get()!=self.txt_cpassword.get():
                messagebox.showerror("Error","Password and Confirm Password should be same!", parent=self.root)
            elif self.var_chk.get()== 0:
                messagebox.showerror("Error","Please Agree our terms and conditions!", parent=self.root)

            else:
                try:
                    db_path = os.path.join(os.path.dirname(__file__), "rms.db")
                    con = sqlite3.connect(db_path)
                    cur = con.cursor()
                    cur.execute("select * from employee where email=?", (self.txt_email.get(),))
                    row = cur.fetchone()
                    #print(row)
                    if row != None:
                        messagebox.showerror("Error","User already exists, Please try with another email!", parent=self.root)
                    else:
                        cur.execute("insert into employee (f_name, l_name, contact,email,question,answer,password) values(?,?,?,?,?,?,?)",
                                        (self.txt_fname.get(),
                                        self.txt_lname.get(),
                                        self.txt_contact.get(), 
                                        self.txt_email.get(),
                                        self.cmb_quest.get(), 
                                        self.txt_answer.get(),
                                        self.txt_password.get(), 
                                        ))
                        con.commit()
                        con.close()
                        messagebox.showinfo("Success","Register Successful!", parent=self.root)
                        self.clear()
                        self.login_window()

                except Exception as es: 
                    messagebox.showerror("Error",f"Error due to: {str(es)}", parent=self.root)        

def main():
    root = Tk()
    obj = Register(root)
    root.mainloop()

if __name__ == "__main__":
    main()









