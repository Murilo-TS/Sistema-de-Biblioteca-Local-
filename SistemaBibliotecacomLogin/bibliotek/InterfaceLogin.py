# Interface Gráfica
import customtkinter as ctk
import tkinter as tk
import Interface
#import time

# Define tempo de carregamento
#def loading():
#    return time.sleep(0.5)

#fecha a interface project
def close():
    return project.destroy()

#Abre outra janela
def entrada():
    interface = Interface
    interface.BibliotecaApp(tk.Tk())

#função para validar o login
def verific():
    user = camp_user.get()
    key = camp_key.get()

    if user == 'Mur♣eee'and key == "1213":
        resultado.configure(text='Sucess', text_color='green')
        project.after(2000, entrada())
        close()
    else: resultado.configure(text='Failed. try again.', text_color='red')

#primeira interface
#define aparencia
ctk.set_appearance_mode("system")

#define como será a janela
project = ctk.CTk()
project.title("Login")
project.iconbitmap("C:/Users/muril/OneDrive/Área de Trabalho/BibliotecaLogo.ico")
project.geometry("300x250+800+200")

#Campo para usuario
label_user = ctk.CTkLabel(project, text="User")
label_user.pack(pady=10)
#entrada de dado user
camp_user = ctk.CTkEntry(project, placeholder_text='Digite seu user')
camp_user.pack()

#Campo para senha
label_key = ctk.CTkLabel(project, text="Senha")
label_key.pack(pady=5)
#entrada de dado senha
camp_key = ctk.CTkEntry(project, placeholder_text='Digite sua senha', show='*')
camp_key.pack()

#botão para validar dados dos campos
bott_user = ctk.CTkButton(project, text='Entrar', command=verific)
bott_user.pack(pady=10)

#exibe resultado da validação
resultado = ctk.CTkLabel(project, text='')
resultado.pack(pady=20)

#inicia o sistema
project.mainloop()
