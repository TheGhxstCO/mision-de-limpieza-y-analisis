import pandas as pd
import numpy as np


def crear_dataframe_ventas() -> pd.DataFrame:
    datos_ventas = {
        "id_venta": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
        "sucursal": [
            "Norte", "Sur", "Centro", "Norte", "Sur", "Centro", "Norte", "Sur",
            "Centro", "Norte", "Sur", "Centro", "Norte", "Sur", "Centro"
        ],
        "producto": [
            "Laptop", "Mouse", "Teclado", "Laptop", "Monitor", "Teclado", "Mouse",
            "Laptop", "Monitor", "Teclado", "Monitor", "Laptop", "Monitor", "Monitor", "Teclado"
        ],
        "cantidad": [2, np.nan, 5, 1, 2, 4, np.nan, 2, 5, 3, np.nan, 4, 1, 2, 1],
        "precio_base": [
            "1200.50", "25.00", "45.00", "1200.50", "250.00", "45.00", "25.00",
            "250.00", "1200.50", "25.00", "250.00", "1200.50", "25.00", "250.00", "45.00"
        ],
        "categoria": [
            "Computación", "Accesorios", "Accesorios", "Computación", "Periféricos", "Accesorios",
            "Accesorios", "Periféricos", "Computación", "Accesorios", "Accesorios", "Periféricos",
            "Computación", "Accesorios", "Accesorios"
        ],
        "columna_basura": ["x", "y", "z", "x", "y", "z", "x", "y", "z", "x", "y", "z", "x", "y", "x"],
    }

    df_ventas = pd.DataFrame(datos_ventas)
    return df_ventas


def reto_1_mantenimiento_y_orden(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop(columns=["columna_basura"])
    df = df.rename(columns={"precio_base": "precio_unitario"})
    df = df.sort_values(by="id_venta", ascending=False).reset_index(drop=True)
    return df


def reto_2_sondeo_de_datos(df: pd.DataFrame) -> dict:
    resultados = {
        "sucursales_unicas": df["sucursal"].unique(),
        "productos_distintos": df["producto"].nunique(),
        "frecuencias_producto": df["producto"].value_counts()
    }
    return resultados


def reto_3_limpieza_profunda(df: pd.DataFrame) -> pd.DataFrame:
    df["cantidad"] = df["cantidad"].fillna(1)
    df["precio_unitario"] = df["precio_unitario"].astype(float)
    df["sucursal"] = df["sucursal"].astype("category")
    return df


def reto_4_filtrado_inteligente(df: pd.DataFrame) -> dict:
    ventas_fuertes = df[df["precio_unitario"] > 150.0].reset_index(drop=True)
    ventas_norte_mayor2 = df[(df["sucursal"] == "Norte") & (df["cantidad"] >= 2)].reset_index(drop=True)
    return {
        "ventas_fuertes": ventas_fuertes,
        "ventas_norte_mayor2": ventas_norte_mayor2
    }


def reto_5_inteligencia_de_datos(df: pd.DataFrame) -> dict:
    df = df.copy()
    df["total_venta"] = df["cantidad"] * df["precio_unitario"]

    df_resumen = df.groupby("sucursal").agg(
        total_ventas=("total_venta", "sum"),
        promedio_precio=("precio_unitario", "mean")
    ).reset_index()

    df_presupuestos = pd.DataFrame({
        "categoria": ["Computación", "Accesorios", "Periféricos"],
        "presupuesto_marketing": [5000, 1500, 2000]
    })

    df_ventas_integrado = df.merge(df_presupuestos, how="left", on="categoria")

    return {
        "df_ventas": df,
        "df_resumen": df_resumen,
        "df_presupuestos": df_presupuestos,
        "df_ventas_integrado": df_ventas_integrado
    }


def imprimir_resultados():
    df_ventas = crear_dataframe_ventas()
    df_ventas = reto_1_mantenimiento_y_orden(df_ventas)

    print("=== RETO 1: Mantenimiento y Orden ===")
    print(df_ventas)
    print()

    resultados_sondeo = reto_2_sondeo_de_datos(df_ventas)
    print("=== RETO 2: Sondeo de Datos ===")
    print("Sucursales únicas:", resultados_sondeo["sucursales_unicas"])
    print("Productos distintos:", resultados_sondeo["productos_distintos"])
    print("Frecuencia de productos:\n", resultados_sondeo["frecuencias_producto"])
    print()

    df_ventas = reto_3_limpieza_profunda(df_ventas)
    print("=== RETO 3: Limpieza de Datos Profunda ===")
    print(df_ventas.dtypes)
    print(df_ventas)
    print()

    resultados_filtros = reto_4_filtrado_inteligente(df_ventas)
    print("=== RETO 4: Filtrado Inteligente ===")
    print("Ventas con precio_unitario > 150:")
    print(resultados_filtros["ventas_fuertes"])
    print()
    print("Ventas en Norte con cantidad >= 2:")
    print(resultados_filtros["ventas_norte_mayor2"])
    print()

    resultados_inteligencia = reto_5_inteligencia_de_datos(df_ventas)
    print("=== RETO 5: Inteligencia de Datos ===")
    print("Resumen por sucursal:")
    print(resultados_inteligencia["df_resumen"])
    print()
    print("DataFrame de presupuestos:")
    print(resultados_inteligencia["df_presupuestos"])
    print()
    print("Ventas integradas con presupuesto marketing:")
    print(resultados_inteligencia["df_ventas_integrado"])


if __name__ == "__main__":
    imprimir_resultados()
