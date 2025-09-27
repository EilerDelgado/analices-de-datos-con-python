import pandas as pd
import numpy as np
from datetime import datetime

# Configuración para mostrar todas las columnas
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

def print_separator(title=""):
    """Función para crear separadores visuales"""
    if title:
        print(f"\n{'='*80}")
        print(f" {title.upper().center(76)} ")
        print(f"{'='*80}")
    else:
        print("-" * 80)

def print_subsection(title):
    """Función para subsecciones"""
    print(f"\n{'-'*50}")
    print(f"📊 {title}")
    print(f"{'-'*50}")

# Cargar datos
try:
    df = pd.read_csv(r"C:\Users\Usuario\Documents\semestre_3\python\evaluacionMomento2\ventas_simuladas.csv")
    print_separator("ANÁLISIS DE DATOS DE VENTAS")
    print(f"✅ Archivo cargado exitosamente")
    print(f"📁 Ubicación: evaluacionMomento2\\ventas_simuladas.csv")
    print("NOTA: Este archivo Python lo genere primero normal desde Pycharm y luego lo pase por la IA para que hiciera una mejor visualización y entendimiento de los datos")
except FileNotFoundError:
    print("❌ Error: No se pudo encontrar el archivo CSV")
    exit()

# 1. Información básica del dataset
print_subsection("1. INFORMACIÓN BÁSICA DEL DATASET")
print(f"📈 Cantidad total de registros: {len(df):,}")
print(f"📋 Columnas disponibles: {list(df.columns)}")
print(f"📏 Dimensiones del dataset: {df.shape[0]:,} filas x {df.shape[1]} columnas")

# 2. Análisis por estado de ventas
print_subsection("2. ANÁLISIS POR ESTADO DE VENTAS")
estados_count = df['ESTADO'].value_counts()
print("Distribución de ventas por estado:")
for estado, cantidad in estados_count.items():
    porcentaje = (cantidad / len(df)) * 100
    print(f"  • {estado}: {cantidad:,} ventas ({porcentaje:.1f}%)")

# 3. Análisis financiero general
print_subsection("3. ANÁLISIS FINANCIERO GENERAL")
total_ventas = df['VALOR_VENTA'].sum()
print(f"💰 Valor total de todas las ventas: ${total_ventas:,.2f}")

# Promedio de comisión para ventas cerradas
ventas_cerradas = df[df['ESTADO'] == 'Cerrado']
if len(ventas_cerradas) > 0:
    promedio_comision = ventas_cerradas['COMISION'].mean()
    print(f"💵 Promedio de comisión por venta cerrada: ${promedio_comision:.2f}")
else:
    print("⚠️  No hay ventas cerradas en el dataset")

# 4. Análisis geográfico
print_subsection("4. ANÁLISIS GEOGRÁFICO")

# Ciudad con más ventas cerradas
if len(ventas_cerradas) > 0:
    ciudad_mas_ventas = ventas_cerradas['CIUDAD'].value_counts().idxmax()
    cantidad_ventas_ciudad = ventas_cerradas['CIUDAD'].value_counts().iloc[0]
    print(f"🏆 Ciudad con mayor número de ventas cerradas: {ciudad_mas_ventas} ({cantidad_ventas_ciudad} ventas)")

# Valor total por ciudad
print(f"\n💰 Valor total de ventas por ciudad:")
ventas_por_ciudad = df.groupby('CIUDAD')['VALOR_VENTA'].sum().sort_values(ascending=False)
for i, (ciudad, valor) in enumerate(ventas_por_ciudad.head(10).items(), 1):
    print(f"  {i:2d}. {ciudad}: ${valor:,.2f}")

# 5. Análisis de productos
print_subsection("5. ANÁLISIS DE PRODUCTOS")
print(f"🛍️  Total de productos únicos vendidos: {df['PRODUCTO'].nunique():,}")

print(f"\n🥇 Top 5 productos más vendidos (por cantidad de registros):")
top_productos = df['PRODUCTO'].value_counts().head(5)
for i, (producto, cantidad) in enumerate(top_productos.items(), 1):
    print(f"  {i}. {producto}: {cantidad} ventas")

