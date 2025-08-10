from Center_Screen import *
from tkinter import filedialog
from PIL import Image,ImageTk
import os

center(750,750,"File Dialog")

def fileopen():
    global myimage
    filename = filedialog.askopenfilename(initialdir="C:/",title="Select File",filetypes=(("PNG Files","*.PNG"),
                ("JPG Files","*.JPG"),("JPEG Files","*.JPEG"),("All Files","*.*")))
    
    mylabel = Label(win,text=filename)
    mylabel.pack(pady=20)
    
    image = Image.open(filename)
    resized = image.resize((250,300))
    myimage = ImageTk.PhotoImage(resized)
    
    imglabel = Label(win,image=myimage,height=250,width=300)
    imglabel.pack(pady=20)
    
    data = os.path.split(filename)
    out = data[0]
    out1 = data[1]
    
    #data[0] = path name
    #data[1] = file name
    
    mylabel1 = Label(win,text=out)
    mylabel1.pack(pady=20)
    
    mylabel2 = Label(win,text=out1)
    mylabel2.pack(pady=20)
    

    
    

btnfile = Button(win,text="Open File",fg="white",bg="blue",
                 font=("times",15,"bold"),command=fileopen)
btnfile.pack(pady=40)

win.mainloop()