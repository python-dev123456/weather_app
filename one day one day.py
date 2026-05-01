import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=r'C:\Users\данил степной\python_practic\sitisnichki\neww\.env')




from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import requests



win = Tk()
win.title('Прогноз погоды')
win.geometry('1000x900')
win.config(bg='black')

lbl = Label(text='Города/Cities', font=('Arial 15'))
lbl.config(bg='black', fg="#6F88F7")
lbl.pack()

cities = ['Moscow', 'Saint Petersburg', 'Kazan', 'Samara', 'Ulyanovsk', 'Sochi', 'Tuapse', 'Vladivostok', 'Syzran', 'Ryazan', 'Novosibirsk', 'Omsk', 'Kursk', 'Smolensk']


cmb = ttk.Combobox(values=cities, state='readonly', width=50)
cmb.pack()



def weather():
    txt.delete('1.0', END)
    API_key = os.getenv('apiska')
    city = cmb.get()
    if city == '':
        messagebox.showerror('Ошибка', 'Выберите город')
        return
    url = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}&units=metric&lang=ru')
    data = url.json()
    x1 = f"Погода в {city}: {data['weather'][0]['description']}"
    x2 = f" Скорость ветра в {city}: {data['wind']['speed']}"
    x3 = f" Влажность в {city}: {data['main']['humidity']}"
    x4 = x1 + x2 + x3
    if data['weather'][0]['description'] == 'пасмурно':
        txt.insert('1.0', x1 + ' 🌧')
    else:
        txt.insert('1.0', x1)






btn = Button(text='Посмотреть погоду', command=weather, bg='black', fg="#6F88F7", border=0, font=('Arial 15'))
btn.pack()




txt = Text(bg='black', fg="#6F88F7", bd=0)
txt.pack()


lbl1 = Label(text='Перевод городов', foreground='#6F88F7', bg='black', font=('Arial 15'))
lbl1.pack()#place(x=450, y=455)

lbl2 = Label(text='Moscow - Москва', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl2.pack()#place(x=450, y=475)
lbl3 = Label(text='Saint Petersburg - Санкт-Петербург', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl3.pack()#place(x=450, y=495)
lbl4 = Label(text='Kazan - Казань', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl4.pack()#place(x=450, y=515)
lbl5 = Label(text='Samara - Самара', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl5.pack()#place(x=450, y=535)
lbl6 = Label(text='Ulyanovsk - Ульяновск', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl6.pack()#place(x=450, y=555)
lbl7 = Label(text='Sochi - Сочи', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl7.pack()#place(x=450, y=575)
lbl8 = Label(text='Tuapse - Туапсе', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl8.pack()#place(x=450, y=595)
lbl9 = Label(text='Vladivostok - Владивосток', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl9.pack()#place(x=450, y=615)
lbl10 = Label(text='Syzran - Сызрань', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl10.pack()#place(x=450, y=635)
lbl11 = Label(text='Ryazan - Рязань', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl11.pack()#place(x=450, y=655)
lbl12 = Label(text='Novosibirsk - Новосибирск', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl12.pack()#place(x=450, y=655)
lbl13= Label(text='Omsk - Омск', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl13.pack()#place(x=450, y=655)
lbl14 = Label(text='Kursk - Курск', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl14.pack()#place(x=450, y=655)
lbl15 = Label(text='Smolensk - Смоленск', foreground='#6F88F7', bg='black', font=('Arial 13'))
lbl15.pack()#place(x=450, y=655)



win.mainloop()