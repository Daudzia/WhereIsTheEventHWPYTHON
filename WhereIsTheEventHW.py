from tkinter import *
def convert():
    inches = float(e1.get())
    cm = inches * 2.54
    result_label.config(text="Centimeters: " + str(round(cm, 2)))
root = Tk()
root.title("Inches to CM")
root.geometry(('400x400'))
Label(root, text="Enter Inches:").grid(row=0, column=0)
e1 = Entry(root)
e1.grid(row=0, column=1)
btn = Button(root, text="Convert", command=convert)
btn.grid(row=1, column=0, columnspan=2)
result_label = Label(root, text="")
result_label.grid(row=2, column=0, columnspan=2)
root.mainloop()