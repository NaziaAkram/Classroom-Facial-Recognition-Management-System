from tkinter import *  # tkinter is the python tk interface 
from tkinter import ttk  # ttk is the stylish toolkit for tkinter just like CSS for HTML
from PIL import Image, ImageTk  # Pillow library to handle images, ensure Pillow is installed
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog

mydata=[]   # globally declare array list to access data
class Attendance:
    def __init__(self, root):  # initialize constructor
        self.root = root
        self.root.geometry("1375x790+0+0")  # define screen size through geometry
        self.root.title("Facial Recognition System")  # define screen title
        
        #================= variables that will be used in update entries===
        self.var_atten_id=StringVar()
        self.var_atten_roll=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_dept=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()

        # here i put first image 
        img=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\first_top_attendance_img.jpeg")
        img=img.resize((687, 200), Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root, image=self.photoimg)
        f_lbl.place(x=0,y=0,width=687,height=200)

        # here i put second image
        img1=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\second_top_attendance_img.jpeg")
        img1=img1.resize((687, 200), Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root, image=self.photoimg1)
        f_lbl.place(x=687,y=0,width=687,height=200)

        # here i put overall bg image on screen
        img3=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\background.png")
        img3=img3.resize((1375, 790), Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root, image=self.photoimg3)
        bg_img.place(x=0,y=200,width=1375,height=790)

        #Here title of software 
        title_lbl=Label(bg_img,text="ATTENDANCE MANAGMENT SYSTEM", font=("times new roman",30, "bold"),bg="white", fg="darkgreen")
        title_lbl.place(x=0, y=0, width=1375, height=45)

        #Now here i create main frame in which i show student attendance details
        main_frame=Frame(bg_img, bd=3, bg="white")
        main_frame.place(x=10, y=50, width=1345, height=450)

        #Here create left frame
        Left_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE,text="Student Attendance Details", font=("times new roman", 12, "bold"))
        Left_frame.place(x=30, y=1, width="630", height="440")

        #put image as heading inside left frame
        img_left=Image.open(r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\FR_images\student_left_frame_img.jpg")
        img_left=img_left.resize((630, 130), Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=0,y=0,width=630,height=80)
        
        # inside the left frame another frame
        left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=5,y=90,width=610,height=320)

        # Labels and entries
        #here i show attendance id label
        attendance_id_label=Label(left_inside_frame,text="AttendanceID:",  font=("times new roman", 12, "bold"), bg="white")
        attendance_id_label.grid(row=0, column=0, padx=10, sticky=W)
        #show attendance id entry
        attendanceID_entry=ttk.Entry(left_inside_frame, width="20",textvariable=self.var_atten_id, font=("times new roman", 12, "bold"))
        attendanceID_entry.grid(row=0, column=1, padx=0, pady=15,sticky=W)

        #here i show Roll no label
        rollno_id_label=Label(left_inside_frame,text="Roll no:", font=("times new roman", 12, "bold"), bg="white")
        rollno_id_label.grid(row=0, column=2, padx=10, sticky=W)
        #show roll no entry
        rollno_entry=ttk.Entry(left_inside_frame,textvariable=self.var_atten_roll, width="20", font=("times new roman", 12, "bold"))
        rollno_entry.grid(row=0, column=3, padx=0, pady=15,sticky=W)

        #here i show name label
        name_label=Label(left_inside_frame,text="Name:", font=("times new roman", 12, "bold"), bg="white")
        name_label.grid(row=1, column=0, padx=10, sticky=W)
        #show name entry
        name_entry=ttk.Entry(left_inside_frame,textvariable=self.var_atten_name, width="20", font=("times new roman", 12, "bold"))
        name_entry.grid(row=1, column=1, padx=0, pady=15,sticky=W)

        #here i show Department label
        department_label=Label(left_inside_frame,text="Department:", font=("times new roman", 12, "bold"), bg="white")
        department_label.grid(row=1, column=2, padx=10, sticky=W)
        #show department entry
        department_entry=ttk.Entry(left_inside_frame, textvariable=self.var_atten_dept, width="20", font=("times new roman", 12, "bold"))
        department_entry.grid(row=1, column=3, padx=0, pady=15,sticky=W)

        #here i show time label
        time_label=Label(left_inside_frame,text="Time:", font=("times new roman", 12, "bold"), bg="white")
        time_label.grid(row=2, column=0, padx=10, sticky=W)
        #show time entry
        time_entry=ttk.Entry(left_inside_frame, width="20",textvariable=self.var_atten_time, font=("times new roman", 12, "bold"))
        time_entry.grid(row=2, column=1, padx=0, pady=15,sticky=W)

        #here i show Date label
        date_label=Label(left_inside_frame,text="Date:", font=("times new roman", 12, "bold"), bg="white")
        date_label.grid(row=2, column=2, padx=10, sticky=W)
        #show department entry
        department_entry=ttk.Entry(left_inside_frame, textvariable=self.var_atten_date, width="20", font=("times new roman", 12, "bold"))
        department_entry.grid(row=2, column=3, padx=0, pady=15,sticky=W)

        #here i show attendance label
        attendance_status_label=Label(left_inside_frame,text="Attendance Status:", font=("times new roman", 12, "bold"), bg="white")
        attendance_status_label.grid(row=3, column=0, padx=10, sticky=W)
        #here i show combobox of attendance status label
        atten_status_combo=ttk.Combobox(left_inside_frame,textvariable=self.var_atten_attendance,font=("times new roman", 12, "bold"),width="17", state="readonly")
        #added year values
        atten_status_combo["values"]=("Present", "Absent")
        atten_status_combo.grid(row=3, column=1, padx=0, pady=15)
        atten_status_combo.current(0)

        #buttons frame
        btn_frame=Frame(left_inside_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=260, width=584, height=37)
        #import csv button
        import_btn=Button(btn_frame,text="Import CSV",command=self.importCsv, width="15", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        import_btn.grid(row=0, column=0)
        #export csv button
        export_btn=Button(btn_frame,text="Export CSV", command=self.exportCsv,width="15", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        export_btn.grid(row=0, column=1)
        #update button
        update_btn=Button(btn_frame,text="Update",command=self.update_atten_data,width="15", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        update_btn.grid(row=0, column=2)
        #Reset button
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_btn_data, width="15", font=("times new roman", 12, "bold"),bg="blue", fg="white")
        reset_btn.grid(row=0, column=3)

        #Here create right frame
        Right_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE,text="Attendance Details", font=("times new roman", 12, "bold"))
        Right_frame.place(x=680, y=1, width="630", height="440")

        table_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=5,y=10,width=615,height=400)
        #=============== scroll bar table===========
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        self.AttendanceReportTable=ttk.Treeview(table_frame,column=("id","roll no","name","department","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)
        # this will set the column name as heading
        self.AttendanceReportTable.heading("id",text="Attendance ID")
        self.AttendanceReportTable.heading("roll no",text="Roll no")
        self.AttendanceReportTable.heading("name",text="Name")
        self.AttendanceReportTable.heading("department",text="Department")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendance",text="Attendance")
        # it will set the width of column
        self.AttendanceReportTable["show"]="headings"
        self.AttendanceReportTable.column("id",width=100)
        self.AttendanceReportTable.column("roll no",width=100)
        self.AttendanceReportTable.column("name",width=100)
        self.AttendanceReportTable.column("department",width=100)
        self.AttendanceReportTable.column("time",width=100)
        self.AttendanceReportTable.column("date",width=100)
        self.AttendanceReportTable.column("attendance",width=100)

        # this will pack the x and y axis
        self.AttendanceReportTable.pack(fill=BOTH,expand=1)
        # here i will bind the data in table
        self.AttendanceReportTable.bind("<ButtonRelease>", self.getcursor)

         



    #==============fetch import data===============
    def fetch_data(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)
    # here i will create the import csv file function
    def importCsv(self):
        global mydata
        mydata.clear()
        #fln=filedialog.askopenfilename(intial=os.getcwd(),title="Open CSV",filetypes=("CSV File","*csv"),("All File","*.*"),parent=self.root)
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", 
                                 filetypes=[("CSV File", "*.csv"), ("All Files", "*.*")], 
                                 parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetch_data(mydata)
    #==============export data button============
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data", "No Data found to export",parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV", 
                                 filetypes=[("CSV File", "*.csv"), ("All Files", "*.*")], 
                                 parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your data exported successfully")
        except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
    
    def getcursor(self, event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dept.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendance.set(rows[6])


    def update_atten_data(self):
        entries = [

            self.var_atten_id.get(),
            self.var_atten_roll.get(),
            self.var_atten_name.get(),
            self.var_atten_dept.get(),
            self.var_atten_time.get(),
            self.var_atten_date.get(),
            self.var_atten_attendance.get()

        ]

        file_path = r"C:\Users\Administrator\OneDrive\Classroom Facial Recognition system\nazia.csv"
    
    # Read the existing file to avoid duplicate entries
        with open(file_path, "r+", newline="\n") as f:

            reader = csv.reader(f)
            lines = list(reader)
        
        # Flag to check if an entry is updated
            updated = False

            for row in lines:

            # Check if the row is not empty and has the same attendance ID
                if len(row) > 0 and row[0] == entries[0]:  # Assuming the first column is attendance ID
                   print("Duplicate entry found. Updating existing record.")
                   row[:] = entries  # Update the existing row
                   updated = True
                   break
            if not updated:
            # Append new entry if not a duplicate
                lines.append(entries)
            # Move the file pointer to the beginning before overwriting the file
            f.seek(0)
            writer = csv.writer(f)
            writer.writerows(lines)
            f.truncate()  # Ensure no old data remains at the end of the file


    def reset_btn_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dept.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")
    












if __name__ == "__main__":
     root = Tk()  # initialize Tkinter window
     obj = Attendance(root)  # create an instance of the Face_Recognition_System class
     root.mainloop()  # run the application