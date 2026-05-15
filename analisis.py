import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Cargar un dataset de ejemplo que ya viene con Seaborn
print("Cargando datos de pingüinos...")
df = sns.load_dataset("penguins")

# 2. Mostrar las primeras filas en la terminal
print("\nPrimeras 5 filas del conjunto de datos:")
print(df.head())

# 3. Crear una gráfica sencilla para probar la visualización
print("\nGenerando gráfica de prueba...")
sns.scatterplot(data=df, x="flipper_length_mm", y="body_mass_g", hue="species")

plt.title("Relación: Largo de aleta vs Masa corporal")
plt.show()