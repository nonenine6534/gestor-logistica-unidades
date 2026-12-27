"""Gestor de logística: inventario, solicitudes y entregas (datos ficticios)."""
from dataclasses import dataclass, field

@dataclass
class Articulo:
    nombre: str; cantidad: int; minimo: int = 5
    @property
    def estado(self):
        if self.cantidad == 0: return "agotado"
        if self.cantidad <= self.minimo: return "stock bajo"
        return "disponible"

@dataclass
class Gestor:
    articulos: dict = field(default_factory=dict)
    entregas: list = field(default_factory=list)
    def agregar(self, nombre, cantidad, minimo=5):
        if cantidad < 0 or minimo < 0: raise ValueError("cantidad/minimo no pueden ser negativos")
        if nombre in self.articulos: self.articulos[nombre].cantidad += cantidad
        else: self.articulos[nombre] = Articulo(nombre, cantidad, minimo)
    def solicitar(self, nombre, cantidad, solicitante="unidad"):
        """Entrega solo si hay stock suficiente; nunca deja stock negativo."""
        if cantidad <= 0: raise ValueError("la solicitud debe ser positiva")
        a = self.articulos.get(nombre)
        if a is None or a.cantidad < cantidad: return False
        a.cantidad -= cantidad
        self.entregas.append((solicitante, nombre, cantidad))
        return True
    def alertas(self):
        return [a for a in self.articulos.values() if a.estado != "disponible"]
    def resumen(self):
        for a in self.articulos.values(): print(f"- {a.nombre}: {a.cantidad} ({a.estado})")
        print(f"Entregas registradas: {len(self.entregas)}")
        for a in self.alertas(): print(f"ALERTA {a.nombre}: {a.estado} ({a.cantidad}, mínimo {a.minimo})")
        return sum(a.cantidad for a in self.articulos.values())

if __name__ == "__main__":
    g = Gestor(); g.agregar("Radios", 24, 5); g.agregar("Mochilas", 12, 5); g.agregar("Botiquines", 7, 5)
    print("Entrega válida:", g.solicitar("Radios", 4, "Unidad Alfa"))
    print("Entrega sin stock:", g.solicitar("Botiquines", 99))
    print("Entrega que deja stock bajo:", g.solicitar("Botiquines", 3, "Unidad Bravo"))
    g.resumen()
