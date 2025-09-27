import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker('es_ES')  # para generar nombres en español

# Listas para datos aleatorios
clientes = [fake.name() for _ in range(1000)]  # 1000 clientes distintos
productos = [
    ("Laptop", "Electrónica"),
    ("Smartphone", "Electrónica"),
    ("Camiseta", "Ropa"),
    ("Zapatos", "Ropa"),
    ("Silla Oficina", "Muebles"),
    ("Mesa Comedor", "Muebles"),
    ("Libro Cocina", "Libros"),
    ("Audífonos", "Electrónica"),
    ("Reloj", "Accesorios"),
    ("Bolso", "Accesorios")
]
ciudades = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Zaragoza", "Málaga", "Bilbao", "Granada", "Alicante", "Córdoba"]
vendedores = [fake.name() for _ in range(50)]  # 50 vendedores
estados = ['Cerrado', 'Pendiente', 'Cancelado']

# Rango de fechas: últimos 365 días
end_date = datetime.now()
start_date = end_date - timedelta(days=365)

def random_date(start, end):
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)

# Precio base según categoría
precio_categoria = {
    "Electrónica": (100, 2000),
    "Ropa": (10, 200),
    "Muebles": (50, 1500),
    "Libros": (5, 50),
    "Accesorios": (20, 500)
}

# Generar registros
registros = []
for _ in range(100000):
    cliente = random.choice(clientes)
    producto, categoria = random.choice(productos)
    precio_min, precio_max = precio_categoria[categoria]
    precio = round(random.uniform(precio_min, precio_max), 2)
    cantidad = random.randint(1, 20)
    ciudad = random.choice(ciudades)
    vendedor = random.choice(vendedores)
    fecha = random_date(start_date, end_date).strftime('%Y-%m-%d')
    estado = random.choices(estados, weights=[0.7, 0.2, 0.1])[0]  # más cerrados
    valor_venta = round(precio * cantidad, 2)
    comision = round(valor_venta * 0.05, 2)

    registros.append([
        cliente, producto, precio, cantidad, ciudad, vendedor, fecha, estado, valor_venta, comision, categoria
    ])

# Crear DataFrame y exportar CSV
df = pd.DataFrame(registros, columns=[
    "CLIENTE", "PRODUCTO", "PRECIO", "CANTIDAD", "CIUDAD", "VENDEDOR", "FECHA", "ESTADO", "VALOR_VENTA", "COMISION", "CATEGORIA"
])

df.to_csv("ventas_simuladas.csv", index=False)
print("Archivo CSV generado con 100,000 registros")
