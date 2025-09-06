from tkinter import *  # tkinter is the python tk interface 
from tkinter import ttk  # ttk is the stylish toolkit for tkinter just like CSS for HTML
from PIL import Image, ImageTk  # Pillow library to handle images, ensure Pillow is installed
from tkinter import messagebox
import mysql.connector
import cv2




class Student:  # declare class name
    def __init__(self, root):  # initialize constructor
        self.root = root
        self.root.geometry("1350x790+0+0")  # define screen size through geometry
        self.root.title("Facial Recognition System")  # define screen title

        #===========variables============
        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_semester=StringVar()
        self.var_std_id=StringVar()
        self.var_std_name=StringVar()
        self.var_div=StringVar()
        self.var_rollno=StringVar()
        self.var_gender=StringVar()
        self.var_dob=StringVar()
        self.var_email=StringVar()
        self.var_phone=StringVar()
        self.var_address=StringVar()
        self.var_teacher=StringVar()
        # declare search entry value
        self.var_search_value=StringVar()
        self.var_search_combo_value=StringVar()

        # here i put first left image of dalian on screen
        img=Image.open(r"E:\Python Project\Classroom Facial Recognition system\FR_images\student_left_img.png")
        img=img.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root, image=self.photoimg)
        f_lbl.place(x=0,y=0,width=500,height=130)

        # here i put middle image of FR on screen
        img1=Image.open(r"E:\Python Project\Classroom Facial Recognition system\FR_images\student_middle_img.jpeg")
        img1=img1.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root, image=self.photoimg1)
        f_lbl.place(x=500,y=0,width=500,height=130)

        # here i put Third image of Pakistan on screen
        img2=Image.open(r"E:\Python Project\Classroom Facial Recognition system\FR_images\student_right_img.jpeg")
        img2=img2.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        f_lbl=Label(self.root, image=self.photoimg2)
        f_lbl.place(x=1000,y=0,width=500,height=130)

        # here i put overall bg image on screen
        img3=Image.open(r"E:\Python Project\Classroom Facial Recognition system\FR_images\background.png")
        img3=img3.resize((1350, 790), Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root, image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1350,height=790)

        #Here title of software 
        title_lbl=Label(bg_img,text="STUDENT MANAGMENT SYSTEM", font=("times new roman",30, "bold"),bg="white", fg="darkgreen")
        title_lbl.place(x=0, y=0, width=1350, height=45)

        #Now here i create main frame in which i show student details
        main_frame=Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=5, y=50, width=1338, height=500)

        #Here create left frame
        Left_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE,text="Student Details", font=("times new roman", 12, "bold"))
        Left_frame.place(x=20, y=1, width="630", height="490")

        #put image as heading inside left frame
        img_left=Image.open(r"E:\Python Project\Classroom Facial Recognition system\FR_images\student_left_frame_img.jpg")
        img_left=img_left.resize((630, 130), Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=0,y=0,width=630,height=80)

        #current course details
        current_course_frame=LabelFrame(Left_frame, bd=2, bg="white", relief=RIDGE,text="Current Course Information", font=("times new roman", 12, "bold"))
        current_course_frame.place(x=5, y=80, width="615", height="120")

        #here i show department label
        dep_label=Label(current_course_frame,text="Department", font=("times new roman", 12, "bold"), bg="white")
        dep_label.grid(row=0, column=0, padx=10)

        #here i show combobox of that department label
        dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman", 12, "bold"),width="17", state="readonly")
        #added department values
        dep_combo["values"]=("Select Department", "Computer", "IT", "Civil", "Electrical")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=2, pady=10)

        #here i show course label
        course_label=Label(current_course_frame,text="Course", font=("times new roman", 12, "bold"), bg="white")
        course_label.grid(row=0, column=2, padx=10)

        #here i show combobox of that course label
        course_combo=ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman", 12, "bold"),width="17", state="readonly")
        #added course values
        course_combo["values"]=("Select Course", "C++", "QA", "Math", "SE")
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=2, pady=10)

        #here i show Year label
        year_label=Label(current_course_frame,text="Year", font=("times new roman", 12, "bold"), bg="white")
        year_label.grid(row=1, column=0, padx=10)

        #here i show combobox of that year label
        year_combo=ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman", 12, "bold"),width="17", state="readonly")
        #added year values
        year_combo["values"]=("Select Year", "2020-21", "2021-22", "2022-23", "2023-24")
        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=2, pady=10)

        #here i show Semester label
        semester_label=Label(current_course_frame,text="Semester", font=("times new roman", 12, "bold"), bg="white")
        semester_label.grid(row=1, column=2, padx=10)

        #here i show combobox of that semester label
        semester_combo=ttk.Combobox(current_course_frame,textvariable=self.var_semester,font=("times new roman", 12, "bold"),width="17", state="readonly")
        #added Semester values
        semester_combo["values"]=("Select Semester", "First Semester", "Second Semester")
        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=2, pady=10)

        #Class student information
        class_student_frame=LabelFrame(Left_frame, bd=2, bg="white", relief=RIDGE,text="Class Student Information", font=("times new roman", 12, "bold"))
        class_student_frame.place(x=5, y=200, width="615", height="265")

        #here i show Student id label
        student_id_label=Label(class_student_frame,text="StudentID:", font=("times new roman", 12, "bold"), bg="white")
        student_id_label.grid(row=0, column=0, padx=10, sticky=W)

        #show student id entry
        studentID_entry=ttk.Entry(class_student_frame,textvariable=self.var_std_id, width="20", font=("times new roman", 12, "bold"))
        studentID_entry.grid(row=0, column=1, padx=0, pady=5,sticky=W)

        #here i show Student name label
        student_name_label=Label(class_student_frame,text="Name:", font=("times new roman", 12, "bold"), bg="white")
        student_name_label.grid(row=0, column=2, padx=15,pady=5, sticky=W)

        #show student name entry
        studentName_entry=ttk.Entry(class_student_frame, textvariable=self.var_std_name,width="20", font=("times new roman", 12, "bold"))
        studentName_entry.grid(row=0, column=3, padx=0, pady=5,sticky=W)

        #here i show Student division label
        student_div_label=Label(class_student_frame,text="Division:", font=("times new roman", 12, "bold"), bg="white")
        student_div_label.grid(row=1, column=0, padx=15, pady=5,sticky=W)
        #here i show combobox of that div label
        div_combo=ttk.Combobox(class_student_frame,textvariable=self.var_div,font=("times new roman", 12, "bold"),width="17", state="readonly")
        #added year values
        div_combo["values"]=("A", "B", "C")
        div_combo.grid(row=1, column=1, padx=5, pady=5)


        #here i show Student Roll no label
        student_rollnum_label=Label(class_student_frame,text="RollNo:", font=("times new roman", 12, "bold"), bg="white")
        student_rollnum_label.grid(row=1, column=2, padx=10, pady=5,sticky=W)

        #show student roll no entry
        studentrollno_entry=ttk.Entry(class_student_frame,textvariable=self.var_rollno, width="20", font=("times new roman", 12, "bold"))
        studentrollno_entry.grid(row=1, column=3, padx=0, pady=5,sticky=W)

        #here i show Student Gender label
        student_gender_label=Label(class_student_frame,text="Gender:", font=("times new roman", 12, "bold"), bg="white")
        student_gender_label.grid(row=2, column=0, padx=15, pady=5,sticky=W)
        
        #here i show combobox of that gender label
        gender_combo=ttk.Combobox(class_student_frame,textvariable=self.var_gender,font=("times new roman", 12, "bold"),width="17", state="readonly")
        #added year values
        gender_combo["values"]=("Male", "Female", "Other")
        gender_combo.grid(row=2, column=1, padx=0, pady=5)

        #here i show Student DOB label
        student_dob_label=Label(class_student_frame,text="Date of Birth:", font=("times new roman", 12, "bold"), bg="white")
        student_dob_label.grid(row=2, column=2, padx=10, pady=5,sticky=W)

        #show student dob entry
        studentgender_entry=ttk.Entry(class_student_frame,textvariable=self.var_dob, width="20", font=("times new roman", 12, "bold"))
        studentgender_entry.grid(row=2, column=3, padx=0, pady=5,sticky=W)

        #here i show Student Email label
        student_email_label=Label(class_student_frame,text="Email:", font=("times new roman", 12, "bold"), bg="white")
        student_email_label.grid(row=3, column=0, padx=15, pady=5,sticky=W)

        #show student email entry
        studentemail_entry=ttk.Entry(class_student_frame,textvariable=self.var_email, width="20", font=("times new roman", 12, "bold"))
        studentemail_entry.grid(row=3, column=1, padx=0, pady=5,sticky=W)

        #here i show Student phone number label
        student_phonenum_label=Label(class_student_frame,text="Phone Number:", font=("times new roman", 12, "bold"), bg="white")
        student_phonenum_label.grid(row=3, column=2, padx=10, pady=5,sticky=W)

        #show student phone number entry
        student_phonenum_entry=ttk.Entry(class_student_frame,textvariable=self.var_phone, width="20", font=("times new roman", 12, "bold"))
        student_phonenum_entry.grid(row=3, column=3, padx=0, pady=5,sticky=W)

        #here i show Student address label
        student_address_label=Label(class_student_frame,text="Address:", font=("times new roman", 12, "bold"), bg="white")
        student_address_label.grid(row=4, column=0, padx=15, pady=5,sticky=W)

        #show student address entry
        student_address_entry=ttk.Entry(class_student_frame,textvariable=self.var_address, width="20", font=("times new roman", 12, "bold"))
        student_address_entry.grid(row=4, column=1, padx=0, pady=5,sticky=W)

        #here i show Student TeacherName label
        teacher_label=Label(class_student_frame,text="Teacher Name:", font=("times new roman", 12, "bold"), bg="white")
        teacher_label.grid(row=4, column=2, padx=10, pady=5,sticky=W)

        #show teacher entry
        teacher_entry=ttk.Entry(class_student_frame,textvariable=self.var_teacher, width="20", font=("times new roman", 12, "bold"))
        teacher_entry.grid(row=4, column=3, padx=0, pady=5,sticky=W)

        #radio buttons
        self.var_radio1=StringVar()
        radiobutton1=ttk.Radiobutton(class_student_frame,variable=self.var_radio1, text="Take Photo Sample", value="Yes")
        radiobutton1.grid(row=5, column=0, padx=10, pady=5)
        radiobutton2=ttk.Radiobutton(class_student_frame,variable=self.var_radio1, text="No Photo Sample", value="No")
        radiobutton2.grid(row=5, column=1, padx=10, pady=5)

        #buttons frame
        btn_frame=Frame(class_student_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=0, y=200, width=610, height=40)
        #save button
        save_btn=Button(btn_frame,text="Save",command=self.add_data, width="7", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        save_btn.grid(row=0, column=0)
        #udate button
        update_btn=Button(btn_frame,text="Update",command=self.update_data, width="7", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        update_btn.grid(row=0, column=1)
        #delete button
        delete_btn=Button(btn_frame,text="Delete",command=self.delete_data, width="7", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        delete_btn.grid(row=0, column=2)
        #Reset button
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data, width="7", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        reset_btn.grid(row=0, column=3)
        #Take a photo sample button
        Take_photo_btn=Button(btn_frame,command=self.generate_dataset, text="Take Photo Sample ", width="16", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        Take_photo_btn.grid(row=0, column=4)
        #Update a photo sample button
        Update_photo_btn=Button(btn_frame,text="Update Photo Sample ", width="17", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        Update_photo_btn.grid(row=0, column=5)

         #Here create right frame
        Right_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE,text="Student Details", font=("times new roman", 12, "bold"))
        Right_frame.place(x=660, y=1, width="650", height="490")

        #put image as heading inside right frame
        img_right=Image.open(r"E:\Python Project\Classroom Facial Recognition system\FR_images\student.jpeg")
        img_right=img_right.resize((650, 130), Image.Resampling.LANCZOS)
        self.photoimg_right=ImageTk.PhotoImage(img_right)

        f_lbl=Label(Right_frame, image=self.photoimg_right)
        f_lbl.place(x=0,y=0,width=650,height=80)
        #==========Search System==========

        Search_frame=LabelFrame(Right_frame, bd=2, bg="white", relief=RIDGE,text="Search System", font=("times new roman", 12, "bold"))
        Search_frame.place(x=5, y=80, width="635", height="80")

        Search_label=Label(Search_frame,text="Search By:", font=("times new roman", 12, "bold"), bg="red", fg="white")
        Search_label.grid(row=0, column=0, padx=10)

        #here i show combobox of that search label
        search_combo=ttk.Combobox(Search_frame,textvariable=self.var_search_combo_value,font=("times new roman", 12, "bold"),width="17", state="readonly")
        #added search values
        search_combo["values"]=("Select", "Roll_No", "Phone_No")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=5, pady=10)
        #search entry 
        search_entry=ttk.Entry(Search_frame, width="15", textvariable=self.var_search_value, font=("times new roman", 12, "bold"))
        search_entry.grid(row=0, column=2, padx=5, pady=5,sticky=W)
        #Search button
        search_btn=Button(Search_frame,text="Search",command=self.search_btn,width="10", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        search_btn.grid(row=0, column=3,padx=5)
        #Show all button
        showall_btn=Button(Search_frame,text="Show All",command=self.fetch_data, width="10", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        showall_btn.grid(row=0, column=4)
        # table frame
        Table_frame=Frame(Right_frame, bd=2, bg="white", relief=RIDGE)
        Table_frame.place(x=5, y=170, width="650", height="280")

        scroll_x=ttk.Scrollbar(Table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(Table_frame, orient=VERTICAL)
        self.student_table =ttk.Treeview(Table_frame,columns=("dep","course","year","semester","stdId","name", "div","rollno","gender","date of birth","email","phonenum", "address","Teachername","photo"))
        #pack the x and y data
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)


        self.student_table.heading("dep", text="Department")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("semester", text="Semester")
        self.student_table.heading("stdId", text="StudentID")
        self.student_table.heading("name",text="Name")
        self.student_table.heading("div", text="Division")
        self.student_table.heading("rollno", text="Roll no")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("date of birth", text="Date of Birth")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("phonenum", text="Phone No")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("Teachername", text="Teacher Name")
        self.student_table.heading("photo", text="PhotoSampleStatus")
        #show heading data in studnet table
        self.student_table["show"]="headings"
        #now pack the student table 
        self.student_table.pack(fill=BOTH,expand=1)
        #it will show data again fields
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        #function calling
        self.fetch_data()
      


    #to save data in db I create save function
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
            try:
                 conn=mysql.connector.connect(host="localhost",username="root", password="root", database="face_recognizer")
                 my_cursor=conn.cursor()
                 my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (
                                                                                                            self.var_dep.get(),
                                                                                                            self.var_course.get(),
                                                                                                            self.var_year.get(),
                                                                                                            self.var_semester.get(),
                                                                                                            self.var_std_id.get(),
                                                                                                            self.var_std_name.get(),
                                                                                                            self.var_div.get(),
                                                                                                            self.var_rollno.get(),
                                                                                                            self.var_gender.get(),
                                                                                                            self.var_dob.get(),
                                                                                                            self.var_email.get(),
                                                                                                            self.var_phone.get(),
                                                                                                            self.var_address.get(),
                                                                                                            self.var_teacher.get(),
                                                                                                            self.var_radio1.get()

                                                                                                          ))
            
                 conn.commit()
                 self.fetch_data()
                 conn.close()
                 messagebox.showinfo("Success", "Student data has been added", parent=self.root)
            except Exception as es:
                 messagebox.showerror("Error", f"Due to:{str(es)}", parent=self.root)

#===========fetch data============
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost", username="root", password="root",database="face_recognizer")
        my_cursor=conn.cursor()
        my_cursor.execute("Select * from student")
        data=my_cursor.fetchall()
        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("", END, values=i)
            
        conn.close()

#===============cursor data==========
    def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus()
        if cursor_focus == "":
           print("No row selected.")
           return  # Exit the function if no row is selected.
    
        content = self.student_table.item(cursor_focus)
        data = content["values"]
    
        if not data:
           print("No data in selected row.")
           return  # Exit if the selected row doesn't contain any data.
    
        print(f"Data: {data}")  # Debug print to check the data

        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_semester.set(data[3])
        self.var_std_id.set(data[4])
        self.var_std_name.set(data[5])
        self.var_div.set(data[6])
        self.var_rollno.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_address.set(data[12])
        self.var_teacher.set(data[13])
        self.var_radio1.set(data[14])
        
    #==========update data function======
    def update_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error", "All fields are required", parent=self.root)

        else:
            try:
                Update=messagebox.askyesno("Update", "Do you want to update this student details", parent=self.root)
                if Update>0:
                    conn=mysql.connector.connect(host="localhost", username="root", password="root",database="face_recognizer")
                    my_cursor=conn.cursor()
                    my_cursor.execute("update student set Dep=%s,course=%s,Year=%s,Semester=%s,Name=%s,Division=%s,Roll=%s,Gender=%s,Dob=%s,Email=%s, Phone=%s,Address=%s, Teacher=%s, photosample=%s where Student_id=%s",(
                                                                                                                                                                                                        
                                                                                                                                                                                    self.var_dep.get(),
                                                                                                                                                                                    self.var_course.get(),
                                                                                                                                                                                    self.var_year.get(),
                                                                                                                                                                                    self.var_semester.get(),
                                                                                                                                                                                    self.var_std_name.get(),
                                                                                                                                                                                    self.var_div.get(),
                                                                                                                                                                                    self.var_rollno.get(),
                                                                                                                                                                                    self.var_gender.get(),
                                                                                                                                                                                    self.var_dob.get(),
                                                                                                                                                                                    self.var_email.get(),
                                                                                                                                                                                    self.var_phone.get(),
                                                                                                                                                                                    self.var_address.get(),
                                                                                                                                                                                    self.var_teacher.get(),
                                                                                                                                                                                    self.var_radio1.get(),
                                                                                                                                                                                    self.var_std_id.get()
                                                                                                                                                                                ))
                else:
                    if not Update:
                        return
                messagebox.showinfo("Update", "Student details sucessfully updated", parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
    
    #=============delete data============
    
    def delete_data(self):
        if self.var_std_id.get() == "":
           messagebox.showerror("Error", "Student ID must be required", parent=self.root)
        else:
            try:
               delete = messagebox.askyesno("Student Delete Page", "Do you want to delete this student?", parent=self.root)
               if delete:  # True means Yes, so proceed with deletion
                conn = mysql.connector.connect(host="localhost", username="root", password="root", database="face_recognizer")
                my_cursor = conn.cursor()
                
                # Query to delete the student from the database
                sql = "DELETE FROM student WHERE Student_id=%s"
                val = (self.var_std_id.get(),)
                my_cursor.execute(sql, val)
                conn.commit()  # Commit changes to the database
                
                # Show success message
                messagebox.showinfo("Deleted", "Successfully deleted student details", parent=self.root)
                # Call fetch_data() method to update the table after deletion
                print(self.fetch_data()) # Ensure this method reloads data from the database
                conn.close()
               else:
                    return  # Do nothing if the user clicked "No"
        
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
    
    #============reset data==============
    def reset_data(self):

        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_div.set("Select Devision")
        self.var_rollno.set("")
        self.var_gender.set("Male")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")

    #============Generate data set or Take Photo sample===============
    def generate_dataset(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error", "All fields are required", parent=self.root)

        else:
            try:
                conn=mysql.connector.connect(host="localhost", username="root", password="root",database="face_recognizer")
                my_cursor=conn.cursor()
                my_cursor.execute("select * from student")
                myresult=my_cursor.fetchall()
                id=0
                for x in myresult:
                    id+=1
                my_cursor.execute("update student set Dep=%s,course=%s,Year=%s,Semester=%s,Name=%s,Division=%s,Roll=%s,Gender=%s,Dob=%s,Email=%s, Phone=%s,Address=%s, Teacher=%s, photosample=%s where student_id=%s",(
                                                                                                                                                                                                        
                                                                                                                                                                                    self.var_dep.get(),
                                                                                                                                                                                    self.var_course.get(),
                                                                                                                                                                                    self.var_year.get(),
                                                                                                                                                                                    self.var_semester.get(),
                                                                                                                                                                                    self.var_std_name.get(),
                                                                                                                                                                                    self.var_div.get(),
                                                                                                                                                                                    self.var_rollno.get(),
                                                                                                                                                                                    self.var_gender.get(),
                                                                                                                                                                                    self.var_dob.get(),
                                                                                                                                                                                    self.var_email.get(),
                                                                                                                                                                                    self.var_phone.get(),
                                                                                                                                                                                    self.var_address.get(),
                                                                                                                                                                                    self.var_teacher.get(),
                                                                                                                                                                                    self.var_radio1.get(),
                                                                                                                                                                                    self.var_std_id.get()==id+1
                                                                                                                                                                                ))
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()

                # Load the face frontal data using OpenCV
                face_classifier = cv2.CascadeClassifier(r"E:\Python Project\Classroom Facial Recognition system\haarcascade_frontalface_default.xml")

            # Define face cropping function
                def face_cropped(img):
                    if img is None:
                       print("Failed to capture image")
                       return None
                
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    for (x, y, w, h) in faces:
                        return img[y:y+h, x:x+w]  # Crop the face
                    return None

                cap = cv2.VideoCapture(0)  # Start the video capture
                img_id = 0

            # Capture video frames and process them
                while True:
                  ret, my_frame = cap.read()
                  if not ret:
                    print("Failed to capture video frame")
                    break

                  face = face_cropped(my_frame)  # Call the face_cropped function
                  if face is not None:
                    img_id += 1
                    face = cv2.resize(face, (450, 450))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                    file_name_path = r"E:\Python Project\Classroom Facial Recognition system\data\user."+str(id)+"."+str(img_id)+".jpg"
                    cv2.imwrite(file_name_path, face)
                    cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                    cv2.imshow("Cropped face", face)

                # Break the loop if 100 images are captured or Enter key is pressed
                  if cv2.waitKey(1) == 13 or img_id == 100:
                    break

                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result", "Generating data set completed", parent=self.root)

            except Exception as es:
              messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
    
    
    # here i am working on search button
    def search_btn(self):
        search_by=self.var_search_combo_value.get()
        search_value=self.var_search_value.get()
        conn=mysql.connector.connect(host="localhost", username="root", password="root",database="face_recognizer")
        my_cursor=conn.cursor()

        if search_by == "Roll_No" and search_value != "":
             my_cursor.execute("Select * from student where Roll=%s",(
                                           self.var_search_value.get(),    
                                    ))
             messagebox.showinfo("Result","Data found against Roll no")
        
        elif search_by=="" or search_value=="":
             messagebox.showerror("Error", "Student data must be entered")

        elif search_by=="Phone_No" and search_value !="":
             
             my_cursor.execute("Select * from student where Phone=%s",(
                                    self.var_search_value.get(),    
                                    ))

        data=my_cursor.fetchall()
        print(data)
        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("", END, values=i)
            conn.commit()
            messagebox.showinfo("Result","data updated")
        else:
            messagebox.showinfo("Data not found","No record found in database against" + search_by+ "value")

        conn.close()

        
if __name__ == "__main__":
     root = Tk()  # initialize Tkinter window
     obj = Student(root)  # create an instance of the Face_Recognition_System class
     root.mainloop()  # run the application