# 6. Análisis de vendedores
print_subsection("6. ANÁLISIS DE VENDEDORES")
if len(ventas_cerradas) > 0:
    mejor_vendedor = ventas_cerradas['VENDEDOR'].value_counts().idxmax()
    ventas_mejor_vendedor = ventas_cerradas['VENDEDOR'].value_counts().iloc[0]
    print(f"🏆 Vendedor con mayor número de ventas cerradas: {mejor_vendedor} ({ventas_mejor_vendedor} ventas)")

# 7. Análisis de la venta más alta
print_subsection("7. ANÁLISIS DE VENTA MÁS ALTA")
max_venta = df.loc[df['VALOR_VENTA'].idxmax()]
print(f"💎 Venta con mayor valor: ${max_venta['VALOR_VENTA']:,.2f}")
print(f"👤 Cliente: {max_venta['CLIENTE']}")
print(f"🛍️  Producto: {max_venta['PRODUCTO']}")
print(f"🏢 Ciudad: {max_venta['CIUDAD']}")
print(f"👨‍💼 Vendedor: {max_venta['VENDEDOR']}")

# 8. Validación de datos
print_subsection("8. VALIDACIÓN DE DATOS")

# Verificar ventas con valores inválidos
ventas_invalidas = df[(df['VALOR_VENTA'] <= 0) | (df['COMISION'] <= 0)]
if len(ventas_invalidas) > 0:
    print(f"⚠️  Se encontraron {len(ventas_invalidas)} ventas con valor o comisión nula/negativa")
    print("Detalles de ventas inválidas:")
    print(ventas_invalidas[['CLIENTE', 'PRODUCTO', 'VALOR_VENTA', 'COMISION', 'ESTADO']].head())
else:
    print("✅ No se encontraron ventas con valores inválidos")

# Verificar duplicados
duplicados = df[df.duplicated()]
if len(duplicados) > 0:
    print(f"⚠️  Se encontraron {len(duplicados)} registros duplicados")
else:
    print("✅ No se encontraron registros duplicados")

# 9. Análisis temporal
print_subsection("9. ANÁLISIS TEMPORAL")

# Convertir fecha a datetime si no lo está
df['FECHA'] = pd.to_datetime(df['FECHA'])

# Media de ventas por mes
print("📅 Media de valor de ventas por mes:")
ventas_por_mes = df.groupby(df['FECHA'].dt.month)['VALOR_VENTA'].mean()
meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun',
         'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
for mes_num, valor in ventas_por_mes.items():
    mes_nombre = meses[mes_num - 1]
    print(f"  • {mes_nombre}: ${valor:,.2f}")

# Mes con más ventas cerradas
ventas_cerradas_por_mes = df[df['ESTADO'] == 'Cerrado'].groupby(df['FECHA'].dt.month)['VALOR_VENTA'].sum()
if len(ventas_cerradas_por_mes) > 0:
    mes_mas_ventas = ventas_cerradas_por_mes.idxmax()
    valor_mes_mas_ventas = ventas_cerradas_por_mes.iloc[ventas_cerradas_por_mes.argmax()]
    print(f"\n🏆 Mes con más ventas cerradas: {meses[mes_mas_ventas - 1]} (${valor_mes_mas_ventas:,.2f})")

# Ventas por trimestre
print(f"\n📊 Ventas por trimestre del año:")
ventas_por_trimestre = df.groupby(df['FECHA'].dt.to_period('Q'))['VALOR_VENTA'].count()
for trimestre, cantidad in ventas_por_trimestre.items():
    print(f"  • {trimestre}: {cantidad:,} ventas")

# 10. Análisis avanzado de productos
print_subsection("10. ANÁLISIS AVANZADO DE PRODUCTOS")

