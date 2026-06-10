
import pandas as pd 


# LECTURA DE DATOS

from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

csv_file = project_root / "data" / "production_data.csv"

df = pd.read_csv(csv_file)
import pandas as pd 


# LECTURA DE DATOS

from pathlib import Path

project_root = Path(__file__).resolve().parent.parent

csv_file = project_root / "data" / "production_data.csv"

df = pd.read_csv(csv_file)


print(df.columns.tolist())
# AVAILABILITY

df["Operating_Time"] = (
    df["Planned_Time"] - 
    df["Downtime"]
)

availabitity = (
    df["Operating_Time"].sum()
    /
    df["Planned_Time"].sum()
)


# PERFORMANCE

ideal_rate = 500

performance = (
    df["Units_Produced"].sum()
    /
    (ideal_rate * len(df))
)

# QUALITY

quality = (
    df["Good_Units"].sum()
    /
    df["Units_Produced"].sum()
)

# OEE

oee = (
    availabitity *
    performance *
    quality
) * 100


print("\n=======OEE RESULTS======")
print(f"Availability: {availabitity *100: .2f}%")
print(f"Performance: {performance *100: .2f}%")
print(f"Quality: {quality*100:.2f}%")
print(f"OEE: {oee: .2F}%")

