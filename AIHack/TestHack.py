from tkinter import *
import os
import time
import tkinter.messagebox as ms

Companies = ['SPACEX' , 'TESLA' , 'OPENAI' , 'NASA','YAHOO','INSTAGRAM','TELEGRAM','AMAZOON']
root = Tk()
root.title("AI Hack")
root.resizable(width=FALSE , height=FALSE)
root.geometry('500x300')
CompanyName = StringVar()
Result = StringVar()

def complte_hack():
    CompanyName = InputEntry.get().upper()
    if CompanyName in Companies:
        hack_window()
    else:
        Result.set('Hack Something Please')
        ms.showwarning('Notice' , 'Enter every Companies with big letter')
def hack_window():
    CompanyName = InputEntry.get().upper()
    Result.set(f'{CompanyName} has hacked!')
    new_root = Toplevel(root)
    new_root.resizable(width=FALSE, height=FALSE)
    new_root.geometry('500x300')
    new_root.title(f'{CompanyName}')

    def users_company():
        ms.showinfo('users', f'You Have Gotten All {CompanyName} users!')
        os.system(f'start cmd /k "echo HackingStarted..... & echo Reverse All DataBase From {CompanyName}.... & echo FBI Following You & echo Your System Will Be ShutDown & dir D:\\ /s % color 4')


    def money_company():
        ms.showinfo('users', f'You Have Gotten All {CompanyName} Moneys!')
        os.system(
            f'start cmd /k "echo HackingStarted..... & echo Reverse All DataBase From {CompanyName} & echo You Got All Money!"')

    def phone_company():
        ms.showinfo('users', f'You Have Gotten All {CompanyName} PhoneNumbers!')
        os.system(
            f'start cmd /k "echo HackingStarted..... & echo Reverse All DataBase From {CompanyName} & echo FBI Following You & echo Your System Will Be ShutDown"')
        time.sleep(10)
        os.system('shutdown /t /s 10')


    Users_Btn = Button(new_root, text=f'Give All {CompanyName} Users Id!', command=users_company)
    Users_Btn.pack(pady=10)
    Money_Btn = Button(new_root, text=f'Give All {CompanyName} Money Id!', command=money_company)
    Money_Btn.pack(pady=10)
    Phone_Btn = Button(new_root, text=f'Give All {CompanyName} PhoneNumbers Id!', command=phone_company)
    Phone_Btn.pack(pady=10)


TextInput = Label(root , text='Witch Company Do You Wanna Hack?: ')
TextInput.pack(padx = 0 , pady = 0)

InputEntry = Entry(root)
InputEntry.pack(padx= 1 , pady=1)

Hack_Btn = Button(root , text="Hack!" , width=5,fg='red' , command=complte_hack)
Hack_Btn.pack(pady=20)
ShowLabel = Label(root,textvariable=Result , font=('Arial' , 20))
ShowLabel.pack(padx = 30 , pady = 40)



root.mainloop()