import tkinter as tk
from tkinter import messagebox
from random import randint
from string import ascii_uppercase

def close():
    window.destroy()

def word_gen(n = randint(30, 35)):
    d = {i + 1: ascii_uppercase[i] for i in range(len(ascii_uppercase))}

    letter1 = randint(1, 26)
    letter2 = randint(1, min(n-letter1-2, 26))
    letter3 = randint(1, min(n - letter1 -letter2- 1, 26))
    letter4 =  n - letter1 - letter2 - letter3
    return d[letter1]+ d[letter2] +d[letter3] + d[letter4]


def key_gen():
    word1 = word_gen()
    word2 = word_gen()
    word3 = word_gen()
    lbl_A.configure(text=f"{word1}-{word2}-{word3}")


window = tk.Tk()
window.title("The Witcher 4")
window.geometry('1200x644')
bg_img = tk.PhotoImage(file='wt4.png')

lbl_bg = tk.Label(window, image=bg_img)
lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

frame = tk.Frame(window,bg='black')
frame.place(relx=0.85, rely=0.80, anchor='center')

lbl_A = tk.Label(frame, text='XXXX-XXXX-XXXX', font=('Arial', 20), bg='black', fg='white')
lbl_A.grid(column=0, row=0, padx=10, pady=15)
arg_A = tk.Entry(frame, width=30)
arg_A.insert(0, 'XXXX-XXXX-XXXX')
arg_A.grid(column=0, row=1, padx=10, pady=15)


btn_calc = tk.Button(frame, text='Generate', command=key_gen)
btn_calc.grid(column=0, row=2, padx=10, pady=15)

btn_exit = tk.Button(frame, text='Cancel', command=close)
btn_exit.grid(column=1, row=2, padx=10, pady=15)


window.mainloop()