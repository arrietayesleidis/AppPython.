import mysql.connector

class Usuario:
    def __init__(self, nombre, apellido, email, username, clave, rol):
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.username = username
        self.clave = clave
        self.rol = rol

    def validarUsuario(self, username, clave, db_connection):
        cursor = db_connection.connect()
        sql = "SELECT * FROM Usuarios WHERE Username = %s AND Clave = %s"
        cursor.execute(sql, (username, clave))
        result = cursor.fetchall()
        db_connection.close()
        return result

    def registrarUsuarios(self, db_connection):
        cursor = db_connection.connect()
        sql = "INSERT INTO Usuarios (NombreCompleto, Username, Clave, Correo, Rol) VALUES (%s, %s, %s, %s, %s)"
        nombre_completo = f"{self.nombre} {self.apellido}"
        values = (nombre_completo, self.username, self.clave, self.email, self.rol)
        try:
            cursor.execute(sql, values)
            db_connection.connection.commit()
            db_connection.close()
            return True
        except mysql.connector.Error as error:
            print(error)
            db_connection.close()
            return False