from tkinter import *
import mysql.connector

root = Tk()
root.title("Form")
root.geometry("400x300")




try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="*****",  
        database="music"
    )
    cursor = conn.cursor()
    
except mysql.connector.Error as err:
    print("Error:", err)

# Labels and Entries
Label(root, text="First Name").place(x=20, y=50)
entry_fname = Entry(root)
entry_fname.place(x=120, y=50)

Label(root, text="Last Name").place(x=20, y=90)
entry_lname = Entry(root)
entry_lname.place(x=120, y=90)

Label(root, text="Gender").place(x=20, y=130)
gender_var = StringVar()
gender_var.set("Male")
OptionMenu(root, gender_var, "Male", "Female", "other").place(x=120, y=130)

Label(root, text="Mobile Number").place(x=20, y=170)
entry_mname = Entry(root)
entry_mname.place(x=120, y=170)

# Function to insert data
def submit():
    fname = entry_fname.get()
    lname = entry_lname.get()
    gender = gender_var.get()
    mobile_number = entry_mname.get()



    try:
        sql = "INSERT INTO puni (first_name, last_name, gender,mobile_number) VALUES (%s, %s, %s,%s)"
        val = (fname, lname, gender,mobile_number)
        cursor.execute(sql, val)
        conn.commit()
        print("Data inserted successfully!")
    except mysql.connector.Error as err:
        print("Error inserting:", err)

Button(root, text="Submit", command=submit).place(x=120, y=200)

root.mainloop()

cursor.close()
conn.close()





