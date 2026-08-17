# 💧 Fluid Flow Calculator

## Project Description

The Fluid Flow Calculator is an interactive engineering application developed using Python and Streamlit to analyse fluid flow through circular pipes. The application allows users to select a fluid and enter pipe diameter, pipe length, flow rate and pipe roughness. It calculates important fluid-flow parameters including average velocity, Reynolds number, flow regime, Darcy friction factor, pressure drop and head loss. The application also provides a results table using Pandas and an interactive pressure-drop-versus-flow-rate graph using Plotly. The project was developed using AI-assisted (vibe) coding and is intended as a practical engineering computation tool.

## Features

- Select from Water, Air and Crude Oil
- Calculate fluid velocity
- Calculate Reynolds number
- Identify flow regime
- Calculate Darcy friction factor
- Calculate pressure drop
- Calculate head loss
- Interactive pressure-drop chart
- Pandas results table
- Input validation and error handling
- Simple engineering-focused interface

## Engineering Equations

### Flow Velocity

\[
V = \frac{Q}{A}
\]

where:

- \(V\) = average velocity (m/s)
- \(Q\) = volumetric flow rate (m³/s)
- \(A\) = pipe cross-sectional area (m²)

### Reynolds Number

\[
Re = \frac{\rho VD}{\mu}
\]

where:

- \(\rho\) = fluid density (kg/m³)
- \(V\) = velocity (m/s)
- \(D\) = pipe diameter (m)
- \(\mu\) = dynamic viscosity (Pa·s)

### Darcy-Weisbach Pressure Drop

\[
\Delta P =
f\frac{L}{D}\frac{\rho V^2}{2}
\]

where:

- \(f\) = Darcy friction factor
- \(L\) = pipe length (m)
- \(D\) = pipe diameter (m)
- \(\rho\) = fluid density (kg/m³)
- \(V\) = velocity (m/s)

### Head Loss

\[
h_f = \frac{\Delta P}{\rho g}
\]

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- GitHub
- Streamlit Community Cloud

## AI-Assisted Development

AI tools were used during development to assist with application structure, Python programming, engineering calculations, interface design and debugging.

The engineering equations, units and calculated results were manually reviewed and verified.

## How to Run Locally

Install the required packages:

```bash
pip install -r requirements.txt