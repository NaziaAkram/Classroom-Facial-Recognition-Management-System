from tkinter import*
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import numpy as np
import cv2
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime

class Face_Recognition:
    def __init__(self, root):  # initialize constructor
        self.root = root
        self.root.geometry("1350x790+0+0")  # define screen size through geometry
        self.root.title("Facial Recognition System")  # define screen title
         
         #Here title of software 
        title_lbl=Label(self.root,text="FACE RECOGNITION", font=("times new roman",30, "bold"),bg="white", fg="green")
        title_lbl.place(x=0, y=0, width=1350, height=45)

        #put image as left img in screen
        img_left=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\face recognition_left.jpg")
        img_left=img_left.resize((600, 650), Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(self.root, image=self.photoimg_left)
        f_lbl.place(x=0,y=45,width=600,height=650)

        #put image as right img in screen
        img_right=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\facial_recognition_right.jpg")
        img_right=img_right.resize((750, 650), Image.Resampling.LANCZOS)
        self.photoimg_right=ImageTk.PhotoImage(img_right)

        f_lbl=Label(self.root, image=self.photoimg_right)
        f_lbl.place(x=600,y=45,width=750,height=650)

        # Face recognition button
        FR_btn=Button(f_lbl,text="FACE RECOGNITION",command=self.face_recog,width="7", font=("times new roman", 12, "bold"),bg="darkgreen", fg="white")
        FR_btn.place(x=285, y=570, width=170, height=40)
    #===============attendance==================
    def mark_attendance(self,i,r,n,d):
        with open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\nazia.csv","r+",newline="\n") as f:
            myDataList = f.readlines()
            name_list=[]

            for line in myDataList:
                entry = line.strip().split(",")
                name_list.append(entry[0])

            if i not in name_list:
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.write(f"\n{i},{r},{n},{d},{dtString},{d1},preset")


    #==============face recognition=============
    def face_recog(self):
        def draw_boundary(img, classifier,scaleFactor,minNeighbors,color, text,clf):
            gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            features=classifier.detectMultiScale(gray_image,scaleFactor,minNeighbors)
            # coordinate array
            coord=[]
            for (x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id,predict=clf.predict(gray_image[y:y+h, x:x+w])
                confidence=int(100*(1-predict/300))
                print("Confidence",confidence)
                print("Id",id)
                try:
                # here i create database connection
                  conn=mysql.connector.connect(host="localhost",username="root", password="root", database="facial_recognition")
                  my_cursor=conn.cursor()

                # here i fetch Name from database
                  my_cursor.execute("SELECT Name FROM student WHERE Student_id=%s", (str(id),))
                  n = my_cursor.fetchone()
                  n = "+".join(n) if n else "Unknown"  # Ensure `n` is not None
                  

                  # here i fetch Roll number from db
                  # Fetch Roll number from db
                  my_cursor.execute("SELECT Roll FROM student WHERE Student_id=%s", (str(id),))
                  r = my_cursor.fetchone()
                  r = "+".join(r) if r else "Unknown"  # Ensure `r` is not None

                  # here i fetch Department from db
                  my_cursor.execute("SELECT Dept FROM student WHERE Student_id=%s", (str(id),))
                  d = my_cursor.fetchone()
                  d = "+".join(d) if d else "Unknown"  # Ensure `d` is not None

                  # here i fetch student_id from db
                  my_cursor.execute("SELECT Student_id FROM student WHERE Student_id=%s", (str(id),))
                  i = my_cursor.fetchone()
                  i = "+".join(i) if i else "Unknown"  # Ensure `i` is not None



                except mysql.connector.Error as err:
                    print(f"Error: {err}")
                    n, r, d = "Unknown", "Unknown", "Unknown"

                finally:
                # Ensure that the database connection is closed
                    if conn.is_connected():
                        my_cursor.close()
                        conn.close()

                # it will define how percentage model match with input data/img
                if confidence>77:
                    cv2.putText(img, f"ID:{i}", (x, y-75),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img, f"Roll:{r}", (x, y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img, f"Name:{n}", (x, y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img, f"Dept:{d}", (x, y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    self.mark_attendance(i,r,n,d)
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img, "Unknown Face", (x, y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)

                coord=[x,y,w,h]
            return coord
        def recognize(img, clf,faceCascade):
            coord=draw_boundary(img,faceCascade,1.1,10,(255,25,255),"Face",clf)
            return img
        faceCascade=cv2.CascadeClassifier(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\haarcascade_frontalface_default.xml") 
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\classifier.xml")

        video_cap=cv2.VideoCapture(0)
        while True:
            ret,img=video_cap.read()
            img=recognize(img,clf,faceCascade)
            cv2.imshow("Welcome to Face Recognition", img)

            if cv2.waitKey(1)==13:
                break
        video_cap.release()
        cv2.destroyAllWindows()



if __name__ == "__main__":
     root = Tk()  # initialize Tkinter window
     obj = Face_Recognition(root)  # create an instance of the Face_Recognition_System class
     root.mainloop()  # run the application