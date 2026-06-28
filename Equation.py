import tkinter

def show():
    s = e.get()
    s1 = s
    s = s.replace('x', ' ')
    s = s.replace('=', ' ')
    s = s.split(' ')
    if s[0] != '':
        s = ' '.join(s)
        s = s.replace('^2', '')
    elif s[0] == '':
        s[0] = str(1)
        s = ' '.join(s)
        s = s.replace('^2', '')

    s = s.split(' ')
    i = 0
    while i < len(s):
        s[i] = int(s[i])
        i += 1

    l, r = s1.split('=')
    if r == '0':
        pass
    else:
        r = int(r)
        s[2] += -r
    delta = s[1] ** 2 - 4 * s[0] * s[2]
    d = delta ** 0.5
    r = -1 * s[1]
    r2 = 2 * s[0]
    result1 = r - d
    result2 = r + d
    if delta < 0:
        label_answer.configure(text='No solution')
        label_answer.place(x=150, y=84)
        top.after(2500,top.destroy)
    elif delta == 0:
        label_answer.configure(text=f'{result1/r2}')
        label_answer.place(x=130, y=84)
        top.after(2500,top.destroy)
    else:
        label_answer.configure(text=f'{result1/r2}  &  {result2/r2}')
        label_answer.place(relx=0.5, y=97,anchor='center')


top = tkinter.Tk()
top.geometry('410x170')
top.attributes('-top',True)
# top.resizable(False,False)
top.title('Equation')

e = tkinter.Entry(top,width=38,font=('Arial',13,'bold'))
e.place(x=35,y=60)

label_answer = tkinter.Label(top,font=('Arial',13,'bold'))

button = tkinter.Button(top,text='The answer',command=show)
button.place(x=160,y=110)

button_exit = tkinter.Button(top,text='Exit',command=exit)
button_exit.place(x=180,y=140)

label_question = tkinter.Label(top,text="Enter an quadratic equation(ax^2+bx+c=e)\n(To show power,enter '^'):",font=('Arial',13,'bold'))
label_question.place(x=35,y=5)

top.mainloop()