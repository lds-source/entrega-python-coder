class Cliente:
    contador_id = 0
    def __init__(self,usuario,clave):
        Cliente.contador_id += 1 
        self.id = Cliente.contador_id
        self.usuario = usuario
        self.clave = clave
    def __str__(self):
        return f"ID: {self.id} | Usuario: {self.usuario}"
    
class Comprador(Cliente):
    def comprar(self,producto):
        print(f"El cliente {self.usuario} ha comprado: {producto}")
class Vendedor(Cliente):
    def vender(self, producto):
        print(f"El vendedor {self.usuario} ha publicado: {producto}")