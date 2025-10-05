import tkinter as tk
from tkinter import messagebox, ttk
import util.generic as utl
import re
from Clases.Usuario import Usuario
from Clases.db import Database
import webbrowser

class FrmDashboard(tk.Tk):
    def __init__(self, nombre_completo="", email="", rol=""):
        self.nombre_completo = nombre_completo
        self.email = email
        self.rol = rol
        super().__init__()
        self.title("Panel Administrativo")
        self.resizable(False, False)
        self.ancho_pantalla = self.winfo_screenwidth()
        self.alto_pantalla = self.winfo_screenheight()
        self.geometry(f"{self.ancho_pantalla}x{self.alto_pantalla}")
        
        menubar = tk.Menu(self)  
        menuuser = tk.Menu(menubar, tearoff=0)  
        menuuser.add_command(label="Administracion de Usuarios", command=self.main_usuarios)  
        menubar.add_cascade(label="Usuarios", menu=menuuser)  

        self.config(menu=menubar)

        self.frame_user_info = tk.Frame(self, bd=0, relief=tk.SOLID, width=200)
        self.frame_user_info.pack(side=tk.LEFT, padx=4, pady=5, fill="y")
        texto = tk.Label(self.frame_user_info, text="PANEL ADMINISTRATIVO", font=('Times', 20))
        texto.pack(padx=20, pady=4)
        self.usrimg = utl.leer_imagen(r"C:\AppPython\LoginApp\imagenes\userinfo.png", (128, 128))
        tk.Label(self.frame_user_info, image=self.usrimg).pack(padx=30, pady=4)
        tk.Label(self.frame_user_info, text=self.nombre_completo, font=('Times', 14)).pack(padx=40, pady=4)  # Solo una vez
        tk.Label(self.frame_user_info, text=self.email, font=('Times', 14)).pack(padx=50, pady=4)
        tk.Label(self.frame_user_info, text=f"Rol: {self.rol}", font=('Times', 14)).pack(padx=50, pady=4)
        self.imgfacebook = utl.leer_imagen(r"C:\AppPython\LoginApp\imagenes\face.png", (32, 32))
        self.imglinkedin = utl.leer_imagen(r"C:\AppPython\LoginApp\imagenes\linkedin.png", (32, 32))
        self.imgwebsite = utl.leer_imagen(r"C:\AppPython\LoginApp\imagenes\website.png", (32, 32))
        self.imglogout = utl.leer_imagen(r"C:\AppPython\LoginApp\imagenes\logout.png", (32, 32))
        tk.Button(self.frame_user_info, image=self.imgfacebook, command=self.abrirface).place(x=100, y=300)
        tk.Button(self.frame_user_info, image=self.imglinkedin, command=self.abrirlink).place(x=140, y=300)
        tk.Button(self.frame_user_info, image=self.imgwebsite, command=self.abrirweb).place(x=180, y=300)
        tk.Button(self.frame_user_info, image=self.imglogout, command=self.logout).place(x=220, y=300)
        
        self.frame_data = tk.Frame(self, bd=0, relief=tk.SOLID, width=f"{self.ancho_pantalla-200}")
        self.frame_data.pack(side=tk.RIGHT, padx=4, pady=5, fill="both", expand=1)
        textobienvenida = tk.Label(self.frame_data, text="BIENVENIDO AL SISTEMA", font=('Times', 20))
        textobienvenida.pack(padx=20, pady=4)

        self.frame_dinamyc = tk.Frame(self.frame_data, bd=0, relief=tk.SOLID, width=f"{self.ancho_pantalla-200}")
        self.frame_dinamyc.pack(side=tk.RIGHT, padx=4, pady=5, fill="both", expand=1)

    def main_usuarios(self):
        self.formulario_usuario()
        self.listar_usuarios()

    def formulario_usuario(self):
        labelform = tk.Label(self.frame_dinamyc, text="\uf0c9 REGISTRO DE USUARIOS", font=('Times', 16), fg="#9fa8da")
        labelform.place(x=70, y=30)
        
        labelnombre = tk.Label(self.frame_dinamyc, text="Nombre:", font=('Times', 14))
        labelnombre.place(x=70, y=100)
        self.cnombre = tk.Entry(self.frame_dinamyc, width=40)
        self.cnombre.place(x=220, y=100)

        labelapellido = tk.Label(self.frame_dinamyc, text="Apellido:", font=('Times', 14))
        labelapellido.place(x=70, y=130)
        self.capellido = tk.Entry(self.frame_dinamyc, width=40)
        self.capellido.place(x=220, y=130)

        labelusuario = tk.Label(self.frame_dinamyc, text="Username:", font=('Times', 14))
        labelusuario.place(x=70, y=160)
        self.cusuario = tk.Entry(self.frame_dinamyc, width=40)
        self.cusuario.place(x=220, y=160)

        labelclave = tk.Label(self.frame_dinamyc, text="Contraseña:", font=('Times', 14))
        labelclave.place(x=500, y=100)
        self.cclave = tk.Entry(self.frame_dinamyc, width=40, show="*")
        self.cclave.place(x=600, y=100)

        labelcorreo = tk.Label(self.frame_dinamyc, text="Correo:", font=('Times', 14))
        labelcorreo.place(x=500, y=130)
        self.ccorreo = tk.Entry(self.frame_dinamyc, width=40)
        self.ccorreo.place(x=600, y=130)

        labeltipo = tk.Label(self.frame_dinamyc, text="Rol:", font=('Times', 14))
        labeltipo.place(x=500, y=160)
        self.listatipo = tk.Listbox(self.frame_dinamyc, selectmode="Single", width=40, height=2)
        self.listatipo.place(x=600, y=160)
        self.listatipo.insert(1, "Administrador")
        self.listatipo.insert(2, "Vendedor")

        btnguardar = tk.Button(self.frame_dinamyc, text="\uf0c7 GUARDAR", font=('Times', 14), command=self.save_user)
        btnguardar.place(x=700, y=200)

    def listar_usuarios(self):
        tk.Label(self.frame_dinamyc, text="\uf00b LISTADO DE USUARIOS", font=('Times', 16), fg="#9fa8da").place(x=70, y=250)
        self.tablausuarios = ttk.Treeview(self.frame_dinamyc, columns=("Id", "NombreCompleto", "Username", "Email", "Rol"))
        self.tablausuarios.heading("Id", text="ID")
        self.tablausuarios.heading("NombreCompleto", text="Nombre Completo")
        self.tablausuarios.heading("Username", text="Usuario")
        self.tablausuarios.heading("Email", text="Email")
        self.tablausuarios.heading("Rol", text="Rol")
        self.tablausuarios.column("Id", width=50, anchor="center")
        self.tablausuarios.column("NombreCompleto", width=150, anchor="center")
        self.tablausuarios.column("Username", width=100, anchor="center")
        self.tablausuarios.column("Email", width=150, anchor="center")
        self.tablausuarios.column("Rol", width=120, anchor="center")
        self.tablausuarios["show"] = "headings"  
        sql = "SELECT * FROM Usuarios"
        db1 = Database()
        db_users = db1.select(sql)
        if db_users:
            for usuarios in db_users:
                self.tablausuarios.insert("", "end", values=(usuarios[0], usuarios[1], usuarios[2], usuarios[4], usuarios[5]))
        self.tablausuarios.place(x=70, y=300, width=800, height=200)
        btneliminar = tk.Button(self.frame_dinamyc, text="\uf0c7 Eliminar", font=('Times', 14), command=self.delete_user)
        btneliminar.place(x=70, y=520)
        btnupdate = tk.Button(self.frame_dinamyc, text="\uf0c7 Actualizar", font=('Times', 14), command=self.update_user)
        btnupdate.place(x=200, y=520)

    def save_user(self):
        for index in self.listatipo.curselection():
            tipo_user = self.listatipo.get(index)
       
        email = self.ccorreo.get()
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            messagebox.showerror('Error', "Por favor, ingrese un correo válido (ejemplo: usuario@dominio.com)", parent=self)
            return
        if self.cnombre.get() == "" or self.capellido.get() == "" or self.cusuario.get() == "" or self.ccorreo.get() == "" or self.cclave.get() == "" or not tipo_user:
            messagebox.showinfo('Info', "Debe llenar todos los campos", parent=self)
            return 
        else:
            nuevo_usuario = Usuario(self.cnombre.get(), self.capellido.get(), self.ccorreo.get(), self.cusuario.get(), self.cclave.get(), tipo_user)
            db1 = Database()
            if nuevo_usuario.registrarUsuarios(db1):
                messagebox.showinfo('Info', "Usuario registrado con exito :-)", parent=self)
                
                self.cnombre.delete(0, tk.END)
                self.capellido.delete(0, tk.END)
                self.cusuario.delete(0, tk.END)
                self.cclave.delete(0, tk.END)
                self.ccorreo.delete(0, tk.END)
                self.listatipo.selection_clear(0, tk.END) 
                self.listar_usuarios() 
            else:
                messagebox.showinfo('Error', "Ha habido un falla al intentar guardar el registro :-(", parent=self)

    def delete_user(self):
        selected_item = self.tablausuarios.selection()
        if selected_item:
            values = self.tablausuarios.item(selected_item)["values"]
            username = values[2]  
            sql = "DELETE FROM Usuarios WHERE Username=%s"
            db1 = Database()
            db1.delete(sql, (username,))
            messagebox.showinfo('Info', "Usuario eliminado con exito", parent=self)
            self.listar_usuarios() 

    def update_user(self):
        selected_item = self.tablausuarios.selection()
        if selected_item:
            values = self.tablausuarios.item(selected_item)["values"]
            username = values[2]  
            sql = "SELECT * FROM Usuarios WHERE Username=%s"
            db1 = Database()
            db_users = db1.select(sql, (username,))
            if len(db_users) == 0:
                messagebox.showerror('Error', "Usuario no encontrado", parent=self)
            else:
                nombre_apellido = db_users[0][1].split()
                self.cnombre.delete(0, tk.END)
                self.cnombre.insert(0, nombre_apellido[0] if nombre_apellido else "")
                self.capellido.delete(0, tk.END)
                self.capellido.insert(0, nombre_apellido[-1] if nombre_apellido else "")
                self.cusuario.delete(0, tk.END)
                self.cusuario.insert(0, db_users[0][2])
                self.cclave.delete(0, tk.END)
                self.cclave.insert(0, db_users[0][3])
                self.ccorreo.delete(0, tk.END)
                self.ccorreo.insert(0, db_users[0][4])
                self.listatipo.delete(0, tk.END)
                self.listatipo.insert(1, db_users[0][5])
                self.listatipo.selection_set(0)

    def limpiar_panel(self, panel):
        for widget in panel.winfo_children():
            widget.destroy()

    def logout(self):
        self.destroy()

    def abrirface(self):
        url = "https://www.facebook.com"
        webbrowser.open_new_tab(url)

    def abrirlink(self):
        url = "https://www.linkedin.com"
        webbrowser.open_new_tab(url)

    def abrirweb(self):
        url = "https://itcloud.com.co"
        webbrowser.open_new_tab(url)