# Подсчет гласных букв в строке
from tkinter import *

def schet():
    vowels = "аеёиоуэыюя"
    stroka = entry.get()
    count = 0
    for c in stroka.lower():
        if c in vowels:
            count += True
    entry2.delete(0,END)
    if count == 0:
        entry2.insert(0, "Гласные буквы отсутствуют")
    else:
        entry2.insert(0,count)

def close_root():
    root.destroy()

root = Tk() # создаем корневой объект – окно (методичка)
root.title("ГЛАСНОСЧЕТ 1.0") # устанавливаем заголовок окна (методичка)
root.geometry("600x200") # устанавливаем размеры окна (методичка)
label = Label(text="Введите текст для подсчета гласных букв:") # создаем текстовую метку (методичка)
label.pack() # размещаем метку в окне (методичка)

entry=Entry(width=50)
entry.pack()
button=Button(text="Подсчитать",command=schet,background="#00ffe1",width=10, pady=5)
button.pack()
label2 = Label(text="Гласных содержится:")
label2.pack()
entry2=Entry(width=50)
entry2.pack()
button2=Button(text="Выйти",command=close_root,background="#00ffe1",width=10, pady=5)
button2.pack()

root.mainloop()
