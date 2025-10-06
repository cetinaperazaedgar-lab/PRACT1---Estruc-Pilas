class Pila:
    def __init__(self, capacidad):
        self.items = []
        self.capacidad = capacidad
        self.tope = 0

    def insertar(self, elemento):
        if self.tope < self.capacidad:
            self.items.append(elemento)
            self.tope += 1
            print(f"Insertar({elemento}) → Pila: {self.items}, TOPE={self.tope}")
        else:
            print(f"Error: Desbordamiento. No se puede insertar {elemento}.")

    def eliminar(self, nombre_op):
        if self.tope > 0:
            eliminado = self.items.pop()
            self.tope -= 1
            print(f"Eliminar({nombre_op}) → Se quitó {eliminado}, Pila: {self.items}, TOPE={self.tope}")
        else:
            print(f"Error: Subdesbordamiento al intentar eliminar {nombre_op}. La pila está vacía.")


# Crear pila con capacidad máxima de 8
pila = Pila(8)

# Secuencia de operaciones
pila.insertar("X")   # a
pila.insertar("Y")   # b
pila.eliminar("Z")   # c
pila.eliminar("T")   # d
pila.eliminar("U")   # e
pila.insertar("V")   # f
pila.insertar("W")   # g
pila.eliminar("p")   # h
pila.insertar("R")   # i

# Estado final
print("\n📌 Estado final de la pila:")
print(f"Pila: {pila.items}, TOPE={pila.tope}")
print(f"Cantidad de elementos: {len(pila.items)}")
