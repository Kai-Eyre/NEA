
# GUI
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from Accounts import create_user, login_user 


class FitnessApp:
    def __init__(self, root):
        self.root = root
        self.current_user_id = None # Initialize current_user_id to None

        # Application settings
        self.root.title("Fitness Tracker")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)

        # App background colour
        self.root.configure(bg="#636363")

        # Main interface
        self.create_widgets()

    def create_widgets(self):

        # Interface heading
        self.heading = tk.Label(
            self.root,
            text="Fitness Tracker",
            font=("Arial", 28, "bold"),
            bg="#636363",
            fg="white"
        )

        self.heading.pack(pady=30)

        # Opening page
        self.opening_page = tk.Label(
            self.root,
            text="Welcome to Fitness Tracker!",
            font=("Arial", 14),
            bg="#636363",
            fg="white"
        )

        self.opening_page.pack(pady=(50,20))


        #usename
        tk.Label(root, text="Username").pack()
        self.username_entry = tk.Entry(root)
        self.username_entry.pack()

        #password
        tk.Label(root, text="Password").pack()
        self.password_entry = tk.Entry(root, show="*")
        self.password_entry.pack()



        # Create account button
        self.create_acc = tk.Button(
            self.root,
            text="Create Account",
            font=("Arial", 14),
            width=20,
            height=2,
            bg="purple",
            fg="white"
        )

        self.create_acc.pack(pady=10)

        # Login button
        self.login = tk.Button(
            self.root,
            text="Login",
            font=("Arial", 14),
            width=20,
            height=2,
            bg="white",
            fg="black"
        )

        self.login.pack(pady=10)

        def login_button(self):
            username=self.username_entry.get()
            password=self.password_entry.get()

            user_id = login_user(username, password)

            if user_id is not None:
                messagebox.showinfo("Login Successful", "Welcome, {}!".format(username))
                self.current_user_id = user_id  # Store the logged-in user's ID
            else:
                messagebox.showerror("Login Failed", "Invalid username or password.")

        def create_acc_button(self):
            username = self.username_entry.get()
            password = self.password_entry.get()

            if not username or not password:
                messagebox.showerror("Error", "Please enter both username and password.")
                return

            success = create_user(username, password)
            if success:
                messagebox.showinfo("Account Created", "Account created successfully! You can now log in.")
            else:
                messagebox.showerror("Error", "Username already exists. Please choose a different username.")


    #def show_dashboard(self):







# Run application
root = tk.Tk()
app = FitnessApp(root)
root.mainloop()



        