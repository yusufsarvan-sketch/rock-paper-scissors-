from tkinter import*
import tkinter.font as font 

my_window = Tk()
my_window.title("Rock Paper Scissors ")

description = Label(text = 'Rock Paper Scissors', font=font.Font(size = 20), fg="grey")

frame = Frame(my_window)
frame.pack(pady = 25)

message_one = Label(frame,text = 'Your options:', font=font.Font(size = 10),fg = "grey")
message_one.grid(row= 0, column = 0)

Rock_btn = Button(frame,text = 'Rock', width= 15, fg = "black", bg="pink",bd = 0,padx= 10, pady = 10)
Rock_btn.grid(row= 1,column= 1)

Paper_btn = Button(frame,text = 'Paper', width= 15, fg = "black", bg= "grey", bd = 0,padx =10,pady=10)
Paper_btn.grid(row=1,column=3)

Scissors_btn = Button(frame,text = 'Scissors', width =15,fg = "black", bg="light blue", bd= 0 , padx = 10, pady = 10 )
Scissors_btn.grid(row=1, column=5)

message_two=Label(frame, text = 'Score:',font=font.Font(size=10), fg="grey")
message_two.grid(row=3,column=0)

message_three = Label(frame,text = 'You Selected:',font=font.Font(size=10),fg="black")
message_three.grid(row = 4,column=1)

message_four = Label (frame,text= 'computer selected:',font=font.Font(size=10),fg = "black")
message_four.grid(row=5,column=1)

message_five = Label (frame,text= 'player score',font=font.Font(size=10),fg= "black")
message_five.grid(row= 4, column=3 )

message_six= Label(frame,text = 'computer score ', font= font.Font(size= 10),fg="black")
message_six.grid(row= 5, column= 3)

my_window.geometry('500x250')
my_window.mainloop()




