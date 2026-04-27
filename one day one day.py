from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import requests


# print(url.status_code)


# data = url.json()
# print(data)

# print('Погода в Москве:', data['weather'][0]['description'])



win = Tk()
win.title('Прогноз погоды')
win.geometry('1000x800')

lbl = Label(text='Города')
lbl.pack()

cities = ['Moscow', 'Saint Petersburg', 'Kazan', 'Samara', 'Ulyanovsk', 'Sochi', 'Tuapse', 'Vladivostok', 'Syzran', 'Ryazan']


cmb = ttk.Combobox(values=cities, state='readonly', width=50)
cmb.pack()

def weather():
    txt.delete('1.0', END)
    API_key = 'ff03ab0c7f856e10ffcb3613e16743c0'
    city = cmb.get()
    url = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}&units=metric&lang=ru')
    data = url.json()
    x1 = f'Погода в {city}:', data['weather'][0]['description']
    if data['weather'][0]['description'] == 'пасмурно':
        txt.insert('1.0', x1, '🌧')
    else:
        txt.insert('1.0', x1)


btn = ttk.Button(text='Посмотреть погоду', command=weather)
btn.pack()





txt = Text()
txt.pack()


lbl1 = Label(text='Перевод городов', foreground='gray')
lbl1.place(x=450, y=455)

lbl2 = Label(text='Moscow - Москва', foreground='gray')
lbl2.place(x=450, y=475)
lbl3 = Label(text='Saint Petersburg - Санкт-Петербург', foreground='gray')
lbl3.place(x=450, y=495)
lbl4 = Label(text='Kazan - Казань', foreground='gray')
lbl4.place(x=450, y=515)
lbl5 = Label(text='Samara - Самара', foreground='gray')
lbl5.place(x=450, y=535)
lbl6 = Label(text='Ulyanovsk - Ульяновск', foreground='gray')
lbl6.place(x=450, y=555)
lbl7 = Label(text='Sochi - Сочи', foreground='gray')
lbl7.place(x=450, y=575)
lbl7 = Label(text='Tuapse - Туапсе', foreground='gray')
lbl7.place(x=450, y=595)
lbl7 = Label(text='Vladivostok - Владивосток', foreground='gray')
lbl7.place(x=450, y=615)
lbl7 = Label(text='Syzran - Сызрань', foreground='gray')
lbl7.place(x=450, y=635)
lbl7 = Label(text='Ryazan - Рязань', foreground='gray')
lbl7.place(x=450, y=655)




win.mainloop()