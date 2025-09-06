from tkinter import*
from tkinter import messagebox
from PIL import Image, ImageTk # pillow library to handle the images,like resize, crop etc
import os # we used it becz we want to access images in directory
import numpy as np # this library is used to convert image into array
import cv2 # this library is used to train the images and recognize faces
from tkinter import messagebox

class Train:
    def __init__(self, root):  # initialize constructor
        self.root = root
        self.root.geometry("1350x790+0+0")  # define screen size through geometry
        self.root.title("Facial Recognition System")  # define screen title

        #Here title of software 
        title_lbl=Label(self.root,text="TRAIN DATA SET", font=("times new roman",30, "bold"),bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1350, height=45)

        #put image as heading/top
        img_top=Image.open(r"E:\Python Project\Classroom Facial Recognition system\FR_images\train_img_top.jpg")
        img_top=img_top.resize((1350, 300), Image.Resampling.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0,y=45,width=1350,height=300)

        # train data button
        traindata_btn=Button(self.root,text="TRAIN DATA",command=self.train_classifier,width="7", font=("times new roman", 20, "bold"),bg="red", fg="white")
        traindata_btn.place(x=0, y=330, width=1350, height=60)

        #put image as bottom
        img_bottom=Image.open(r"E:\Python Project\Classroom Facial Recognition system\FR_images\train_img_bottom.jpg")
        img_bottom=img_bottom.resize((1350, 300), Image.Resampling.LANCZOS)
        self.photoimg_bottom=ImageTk.PhotoImage(img_bottom)

        f_lbl=Label(self.root, image=self.photoimg_bottom)
        f_lbl.place(x=0,y=380,width=1350,height=300)

        
    def train_classifier(self):
        # here i acces dir/folder of images that will be trained
        data_dir=r"E:\Python Project\Classroom Facial Recognition system\data"
        #here i use list comprehension
        path=[os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        faces=[]
        ids=[]

        for image in path:
            img=Image.open(image).convert('L')  # this line of code convert the img in grayscale
            imageNp=np.array(img,'uint8')
            id=int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training", imageNp)
            cv2.waitKey(1)==13
        ids=np.array(ids)
        #===========Train the LBPH(Local Binary Pattern Histogram) classifier and save======
        #here i installed opencv-contrib-python library
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces,ids)
        clf.write(r"E:\Python Project\Classroom Facial Recognition system\classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result","Training dataset completed")

    

if __name__ == "__main__":
     root = Tk()  # initialize Tkinter window
     obj = Train(root)  # create an instance of the Face_Recognition_System class
     root.mainloop()  # run the application
