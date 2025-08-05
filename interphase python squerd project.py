#Q1
import tkinter as tk
w = tk.Tk()
w.geometry('300x150')
w.title("message")
label_1 = tk.Label(w, text='Amina Atif Alsulmi 2230003547', background='green', foreground='black', font='times')
label_1.pack(anchor=tk.W)
stringVar = tk.StringVar()
label_2 = tk.Label(w, textvariable=stringVar)
label_2.pack(pady=5)
entry = tk.Entry(w, width=25)
entry.pack(pady=5)
def message():
    stringVar.set('Hello {}! Have a Nice day'.format(entry.get()))
b1 = tk.Button(w, text='Validate!', command=message, width=20)
b1.pack(pady=10)
def enter(event):
    w.config(background='yellow')
def leave(event):
    w.config(background='red')
w.bind('<Enter>', enter)
w.bind('<Leave>', leave)
w.mainloop()

#Q2
import tkinter as tk
window = tk.Tk()
window.title('square')
frame_a = tk.Frame()
label_a = tk.Label(frame_a, text='Enter the value of N:')
label_b = tk.Label(frame_a, text='Here is the Square of N:')
entry_a = tk.Entry(frame_a)
entry_b = tk.Entry(frame_a)
label_a.grid(row=0, column=0, pady=4)
entry_a.grid(row=0, column=1)
label_b.grid(row=1, column=0, pady=4)
entry_b.grid(row=1, column=1)
frame_a.pack(pady=4)
label_c = tk.Label(text='Amina Atif Alsulmi 2230003547', background='red', foreground='black', font='times')
label_c.pack()
def callback(event):
    n = int(entry_a.get())
    entry_b.delete(0, 'end')
    entry_b.insert(0, n * n)
entry_a.bind('<Return>', callback)
window.geometry('350x150')
window.mainloop()