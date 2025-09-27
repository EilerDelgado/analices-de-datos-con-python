# 📊 Análisis de Datos de Ventas

Un script completo en Python para el análisis exhaustivo de datos de ventas comerciales usando pandas y numpy.

## 🎯 Propósito

Este código realiza un análisis integral de un dataset de ventas simuladas, proporcionando insights detallados sobre el rendimiento comercial, patrones geográficos, productos más exitosos y métricas de vendedores.

## 🔧 Requisitos

- Python 3.x
- pandas
- numpy
- datetime

```bash
pip install pandas numpy
```

## 📁 Estructura de Datos Esperada

El script espera un archivo CSV (`ventas_simuladas.csv`) con las siguientes columnas:
- `FECHA` - Fecha de la venta
- `CLIENTE` - Nombre del cliente
- `PRODUCTO` - Producto vendido
- `VALOR_VENTA` - Valor monetario de la venta
- `COMISION` - Comisión del vendedor
- `CIUDAD` - Ciudad donde se realizó la venta
- `VENDEDOR` - Nombre del vendedor
- `ESTADO` - Estado de la venta (Abierto/Cerrado)

## 📈 Análisis Realizados

1. **Información Básica** - Dimensiones del dataset y estructura
2. **Estados de Ventas** - Distribución de ventas abiertas vs cerradas
3. **Análisis Financiero** - Valores totales, promedios y comisiones
4. **Geografía** - Rendimiento por ciudades y distribución territorial
5. **Productos** - Top productos y análisis de utilidad
6. **Vendedores** - Ranking de performance y comisiones
7. **Análisis Temporal** - Tendencias mensuales y trimestrales
8. **Validación de Datos** - Detección de inconsistencias y duplicados
9. **Limpieza de Datos** - Tratamiento de valores nulos
10. **Resumen Ejecutivo** - KPIs principales del negocio

## 🚀 Uso

```python
python analisis_ventas.py
```

## 📋 Salida

El script genera un reporte completo en consola con:
- ✅ Métricas clave de rendimiento
- 📊 Análisis estadísticos detallados  
- 🏆 Rankings de productos, vendedores y ciudades
- ⚠️ Alertas sobre inconsistencias en los datos
- 💰 Análisis financiero completo

## 🎨 Características

- **Visualización mejorada** con separadores y emojis para mejor legibilidad
- **Formateo de números** con separadores de miles y decimales
- **Validación automática** de la integridad de los datos
- **Análisis multidimensional** (temporal, geográfico, por productos)
- **Reporte ejecutivo** con KPIs principales

## 📝 Notas

Este código fue inicialmente desarrollado en PyCharm y posteriormente optimizado con IA para mejorar la visualización y comprensión de los resultados del análisis de datos.