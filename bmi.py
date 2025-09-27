from tkinter import *
from PIL import Image, ImageTk

root = Tk()

root.title("BMI")
root.geometry("800x600")
root.configure(bg="grey")

w = IntVar(value="")
h = IntVar(value="")

def load_and_resize_image(image_path):
    image = Image.open(image_path) 
    image = image.resize((350, 350), Image.Resampling.LANCZOS) 
    return ImageTk.PhotoImage(image)  

image_underweight = load_and_resize_image("thin.png")
image_normal = load_and_resize_image("normal.png")
image_obese = load_and_resize_image("fat.png")

img_label = Label(root, bg="grey")
img_label.place(relx=0.75, rely=0.75, anchor="center")

def calculate():
    bmi = round(w.get()/(h.get()/100)**2, 2)
    if bmi <= 18.5:
        result = "Underweight"
        img_label.config(image=image_underweight)
    elif bmi <= 25.5:
        result = "Normal"
        img_label.config(image=image_normal)
    else:
        result = "Obese"
        img_label.config(image=image_obese)
    
    lb4.config(text=f"Your BMI\n{str(bmi)}\n{result}", fg="khaki")

lb1 = Label(root, text="BMI CALCULATOR", font="Arial 30 bold", fg="skyBlue", bg="grey")
lb1.place(relx=0.5, rely=0.05, anchor="center")

lb2 = Label(root, text="Weight\n(kg)", font="Arial 22 bold", fg="white", bg="grey")
lb2.place(relx=0.25, rely=0.25, anchor="center") 

lb3 = Label(root, text="Height\n(Cm)", font="Arial 22 bold", fg="white", bg="grey")
lb3.place(relx=0.75, rely=0.25, anchor="center")

lb4 = Label(root, font="Arial 20 bold", bg="grey")
lb4.place(relx=0.25, rely=0.75, anchor="center")

e1 = Entry(root, width=15, font="Arial 22 bold", textvariable=w)
e1.place(relx=0.25, rely=0.35, anchor="center") 

e2 = Entry(root, width=15, font="Arial 22 bold", textvariable=h)
e2.place(relx=0.75, rely=0.35, anchor="center") 

btn = Button(root, text="Calculate BMI", font="Arial 24 bold", fg="black", bg="skyBlue", bd=10, command=calculate)
btn.place(relx=0.5, rely=0.55, anchor="center")

root.mainloop()