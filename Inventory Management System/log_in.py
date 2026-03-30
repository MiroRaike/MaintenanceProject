from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
import os
import style

# ------------------ BASE PATH SETUP ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")
BILL_DIR = os.path.join(BASE_DIR, "bill")

os.makedirs(BILL_DIR, exist_ok=True)
# ---------------------------------------------------

class loginClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500")
        self.root.config(bg=style.BGCOLORWHITE)
        self.root.resizable(False, False)
        self.root.focus_force()

        self.blll_list = []
        self.var_invoice = StringVar()

        # --------------- title ---------------------
        lbl_title = Label(
            self.root,
            text="Log In",
            font=("goudy old style", 30),
            bg="#184a45",
            fg=style.BGCOLORWHITE,
            bd=3,
            relief=RIDGE
        ).pack(side=TOP, fill=X, padx=10, pady=20)

        lbl_invoice = Label(self.root, text="EmployeeID", font=style.FONTROMANSMALL, bg=style.BGCOLORWHITE)
        lbl_invoice.place(x=160, y=100)

        txt_invoice = Entry(self.root, textvariable=self.var_invoice, font=style.FONTROMANSMALL, bg="lightyellow")
        txt_invoice.place(x=160, y=150, width=180, height=28)

        lbl_invoice = Label(self.root, text="Password", font=style.FONTROMANSMALL, bg=style.BGCOLORWHITE)
        lbl_invoice.place(x=160, y=200)

        txt_invoice = Entry(self.root, textvariable=self.var_invoice, font=style.FONTROMANSMALL, bg="lightyellow")
        txt_invoice.place(x=160, y=250, width=180, height=28)

        btn_search = Button(
            self.root, text="Log In", command=self.search,
            font=style.FONTROMANSMALLBOLD,
            bg="#2196f3", fg=style.BGCOLORWHITE, cursor="hand2"
        ).place(x=160, y=300, width=180, height=28)

        # ------------- image -----------------
        image_path = os.path.join(IMAGE_DIR, "cat2.jpg")
        self.bill_photo = Image.open(image_path)
        self.bill_photo = self.bill_photo.resize((450, 300))
        self.bill_photo = ImageTk.PhotoImage(self.bill_photo)

        lbl_image = Label(self.root, image=self.bill_photo, bd=0)
        lbl_image.place(x=700, y=110)

    # -------------------------------------------------------

    def get_data(self, ev):
        index_ = self.Sales_List.curselection()
        if not index_:
            return

        file_name = self.Sales_List.get(index_)
        self.bill_area.delete('1.0', END)

        file_path = os.path.join(BILL_DIR, file_name)
        with open(file_path, 'r') as fp:
            for i in fp:
                self.bill_area.insert(END, i)

    def search(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_searchby.get()=="Select":
                messagebox.showerror("Error","Select Search By option",parent=self.root)
            elif self.var_searchtxt.get()=="":
                messagebox.showerror("Error","Search input should be required",parent=self.root)
            else:
                cur.execute("select * from employee where "+self.var_searchby.get()+" LIKE '%"+self.var_searchtxt.get()+"%'")
                rows=cur.fetchall()
                if len(rows)!=0:
                    self.EmployeeTable.delete(*self.EmployeeTable.get_children())
                    for row in rows:
                        self.EmployeeTable.insert('',END,values=row)
                else:
                    messagebox.showerror("Error","No record found!!!",parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}")


if __name__ == "__main__":
    root = Tk()
    obj = loginClass(root)
    root.mainloop()
