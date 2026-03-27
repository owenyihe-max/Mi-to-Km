from tkinter import *

window = Tk()
window.title("Python Converter")
window.minsize(width=300, height=200)

entry = Entry(width=30)
entry.insert(END, string="Enter miles here.")
entry.place(x=50, y=50)

label=Label(text=0)

MI_TO_KM = 1.60932

def output():
    try:
        miles = float(entry.get())
        km = round(miles * MI_TO_KM, 2)
        label.config(text=km)
        label.pack()
    except ValueError:
        entry.delete(0, END)
        entry.insert(0, "Please enter a number")

button = Button(text="Convert", command=output)
button.place(x=50, y=125)

window.mainloop()
