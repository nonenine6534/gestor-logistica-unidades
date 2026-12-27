# Gestor de logística de unidades

Controla inventario, solicitudes y entregas de material con alertas de stock. Proyecto educativo de práctica de Carlos Destrades (nonenine6534), datos ficticios.

## Problema que resuelve
Un inventario que solo suma y resta no avisa antes de quedarse sin material ni deja rastro de quién recibió qué. Aquí cada artículo tiene un **mínimo**, las entregas quedan registradas con solicitante y el stock nunca queda negativo.

## Cómo ejecutarlo
```bash
python3 main.py
python3 test_main.py
```
Sin dependencias externas.

## Ejemplo
```text
Entrega válida: True
Entrega sin stock: False
...
ALERTA Botiquines: stock bajo (4, mínimo 5)
```

## Mejora del 2026-12-27
- Artículos con mínimo y estados disponible/stock bajo/agotado.
- Solicitudes con solicitante e historial de entregas; reposición sumando al mismo artículo.
- Validación de cantidades y `test_main.py` con 3 pruebas.
