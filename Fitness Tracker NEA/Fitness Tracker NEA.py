#Main file
import tkinter as tk
import time
import datetime
import sqlite3
import os

from GUI import FitnessApp
from Database import create_database

#Main code space
def main():
    create_database()
    root= tk.Tk()
    app = FitnessApp(root)
    root.mainloop() #Keeps window open until user closes it

if __name__ == "__main__":
    main()
