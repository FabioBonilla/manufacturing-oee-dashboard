# Manufacturing OEE & SPC Dashboard

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Manufacturing](https://img.shields.io/badge/Manufacturing-Analytics-green)
![OEE](https://img.shields.io/badge/OEE-SPC-orange)

## Overview

The Manufacturing OEE & SPC Dashboard is an interactive analytics application designed to monitor manufacturing performance through Overall Equipment Effectiveness (OEE) and Statistical Process Control (SPC) metrics.

The dashboard enables engineers, supervisors, and operations teams to track equipment efficiency, process stability, production quality, and manufacturing KPIs in real time.

---

## Features

### Overall Equipment Effectiveness (OEE)

- Availability calculation
- Performance calculation
- Quality calculation
- OEE visualization and monitoring
- OEE trend analysis

### Statistical Process Control (SPC)

- X-Bar Control Charts
- Process Stability Monitoring
- Process Capability Analysis
- Cp and Cpk calculations
- Out-of-Control Point Detection

### Quality Analysis

- Defect Analysis
- Pareto Chart Visualization
- Defect Category Distribution
- Scrap Monitoring

### Production Monitoring

- Production Volume Tracking
- Downtime Analysis
- Yield Monitoring
- KPI Performance Dashboard

### Reporting

- Automated KPI calculations
- Excel export functionality
- Interactive visualizations
- Production trend analysis

---

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- OpenPyXL

---

## Project Structure

```text
manufacturing-oee-dashboard/
│
├── app.py
├── requirements.txt
├── data/
│   └── manufacturing_data.xlsx
├── exports/
│   └── reports.xlsx
├── assets/
│   └── dashboard_images/
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/FabioBonilla/manufacturing-oee-dashboard.git
```

Navigate to the project folder:

```bash
cd manufacturing-oee-dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

The dashboard will open in your default web browser.

---

## Key Performance Indicators

### OEE Formula

```text
OEE = Availability × Performance × Quality
```

### Availability

```text
Availability = Run Time / Planned Production Time
```

### Performance

```text
Performance = Actual Output / Theoretical Output
```

### Quality

```text
Quality = Good Units / Total Units Produced
```

---

## Dashboard Screens

### OEE Dashboard

- Availability KPI
- Performance KPI
- Quality KPI
- OEE KPI
- Production Trends

### SPC Dashboard

- Control Charts
- Cp Analysis
- Cpk Analysis
- Process Stability Indicators

### Quality Dashboard

- Pareto Analysis
- Defect Breakdown
- Scrap Analysis
- Yield Monitoring

---

## Business Value

This project demonstrates how manufacturing data can be transformed into actionable insights by:

- Monitoring equipment effectiveness
- Identifying process variability
- Reducing production losses
- Supporting continuous improvement initiatives
- Improving manufacturing decision-making
- Enhancing operational visibility

---

## Future Improvements

- Real-time database integration
- Machine-level drill-down analysis
- Predictive maintenance models
- Automated alert notifications
- Advanced SPC analytics
- Cloud deployment

---

## Author

**Jose Fabio Bonilla Carmona**

Bachelor's Degree in Computer Engineering

Data Analytics | Manufacturing Analytics | Process Improvement

GitHub: https://github.com/FabioBonilla
