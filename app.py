
import streamlit as st 
import pandas as pd
from pathlib import Path
import plotly.express as px 

# CONFIGURACION

st.set_page_config(
    page_title="Manufacturing OEE Dashboard",
    layout="wide"
)

st.title("Manufacturing OEE Dashboard")


# CARGA DE DATOS 

project_root = Path(__file__).resolve().parent

csv_file = project_root / "data" / "production_data.csv"

df = pd.read_csv(csv_file)

# FILTROS

df["Date"] = pd.to_datetime(df["Date"])

st.sidebar.header("Filters")

machine_filter = st.sidebar.multiselect(
    "Machine",
    options = df["Machine"].unique(),
    default = df["Machine"].unique()
)

start_date = st.sidebar.date_input(
    "Start Date",
    df["Date"].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["Date"].max()
)

df = df[
    df["Machine"].isin(machine_filter)
]

df = df[
    (df["Date"].dt.date >= start_date)
    &
    (df["Date"].dt.date <= end_date)
]


# CALCULO DE KPIs

df["Operating_Time"] = (
    df["Planned_Time"] - 
    df["Downtime"]
)

availability = (
    df["Operating_Time"].sum()
    /
    df["Planned_Time"].sum()
)

ideal_rate = 500

performance = (
    df["Units_Produced"].sum()
    /
    (ideal_rate * len(df))
)

quality = (
    df["Good_Units"].sum()
    /
    df["Units_Produced"].sum()
)

oee = (
    availability *
    performance *
    quality
) * 100


# KPI CARDS

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "OEE",
        f"{oee:.2f}%"
    )
with col2:
    st.metric(
        "Availability",
        f"{availability*100:.2f}%"
    )    
with col3:
    st.metric(
        "Performance",
        f"{performance*100:.2f}%"
    )    
with col4:
    st.metric(
        "Quality",
        f"{quality*100:.2f}%"
    )
    
st.subheader("OEE by Machine")

machine_oee = (
    df.groupby("Machine")
    .agg({
        "Planned_Time":"sum",
        "Downtime":"sum",
        "Units_Produced":"sum",
        "Good_Units":"sum"
    })
    .reset_index()
)

machine_oee["Availability"] = (
    (machine_oee["Planned_Time"] -
     machine_oee["Downtime"])
    /
    machine_oee["Planned_Time"]
)

machine_oee["Performance"] = (
    machine_oee["Units_Produced"]
    /
    (500 * (len(df)/len(machine_oee)))
)

machine_oee["Quality"] = (
    machine_oee["Good_Units"]
    /
    machine_oee["Units_Produced"]
)

machine_oee["OEE"] = (
    machine_oee["Availability"]
    *
    machine_oee["Performance"]
    *
    machine_oee["Quality"]
) * 100

fig_oee = px.bar(
    machine_oee,
    x="Machine",
    y="OEE",
    title="OEE by Machine"
)

st.plotly_chart(
    fig_oee,
    width="stretch"
)    
# PRODUCCION POR MAQUINA

production_machine = (
    df.groupby("Machine")
    ["Units_Produced"]
    .sum()
    .reset_index()
)

fig_prod = px.bar(
    production_machine,
    x = "Machine",
    y = "Units_Produced",
    title = "Production by Machine"
)

st.plotly_chart(
    fig_prod,
    use_container_width = True
)

daily_prod = (
    df.groupby(df["Date"].dt.date)
    ["Units_Produced"]
    .sum()
    .reset_index()
)

fig_trend = px.line(
    daily_prod,
    x="Date",
    y="Units_Produced",
    title="Production Trend"
)

st.plotly_chart(
    fig_trend,
    width="stretch"
)


# DEFECTOS POR MAQUINA


machine_defects = (
    df.groupby("Machine")
    ["Defects"]
    .sum()
    .reset_index()
)

fig_defects = px.bar(
    machine_defects,
    x = "Machine",
    y = "Defects",
    title = "Defects by Machine"
)

st.plotly_chart(
    fig_defects,
    use_container_width = True
)


# PARETO DE DEFECTOS

st.subheader("Pareto Analysis")

pareto = (
    df.groupby("Defect_Type")
    ["Defects"]
    .sum()
    .sort_values(ascending = False)
    .reset_index()
)

fig_pareto = px.bar(
    pareto,
    x = "Defect_Type",
    y = "Defects",
    title = "Pareto of Defects"
)

st.plotly_chart(
    fig_pareto,
    use_container_width=True
)


# SPC CONTROL CHART

mean = df["Diameter"].mean()
std = df["Diameter"].std()


ucl = mean + (3 * std)
lcl = mean - (3 * std)

fig_spc = px.line(
    df.head(200),
    y = "Diameter",
    title = "SPC Control Chart"
)

USL = 5.10
LSL = 4.90
fig_spc.add_hline(y=ucl)
fig_spc.add_hline(y=mean)
fig_spc.add_hline(y=lcl)

fig_spc.add_hline(y=USL)
fig_spc.add_hline(y=LSL)


st.plotly_chart(
    fig_spc,
    use_container_width = True
)

# PROCESS CAPABILITY

cp = (
    USL - LSL
) / (
    6 * std
)

cpk = min(
    (USL - mean)/(3 * std),
    (mean - LSL)/(3 * std)
)
if oee < 60:
    st.error(
        "Critical OEE Level"
    )

elif oee < 75:
    st.warning(
        "OEE Below Target"
    )

else:
    st.success(
        "OEE On Target"
    )
    
st.subheader("Process Capability")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Cp",
        f"{cp:.2f}"
    )

with col2:
    st.metric(
        "Cpk",
        f"{cpk:.2f}"
    )    

# PROCESS STATUS

if cpk >= 1.33:
    st.success(
        "Process is capable"
    )

elif cpk >= 1.00:
    st.warning(
        "Process requires monitoring"
    )

else:
    st.error(
        "Process not capable"
    )    

st.subheader("Export Data")

buffer = BytesIO()

with pd.ExcelWriter(
    buffer,
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        index=False
    )

st.download_button(
    label="Download Excel Report",
    data=buffer.getvalue(),
    file_name="manufacturing_report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

    