
from tkinter import *  # tkinter is the python tk interface 
from tkinter import ttk  # ttk is the stylish toolkit for tkinter just like CSS for HTML
from PIL import Image, ImageTk  # Pillow library to handle images, ensure Pillow is installed
from student import Student
from train import Train
from face_recognition import Face_Recognition
from tkinter import Toplevel
import os
from attendance import Attendance
from developer import Developer



class Face_Recognition_System:  # declare class name
    def __init__(self, root):  # initialize constructor
        self.root = root
        self.root.geometry("1350x790+0+0")  # define screen size through geometry
        self.root.title("Facial Recognition System")  # define screen title

       # here i put first image of FR on screen
        img=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\FR.jpeg")
        img=img.resize((450, 130), Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lb=Label(self.root, image=self.photoimg)
        f_lb.place(x=0,y=0,width=450,height=130)

        # here i put second image of FR on screen
        img1=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\FR1_main.jpeg")
        img1=img1.resize((450, 130), Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root, image=self.photoimg1)
        f_lbl.place(x=450,y=0,width=450,height=130)

        # here i put third image of Pakistan on screen
        img2=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\FR2_main.jpg")
        img2=img2.resize((450, 130), Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        f_lbl=Label(self.root, image=self.photoimg2)
        f_lbl.place(x=900,y=0,width=450,height=130)

        # here i put overall bg image on screen
        img3=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\background.png")
        img3=img3.resize((1350, 790), Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root, image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1350,height=790)

        #Here title of software print
        title_lbl=Label(bg_img,text="FACIAL RECOGNITION ATTENDANCE SOFTWARE SYSTEM", font=("times new roman",30, "bold"),bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1350, height=45)

        # here i put student button on screen
        img4=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\students_img.jpeg")
        img4=img4.resize((220, 180), Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)
        # i shown std image in the form of button
        b1=Button(bg_img, image=self.photoimg4,command=self.student_details,cursor="hand2")
        b1.place(x=100, y=100, width=220, height=180)
        # std text
        b1_1=Button(bg_img, text="Student Details",command=self.student_details,cursor="hand2",font=("times new roman",15, "bold"),bg="darkblue", fg="white" )
        b1_1.place(x=100, y=260, width=220, height=45)

        # here i put detect face button on screen
        img5=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\face detector.jpeg")
        img5=img5.resize((220, 180), Image.Resampling.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)
        # i shown std face detector in the form of button
        b1=Button(bg_img, image=self.photoimg5, cursor="hand2", command=self.face_data)
        b1.place(x=400, y=100, width=220, height=180)
        # face detector text
        b1_1=Button(bg_img, text="Face Detector",command=self.face_data, cursor="hand2",font=("times new roman",15, "bold"),bg="darkblue", fg="white" )
        b1_1.place(x=400, y=260, width=220, height=45)

        # here i put attendance button on screen
        img6=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\attendance.jpeg")
        img6=img6.resize((220, 180), Image.Resampling.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)
        # i shown attendance image in the form of button
        b1=Button(bg_img, image=self.photoimg6, cursor="hand2",command=self.attend_data)
        b1.place(x=700, y=100, width=220, height=180)
        # std attendance text
        b1_1=Button(bg_img, text="Attendance", cursor="hand2",command=self.attend_data, font=("times new roman",15, "bold"),bg="darkblue", fg="white" )
        b1_1.place(x=700, y=260, width=220, height=45)

        # here i put Help desk button on screen
        img7=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\help_desk.jpeg")
        img7=img7.resize((220, 180), Image.Resampling.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)
        # i shown help desk image in the form of button
        b1=Button(bg_img, image=self.photoimg7, cursor="hand2")
        b1.place(x=1000, y=100, width=220, height=180)
        # help desk text
        b1_1=Button(bg_img, text="Help Desk", cursor="hand2",font=("times new roman",15, "bold"),bg="darkblue", fg="white" )
        b1_1.place(x=1000, y=260, width=220, height=45)

        # here i put Train Data button on screen
        img8=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\train_data.jpeg")
        img8=img8.resize((220, 180), Image.Resampling.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)
        # i shown train data image in the form of button
        b1=Button(bg_img, image=self.photoimg8, cursor="hand2",command=self.train_data)
        b1.place(x=100, y=330, width=220, height=180)
        # Train data text
        b1_1=Button(bg_img, text="Train Data ",command=self.train_data, cursor="hand2",font=("times new roman",15, "bold"),bg="darkblue", fg="white" )
        b1_1.place(x=100, y=480, width=220, height=45)

        # here i put photos Data button on screen
        img9=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\photos.png")
        img9=img9.resize((220, 180), Image.Resampling.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)
        # i shown photos data image in the form of button
        b1=Button(bg_img, image=self.photoimg9, cursor="hand2", command=self.open_img)
        b1.place(x=400, y=330, width=220, height=180)
        # photos data text
        b1_1=Button(bg_img, text="Photos", cursor="hand2",command=self.open_img,font=("times new roman",15, "bold"),bg="darkblue", fg="white" )
        b1_1.place(x=400, y=480, width=220, height=45)

        # here i put Developer button on screen
        img10=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\developer.jpg")
        img10=img10.resize((220, 180), Image.Resampling.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)
        # i shown developer data image in the form of button
        b1=Button(bg_img, image=self.photoimg10, cursor="hand2",command=self.developer_data)
        b1.place(x=700, y=330, width=220, height=180)
        # developer data text
        b1_1=Button(bg_img, text="Developer", cursor="hand2", command=self.developer_data, font=("times new roman",15, "bold"),bg="darkblue", fg="white" )
        b1_1.place(x=700, y=480, width=220, height=45)

        # here i put Exit button on screen
        img11=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\exit.png")
        img11=img11.resize((220, 180), Image.Resampling.LANCZOS)
        self.photoimg11=ImageTk.PhotoImage(img11)
        # i shown exit image in the form of button
        b1=Button(bg_img, image=self.photoimg11, cursor="hand2")
        b1.place(x=1000, y=330, width=220, height=180)
        # exit text
        b1_1=Button(bg_img, text="Exit", cursor="hand2",font=("times new roman",15, "bold"),bg="darkblue", fg="white" )
        b1_1.place(x=1000, y=480, width=220, height=45)

#=========here i make a function that will call in student btn to move for next screen========
    def student_details(self):
    #Creating a new window (Toplevel)
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

#=================here i make a function that will call in photos button to move on photos folder=====
    def open_img(self):
        os.startfile(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\data")  # here i call os using startfile function to access photosfolder

    # this function will call the train class
    def train_data(self):
    #Creating a new window (Toplevel)
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)
    
    # this function will call the face_recognition class
    def face_data(self):
    #Creating a new window (Toplevel)
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    # this function will call the attendance class
    def attend_data(self):
    #Creating a new window (Toplevel)
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    def developer_data(self):
    #Creating a new window (Toplevel)
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)


            

if __name__ == "__main__":
     root = Tk()  # initialize Tkinter window
     obj = Face_Recognition_System(root)  # create an instance of the Face_Recognition_System class
     root.mainloop()  # run the application

    




    








