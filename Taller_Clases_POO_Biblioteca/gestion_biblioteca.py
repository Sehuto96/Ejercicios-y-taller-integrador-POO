#Creacion de clase libro, construsctor
class Libro:
    def __init__(self, titulo, autor, paginas):  #__init__ es el constuctor de la clase, self representa al objeto que se esta creando
        self.titulo = titulo
        self.autor = autor    #Aqui los self. significa que estamos accediendo a los atributos del objeto que se esta creando
        self.paginas = paginas
        self.disponible = True  #Atributo que indica si el libro esta disponible o no

# Creaccion del metodo prestar()
    def prestar(self):
        if self.disponible:
            self.disponible = False
            return f"El libro '{self.titulo}' ha sido prestado."
        else:
            return f"El libro '{self.titulo}' no está disponible para prestar." 
        
# Creaccion del metodo devolver()
    def devolver(self):
        if not self.disponible:
            self.disponible = True
            return f"El libro '{self.titulo}' ha sido devuelto."
        else:
            return f"El libro '{self.titulo}' no estaba prestado."
        
# Creacion del metodo informacion()
    def informacion(self):
        disponibilidad = "disponible" if self.disponible else "no disponible"
        return f"Título: {self.titulo}, Autor: {self.autor}, Páginas: {self.paginas}, Estado: {disponibilidad}"

# Creacion de la funcion main()    
def main():
    libro1 = Libro("Ensayo sobre la ceguera", "José Saramago", 352)
    libro2 = Libro("Ensayo sobre la lucidez", "José Saramago", 368)
    libro3 = Libro("Cien años de soledad", "Gabriel García Márquez", 417)

# Mostrar informacion de los libros 
    print("=== Informacion inicial de los libros ===")
    print(libro1.informacion())
    print("\n")  
    print(libro2.informacion())
    print("\n") 
    print(libro3.informacion())
    print("\n")  

# Prestar los libros
    print("=== Prestamo de libros ===")
    print(libro1.prestar())
    print(libro2.prestar())
    print("\n")
    
# Intentar prestar un libro que ya fue prestado
    print("=== Intento de prestamo de libro ya prestado ===")
    print(libro1.prestar())
    print("\n")
    
# Mostrar informacion de los libros despues del prestamo
    print("=== Informacion de los libros despues del prestamo ===")
    print(libro1.informacion())
    print("\n")
    
# Devolver un libro
    print("=== Devolucion de libro ===")
    print(libro1.devolver())
    print("\n")
    
# Intentar devolver un libro ya disponible
    print("=== Intento de devolucion de libro ya disponible ===")
    print(libro1.devolver())
    print("\n")
    
# Mostrar informacion final de los libros
    print("=== Informacion final de los libros ===")
    print(libro1.informacion())
    print("\n")
    print(libro2.informacion())
    print("\n")
    print(libro3.informacion())
    print("\n")
    
# Llamada a la funcion main() para ejecutar el programa    
if __name__ == "__main__":     # __name__ es una variable especial que se establece en "__main__" 
    main()                     # 