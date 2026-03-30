from PIL import Image, ImageTk
from tkinter import messagebox, PhotoImage, Button, Label, Frame, Toplevel, RIDGE, TOP, X,  BOTTOM,  LEFT, Tk
import time
import sqlite3
import os

from employee import employeeClass
from supplier import supplierClass
from category import categoryClass
from product import productClass
from sales import salesClass
from log_in import loginClass

# ------------------ BASE PATH SETUP ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")
BILL_DIR = os.path.join(BASE_DIR, "bill")

os.makedirs(BILL_DIR, exist_ok=True)
# ---------------------------------------------------

class IMS:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700")
        self.root.resizable(False, False)
        self.root.config(bg="white")

        # ------------- title --------------
        self.icon_title = PhotoImage(file=os.path.join(IMAGE_DIR, "logo1.png"))
        title = Label(
            self.root,
            text="Inventory Management System",
            image=self.icon_title,
            compound=LEFT,
            font=("times new roman", 40, "bold"),
            bg="#010c48",
            fg="white",
            anchor="w",
            padx=20
        ).place(x=0, y=0, relwidth=1, height=70)

        # ------------ logout button -----------
        self.btn_login = Button(
            self.root, text="Log in",
            command=self.login,
            font=("times new roman", 15, "bold"),
            bg="purple", cursor="hand2"
        ).place(x=950, y=10, height=50, width=150)


        btn_logout = Button(
            self.root, text="Logout",
            font=("times new roman", 15, "bold"),
            bg="yellow", cursor="hand2"
        ).place(x=1150, y=10, height=50, width=150)

        # ------------ clock -----------------
        self.lbl_clock = Label(
            self.root,
            text="Welcome to Inventory Management System\t\t Date: DD:MM:YYYY\t\t Time: HH:MM:SS",
            font=("times new roman", 15),
            bg="#4d636d", fg="white"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)

        # ---------------- left menu ---------------
        self.MenuLogo = Image.open(os.path.join(IMAGE_DIR, "menu_im.png"))
        self.MenuLogo = self.MenuLogo.resize((200, 200))
        self.MenuLogo = ImageTk.PhotoImage(self.MenuLogo)

        LeftMenu = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        LeftMenu.place(x=0, y=102, width=200, height=565)

        lbl_menuLogo = Label(LeftMenu, image=self.MenuLogo)
        lbl_menuLogo.pack(side=TOP, fill=X)

        lbl_menu = Label(
            LeftMenu, text="Menu",
            font=("times new roman", 20),
            bg="#009688"
        ).pack(side=TOP, fill=X)
        

        self.icon_side = PhotoImage(file=os.path.join(IMAGE_DIR, "side.png"))

        # ----------- buttons ----------------

        listOfButtons = [
            ("Employee", self.employee),
            ("Supplier", self.supplier),
            ("Category", self.category),
            ("Products", self.product),
            ("Sales", self.sales),
            ("Exit", self.root.destroy)]

        for text, command in listOfButtons:
            Button(
                LeftMenu, text=text, command=command,
                image=self.icon_side, compound=LEFT,
                padx=5, anchor="w",
                font=("times new roman", 20, "bold"),
                bg="white", bd=3, cursor="hand2"
                ).pack(side=TOP, fill=X)

        # ----------- content ----------------
        
        '''

        # Text, Background Color, x, y
        listOfLabels = [
            ("Total Employee\n{ 0 }","#33bbf9", 300, 120),
            ("Total Supplier\n{ 0 }","#ff5722", 650, 120),
            ("Total Category\n{ 0 }","#009688", 1000, 120),
            ("Total Product\n{ 0 }","#607d8b", 300, 300),
            ("Total Sales\n{ 0 }","#ffc107", 650, 300)
        ]

        for text, bg_color, x, y in listOfLabels:
            Test = Label(
                self.root, text=text,
                bd=5, relief=RIDGE, bg=bg_color,
                fg="white", font=("goudy old style", 20, "bold")
            )
            Test.place(x=x, y=y, height=150, width=300)
        '''

        self.lbl_employee = Label(
            self.root, text="Total Employee\n{ 0 }",
            bd=5, relief=RIDGE, bg="#33bbf9",
            fg="white", font=("goudy old style", 20, "bold")
        )
        self.lbl_employee.place(x=300, y=120, height=150, width=300)

        self.lbl_supplier = Label(
            self.root, text="Total Supplier\n{ 0 }",
            bd=5, relief=RIDGE, bg="#ff5722",
            fg="white", font=("goudy old style", 20, "bold")
        )
        self.lbl_supplier.place(x=650, y=120, height=150, width=300)

        self.lbl_category = Label(
            self.root, text="Total Category\n{ 0 }",
            bd=5, relief=RIDGE, bg="#009688",
            fg="white", font=("goudy old style", 20, "bold")
        )
        self.lbl_category.place(x=1000, y=120, height=150, width=300)

        self.lbl_product = Label(
            self.root, text="Total Product\n{ 0 }",
            bd=5, relief=RIDGE, bg="#607d8b",
            fg="white", font=("goudy old style", 20, "bold")
        )
        self.lbl_product.place(x=300, y=300, height=150, width=300)

        self.lbl_sales = Label(
            self.root, text="Total Sales\n{ 0 }",
            bd=5, relief=RIDGE, bg="#ffc107",
            fg="white", font=("goudy old style", 20, "bold")
        )
        self.lbl_sales.place(x=650, y=300, height=150, width=300)

        # ------------ footer -----------------
        lbl_footer = Label(
            self.root,
            text="IMS-Inventory Management System",
            font=("times new roman", 12),
            bg="#4d636d", fg="white"
        ).pack(side=BOTTOM, fill=X)

        self.update_content()

    # -------------- functions ----------------
    def login(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = loginClass(self.new_win)

    def employee(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = employeeClass(self.new_win)

    def supplier(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = supplierClass(self.new_win)

    def category(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = categoryClass(self.new_win)

    def product(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = productClass(self.new_win)

    def sales(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = salesClass(self.new_win)

    def update_content(self):
        con = sqlite3.connect(database=os.path.join(BASE_DIR, 'ims.db'))
        cur = con.cursor()

        try:
            cur.execute("select * from product")
            product = cur.fetchall()
            self.lbl_product.config(text=f"Total Product\n[ {len(product)} ]")

            cur.execute("select * from category")
            category = cur.fetchall()
            self.lbl_category.config(text=f"Total Category\n[ {len(category)} ]")

            cur.execute("select * from employee")
            employee = cur.fetchall()
            self.lbl_employee.config(text=f"Total Employee\n[ {len(employee)} ]")

            cur.execute("select * from supplier")
            supplier = cur.fetchall()
            self.lbl_supplier.config(text=f"Total Supplier\n[ {len(supplier)} ]")

            bill = len(os.listdir(BILL_DIR))
            self.lbl_sales.config(text=f"Total Sales\n[ {bill} ]")

            time_ = time.strftime("%I:%M:%S")
            date_ = time.strftime("%d-%m-%Y")
            self.lbl_clock.config(
                text=f"Welcome to Inventory Management System\t\t Date: {date_}\t\t Time: {time_}"
            )

            self.lbl_clock.after(200, self.update_content)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = IMS(root)
    root.mainloop()