# Productos vendidos en más de 3 ciudades
productos_mas_3_ciudades = df.groupby('PRODUCTO')['CIUDAD'].nunique()
productos_mas_3_ciudades = productos_mas_3_ciudades[productos_mas_3_ciudades > 3]
if len(productos_mas_3_ciudades) > 0:
    print(f"🌍 Productos vendidos en más de 3 ciudades ({len(productos_mas_3_ciudades)} productos):")
    for producto, num_ciudades in productos_mas_3_ciudades.sort_values(ascending=False).items():
        print(f"  • {producto}: {num_ciudades} ciudades")
else:
    print("📍 No hay productos vendidos en más de 3 ciudades")

# 11. Limpieza de datos y análisis con datos limpios
print_subsection("11. ANÁLISIS CON DATOS LIMPIOS")

# Eliminar filas con valores nulos en columnas clave
df_cleaned = df.dropna(subset=['CLIENTE', 'PRODUCTO', 'VALOR_VENTA'])
registros_eliminados = len(df) - len(df_cleaned)
print(f"🧹 Registros eliminados por valores nulos: {registros_eliminados}")
print(f"📊 Registros después de limpieza: {len(df_cleaned):,}")

# Crear columna de utilidad
df_cleaned['UTILIDAD'] = df_cleaned['VALOR_VENTA'] * 0.95
producto_mayor_utilidad = df_cleaned.groupby('PRODUCTO')['UTILIDAD'].sum().idxmax()
max_utilidad = df_cleaned.groupby('PRODUCTO')['UTILIDAD'].sum().max()
print(f"\n💰 Producto con mayor utilidad total: {producto_mayor_utilidad} (${max_utilidad:,.2f})")

# 12. Análisis detallado por categorías
print_subsection("12. ANÁLISIS POR CATEGORÍAS")

# Promedio de comisión por vendedor
print("👨‍💼 Promedio de comisión por vendedor (Top 10):")
comision_por_vendedor = df_cleaned.groupby('VENDEDOR')['COMISION'].mean().sort_values(ascending=False)
for i, (vendedor, comision) in enumerate(comision_por_vendedor.head(10).items(), 1):
    print(f"  {i:2d}. {vendedor}: ${comision:.2f}")

# Ventas por estado y ciudad (resumen)
print(f"\n🏢 Número de ventas por estado y ciudad (Top 10 combinaciones):")
ventas_estado_ciudad = df_cleaned.groupby(['ESTADO', 'CIUDAD']).size().sort_values(ascending=False)
for i, ((estado, ciudad), cantidad) in enumerate(ventas_estado_ciudad.head(10).items(), 1):
    print(f"  {i:2d}. {estado} - {ciudad}: {cantidad} ventas")

# Categoría con mayor valor de ventas
if 'CATEGORIA' in df_cleaned.columns:
    categoria_mayor_ventas = df_cleaned.groupby('CATEGORIA')['VALOR_VENTA'].sum().idxmax()
    valor_categoria = df_cleaned.groupby('CATEGORIA')['VALOR_VENTA'].sum().max()
    print(f"\n🎯 Categoría con mayor valor de ventas: {categoria_mayor_ventas} (${valor_categoria:,.2f})")

# 13. Resumen ejecutivo
print_separator("RESUMEN EJECUTIVO")
print(f"📊 Total de registros analizados: {len(df):,}")
print(f"💰 Valor total de ventas: ${df['VALOR_VENTA'].sum():,.2f}")
print(f"🏆 Mejor ciudad: {ventas_por_ciudad.idxmax()} (${ventas_por_ciudad.iloc[0]:,.2f})")
if len(ventas_cerradas) > 0:
    print(f"👨‍💼 Mejor vendedor: {mejor_vendedor} ({ventas_mejor_vendedor} ventas cerradas)")
print(f"🛍️  Producto más vendido: {top_productos.idxmax()} ({top_productos.iloc[0]} ventas)")
print(f"✅ Tasa de ventas cerradas: {(len(ventas_cerradas)/len(df)*100):.1f}%")

print_separator()
print("🎉 Análisis completado exitosamente!")
print("📝 Reporte generado el:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))