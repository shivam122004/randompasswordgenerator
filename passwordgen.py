import tkinter as tk
from tkinter import RIDGE, X, Tk, ttk, Frame, Label, Button, SUNKEN
from PIL import Image, ImageTk
from tkinter import messagebox
import string
import random

class password_gen:
    def __init__(self, root):
        self.root = root
        self.root.title("passwordgeneratorshivam")
        self.root.geometry("650x400+300+100")

        main_frame = Frame(self.root, bd=5, relief=RIDGE)
        main_frame.place(x=0, y=0, width=650, height=400)
           
        title_lbl = Label(main_frame, text="Password Generator", font=("times new roman", 30, "bold"), bg="black", fg="white")
        title_lbl.place(x=0, y=0, width=650, height=50)

        home_lbl= Label(main_frame, text="stay aware stay safe", font=("times new roman", 30, "bold"), bg="black", fg="white")
        home_lbl.place(x=0, y=400, width=650, height=40)

        

        img1 = Image.open(r"C:\Users\91620\OneDrive\Pictures\image.webp")
        img1 = img1.resize((650, 350), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        lblimg = Label(main_frame, image=self.photoimg1)
        lblimg.place(x=0, y=50, width=650, height=350)

        lengthlbl = Label(main_frame, text="Enter password length", font=("times new roman", 17, "bold"), fg="blue")
        lengthlbl.place(x=30, y=150, width=250, height=30)
         
        self.var_entry = tk.StringVar()
        entry_fill = ttk.Entry(main_frame, textvariable=self.var_entry, width=30, font=("times new roman", 17, "bold"))
        entry_fill.place(x=300, y=150, height=30)

        btn = Button(main_frame, text="Generate Password", font=("times new roman", 17, "bold"), bg="black", fg="white", bd=4, relief=SUNKEN, cursor="hand2", command=self.pass_generator)
        btn.place(x=30, y=200, width=555, height=40)

        self.showdata = Label(main_frame, text="", font=("times new roman", 17, "bold"), bg="white", fg="black", bd=4, relief=RIDGE)
        self.showdata.place(x=40, y=325, width=560)

    def pass_generator(self):
        if self.var_entry.get() == "":
            messagebox.showerror("Error", "Please enter the length of password", parent=self.root)
        else:
            try:
                num = int(self.var_entry.get())
                if num <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid positive integer", parent=self.root)
                return

            s1 = string.ascii_lowercase
            s2 = string.ascii_uppercase
            s3 = string.digits        
            s4 = string.punctuation
            s = list(s1 + s2 + s3 + s4)
            random.shuffle(s)
            password = ''.join(s[:num])
            self.showdata.config(text=password)

if __name__ == "__main__":
    root = Tk()
    app = password_gen(root)
    root.mainloop()