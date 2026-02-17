from Modelos import Comprador, Vendedor

usuario1 = Comprador ("Ana99", "Clave123")
usuario2 = Vendedor ("Pedro15", "123Clave")

print("Usuarios creados")

print(usuario1)
print(usuario2)

usuario1.comprar("Zapatillas")
usuario2.vender("Remera vintage")