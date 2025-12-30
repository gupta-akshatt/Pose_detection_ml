from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import pymysql

class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Registration Window")
        self.root.geometry("1080x720")
        self.root.config(bg="white")

        # Background image
        self.bg_image = Image.open("assets/images/bgr.jpg")
        self.bg_image = self.bg_image.resize((1080, 720), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(self.bg_image)
        bg_label = Label(self.root, image=self.bg)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Left panel with image
        self.left_image = Image.open("assets/images/left.png")
        # self.left_image = Image.open("assets/images/left1.jpeg")
        self.left_image = self.left_image.resize((350, 720), Image.ANTIALIAS)
        self.left = ImageTk.PhotoImage(self.left_image)
        self.left_label = Label(self.root, image=self.left)
        self.left_label.place(x=0, y=0, width=350, height=720)

        # Sign In button on left
        btn_login = Button(self.root, text="Sign In", command=self.login_window,
                           font=("times new roman", 14, "bold"), fg="white", bg="#0a6f9e", cursor="hand2")
        btn_login.place(x=120, y=550, width=100)

        # Registration frame (centered)
        frame1 = Frame(self.root, bg="white")
        frame1.place(x=400, y=50, width=650, height=600)

        # Title
        Label(frame1, text="REGISTER HERE", font=("times new roman", 20, "bold"), bg="white", fg="green").place(x=200, y=20)

        # Row 1
        Label(frame1, text="First Name", font=("times new roman", 15, "bold"), bg="white").place(x=50, y=70)
        self.txt_fname = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_fname.place(x=50, y=100, width=250)

        Label(frame1, text="Last Name", font=("times new roman", 15, "bold"), bg="white").place(x=330, y=70)
        self.txt_lname = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_lname.place(x=330, y=100, width=250)

        # Row 2
        Label(frame1, text="Contact Number", font=("times new roman", 15, "bold"), bg="white").place(x=50, y=140)
        self.txt_contact = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_contact.place(x=50, y=170, width=250)

        Label(frame1, text="E-Mail", font=("times new roman", 15, "bold"), bg="white").place(x=330, y=140)
        self.txt_email = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_email.place(x=330, y=170, width=250)

        # Row 3
        Label(frame1, text="D.O.B", font=("times new roman", 15, "bold"), bg="white").place(x=50, y=210)
        self.txt_dob = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_dob.place(x=50, y=240, width=250)

        Label(frame1, text="Gender", font=("times new roman", 15, "bold"), bg="white").place(x=330, y=210)
        self.gender_var = StringVar()
        Radiobutton(frame1, text="Male", variable=self.gender_var, value="Male", bg="white").place(x=330, y=240)
        Radiobutton(frame1, text="Female", variable=self.gender_var, value="Female", bg="white").place(x=400, y=240)

        # Row 4
        Label(frame1, text="Password", font=("times new roman", 15, "bold"), bg="white").place(x=50, y=280)
        self.txt_password = Entry(frame1, font=("times new roman", 15), bg="lightgray", show='*')
        self.txt_password.place(x=50, y=310, width=250)

        Label(frame1, text="Confirm Password", font=("times new roman", 15, "bold"), bg="white").place(x=330, y=280)
        self.txt_cpassword = Entry(frame1, font=("times new roman", 15), bg="lightgray", show='*')
        self.txt_cpassword.place(x=330, y=310, width=250)

        # Terms and Register
        self.var_chk = IntVar()
        Checkbutton(frame1, text="I Agree The Terms And Conditions", variable=self.var_chk,
                    onvalue=1, offvalue=0, bg="white", font=("times new roman", 12)).place(x=50, y=360)

        Button(frame1, text="REGISTER NOW", command=self.register_data,
               font=("times new roman", 18, "bold"), fg="white", bg="green", cursor="hand2").place(x=200, y=420, width=250)

    def clear(self):
        self.txt_fname.delete(0, END)
        self.txt_lname.delete(0, END)
        self.txt_contact.delete(0, END)
        self.txt_email.delete(0, END)
        self.txt_dob.delete(0, END)
        self.txt_password.delete(0, END)
        self.txt_cpassword.delete(0, END)
        self.gender_var.set("")

    def login_window(self):
        self.root.destroy()
        import login

    def register_data(self):
        if self.txt_fname.get() == "" or self.txt_contact.get() == "" or self.txt_email.get() == "" or \
           self.txt_password.get() == "" or self.txt_cpassword.get() == "" or self.txt_dob.get() == "":
            messagebox.showerror("Error", "All Fields Are Required.", parent=self.root)
        elif self.txt_password.get() != self.txt_cpassword.get():
            messagebox.showerror("Error", "Passwords do not match.", parent=self.root)
        elif self.var_chk.get() == 0:
            messagebox.showerror("Error", "Please agree to the Terms & Conditions.", parent=self.root)
        else:
            try:
                con = pymysql.connect(host="localhost", user="root", password="", database="members")
                cur = con.cursor()
                cur.execute("select * from members where email=%s", self.txt_email.get())
                row = cur.fetchone()
                if row is not None:
                    messagebox.showerror("Error", "User Already Exists", parent=self.root)
                else:
                    cur.execute("insert into members(f_name, l_name, contact, email, password) values(%s, %s, %s, %s, %s)",
                                (self.txt_fname.get(),
                                 self.txt_lname.get(),
                                 self.txt_contact.get(),
                                 self.txt_email.get(),
                                 self.txt_password.get()))
                    con.commit()
                    con.close()
                    messagebox.showinfo("Success", "Registration Successful", parent=self.root)
                    self.clear()
            except Exception as es:
                messagebox.showerror("Error", f"Error due to: {str(es)}", parent=self.root)

# Run the window
if __name__ == "__main__":
    root = Tk()
    obj = Register(root)
    root.mainloop()
