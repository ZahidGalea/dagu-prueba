#!/usr/bin/env python3
"""
Ejemplo de script ETL para demostrar funcionalidad
"""

import pandas as pd
import json
from datetime import datetime
import os

def extract_data():
    """Simular extracción de datos"""
    print("🔄 Extrayendo datos...")

    # Datos de ejemplo
    data = {
        'id': [1, 2, 3, 4, 5],
        'nombre': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
        'edad': [25, 30, 35, 28, 32],
        'ciudad': ['Madrid', 'Barcelona', 'Valencia', 'Sevilla', 'Bilbao'],
        'timestamp': [datetime.now().isoformat() for _ in range(5)]
    }

    return pd.DataFrame(data)

def transform_data(df):
    """Transformar datos"""
    print("⚙️  Transformando datos...")

    # Agregar columna calculada
    df['categoria_edad'] = df['edad'].apply(
        lambda x: 'Joven' if x < 30 else 'Adulto'
    )

    # Filtrar datos
    df_filtered = df[df['edad'] >= 25]

    return df_filtered

def load_data(df, output_path="/data"):
    """Cargar datos procesados"""
    print("💾 Cargando datos...")

    # Crear directorio si no existe
    os.makedirs(output_path, exist_ok=True)

    # Guardar como CSV
    csv_path = f"{output_path}/datos_procesados.csv"
    df.to_csv(csv_path, index=False)
    print(f"✅ Datos guardados en: {csv_path}")

    # Guardar como JSON
    json_path = f"{output_path}/datos_procesados.json"
    df.to_json(json_path, orient='records', indent=2)
    print(f"✅ Datos guardados en: {json_path}")

    return csv_path, json_path

def main():
    """Función principal del ETL"""
    print("🚀 Iniciando proceso ETL...")
    print("-" * 40)

    try:
        # Extract
        raw_data = extract_data()
        print(f"📊 Datos extraídos: {len(raw_data)} registros")

        # Transform
        processed_data = transform_data(raw_data)
        print(f"🔧 Datos transformados: {len(processed_data)} registros")

        # Load
        csv_file, json_file = load_data(processed_data)

        print("-" * 40)
        print("✨ Proceso ETL completado exitosamente!")
        print(f"📁 Archivos generados:")
        print(f"   - {csv_file}")
        print(f"   - {json_file}")

        # Mostrar muestra de los datos
        print("\n📋 Muestra de datos procesados:")
        print(processed_data.head())

    except Exception as e:
        print(f"❌ Error en el proceso ETL: {e}")
        raise

if __name__ == "__main__":
    main()