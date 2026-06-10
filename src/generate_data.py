

import pandas as pd
import numpy as np
from pathlib import Path


# SEED 

np.random.seed(42)

# CANTIDAD DE REGISTROS

rows = 2000

# CREACION DE DATASET

df = pd.DataFrame({
    
    
    "Date" : pd.date_range(
        start = "2025-01-01",
        periods = rows,
        freq = "h"
    ),
    
    "Machine" : np.random.choice(
        ["M01", "M02", "M03", "M04"],
        rows
    ),
    "Planned_Time": np.random.randint(
        420,
        480,
        rows
    ),
    
    "Downtime": np.random.randint(
        0,
        60,
        rows
    ),
    
    "Units_Produced": np.random.randint(
        300,
        500,
        rows
    ),
    
    "Defects": np.random.randint(
        0,
        15,
        rows
    ),
    
    "Diameter": np.random.normal(
        5.00,
        0.03,
        rows
    ),
    "Defect_Type": np.random.choice(
    [
        "Scratch",
        "Diameter Out",
        "Crack",
        "Contamination",
        "Assembly Error"
    ],
    rows
    )
})

df["Good_Units"] = (
    df["Units_Produced"] -
    df["Defects"]
)

# UNIDADES BUENAS 

project_root = Path(__file__).resolve().parent.parent

csv_path = project_root / "data" / "production_data.csv"

df.to_csv(
    csv_path,
    index = False
)

print("Dataset generado correctamente ")
print(df.head())