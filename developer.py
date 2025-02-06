from tkinter import *  # tkinter is the python tk interface 
from tkinter import ttk  # ttk is the stylish toolkit for tkinter just like CSS for HTML
from PIL import Image, ImageTk  # Pillow library to handle images, ensure Pillow is installed
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog

class Developer:
    def __init__(self, root):  # initialize constructor
        self.root = root
        self.root.geometry("1375x790+0+0")  # define screen size through geometry
        self.root.title("Facial Recognition System")  # define screen title

    
        #Here title of software 
        title_lbl=Label(self.root,text="DEVELOPER", font=("times new roman",30, "bold"),bg="white", fg="blue")
        title_lbl.place(x=0, y=0, width=1350, height=45)

        #put image as heading/top
        img_top=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\developer.jpg")
        img_top=img_top.resize((1350, 700), Image.Resampling.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0,y=40,width=1350,height=700)

        main_frame=Frame(f_lbl,bd=2,relief=RIDGE,bg="white")
        main_frame.place(x=80,y=90,width=610,height=450)




if __name__ == "__main__":
     root = Tk()  # initialize Tkinter window
     obj = Developer(root)  # create an instance of the Developer class
     root.mainloop()  # run the application