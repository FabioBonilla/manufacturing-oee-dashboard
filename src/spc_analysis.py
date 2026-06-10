
import pandas as pd
from pathlib import Path

# Ruta raíz del proyecto
project_root = Path(__file__).resolve().parent.parent

# Ruta del CSV
csv_file = project_root / "data" / "production_data.csv"

# Leer datos
df = pd.read_csv(csv_file)

mean = df["Diameter"].mean()
std = df["Diameter"].std()

ucl = mean + (3 * std)
lcl = mean - (3 * std)


print("\n====== SPC ANALISYS ======")
print(f"Mean: {mean:.4f}")
print(f"Std Dev: {std:.4f}")
print(f"UCL: {ucl:.4f}")
print(f"LCL: {lcl:.4f}")

