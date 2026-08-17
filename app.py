"""
AI-ASSISTED DEVELOPMENT DOCUMENTATION

AI tools used:
- ChatGPT
- Streamlit documentation
- GitHub Copilot (if used)

Key prompts given to AI:
1. "Create a Streamlit fluid flow calculator for pipe flow."
2. "Add Reynolds number, Darcy friction factor and pressure-drop calculations."
3. "Add an interactive chart and Pandas results table."

Most important manual fix/verification:
- I manually verified the engineering equations, units, input validation,
  and calculated results using independent hand calculations.
"""

import math

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Fluid Flow Calculator",
    page_icon="💧",
    layout="wide"
)


# ---------------------------------------------------------
# ENGINEERING CALCULATIONS
# ---------------------------------------------------------

def calculate_velocity(flow_rate, diameter):
    """Calculate average fluid velocity."""
    area = math.pi * diameter**2 / 4
    return flow_rate / area


def calculate_reynolds(density, velocity, diameter, viscosity):
    """Calculate Reynolds number."""
    return density * velocity * diameter / viscosity


def calculate_friction_factor(reynolds, roughness, diameter):
    """
    Calculate Darcy friction factor.

    Laminar flow:
        f = 64/Re

    Turbulent flow:
        Swamee-Jain approximation
    """
    if reynolds <= 0:
        return None

    if reynolds < 2300:
        return 64 / reynolds

    relative_roughness = roughness / diameter

    friction_factor = 0.25 / (
        math.log10(
            relative_roughness / 3.7
            + 5.74 / reynolds**0.9
        )
        ** 2
    )

    return friction_factor


def calculate_pressure_drop(
    friction_factor,
    length,
    diameter,
    density,
    velocity
):
    """Calculate pressure drop using Darcy-Weisbach equation."""
    return (
        friction_factor
        * (length / diameter)
        * (density * velocity**2 / 2)
    )


def calculate_head_loss(
    pressure_drop,
    density
):
    """Calculate head loss."""
    gravity = 9.81
    return pressure_drop / (density * gravity)


# ---------------------------------------------------------
# FLUID PROPERTIES
# ---------------------------------------------------------

fluids = {
    "Water": {
        "density": 998.0,
        "viscosity": 0.001002
    },
    "Air": {
        "density": 1.225,
        "viscosity": 1.81e-5
    },
    "Crude Oil": {
        "density": 850.0,
        "viscosity": 0.05
    }
}


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

st.sidebar.header("⚙️ Input Parameters")

fluid = st.sidebar.selectbox(
    "Select Fluid",
    list(fluids.keys())
)

diameter = st.sidebar.number_input(
    "Pipe Diameter (m)",
    min_value=0.001,
    max_value=5.0,
    value=0.05,
    step=0.005
)

length = st.sidebar.number_input(
    "Pipe Length (m)",
    min_value=0.1,
    max_value=10000.0,
    value=100.0,
    step=10.0
)

flow_rate = st.sidebar.number_input(
    "Flow Rate (m³/s)",
    min_value=0.000001,
    max_value=100.0,
    value=0.0025,
    step=0.0001,
    format="%.6f"
)

roughness = st.sidebar.number_input(
    "Pipe Roughness (m)",
    min_value=0.0,
    max_value=0.01,
    value=0.000045,
    step=0.000005,
    format="%.6f"
)


# ---------------------------------------------------------
# MAIN PAGE
# ---------------------------------------------------------

st.title("💧 Fluid Flow Calculator")

st.subheader(
    "Interactive Pipe Flow Analysis Tool"
)

st.write(
    """
    This engineering application calculates important pipe-flow
    parameters using the Darcy-Weisbach approach.

    **Instructions:** Select a fluid and enter the pipe diameter,
    pipe length, flow rate and pipe roughness using the controls
    in the sidebar. The results and pressure-drop graph update
    automatically.
    """
)

st.divider()


# ---------------------------------------------------------
# ERROR HANDLING
# ---------------------------------------------------------

if diameter <= 0:
    st.warning("⚠️ Pipe diameter must be greater than zero.")
    st.stop()

if length <= 0:
    st.warning("⚠️ Pipe length must be greater than zero.")
    st.stop()

if flow_rate <= 0:
    st.warning("⚠️ Flow rate must be greater than zero.")
    st.stop()

if roughness < 0:
    st.warning("⚠️ Pipe roughness cannot be negative.")
    st.stop()


# ---------------------------------------------------------
# GET FLUID PROPERTIES
# ---------------------------------------------------------

density = fluids[fluid]["density"]
viscosity = fluids[fluid]["viscosity"]


# ---------------------------------------------------------
# CALCULATIONS
# ---------------------------------------------------------

velocity = calculate_velocity(
    flow_rate,
    diameter
)

reynolds = calculate_reynolds(
    density,
    velocity,
    diameter,
    viscosity
)

friction_factor = calculate_friction_factor(
    reynolds,
    roughness,
    diameter
)

pressure_drop = calculate_pressure_drop(
    friction_factor,
    length,
    diameter,
    density,
    velocity
)

head_loss = calculate_head_loss(
    pressure_drop,
    density
)


# ---------------------------------------------------------
# FLOW REGIME
# ---------------------------------------------------------

if reynolds < 2300:
    flow_regime = "Laminar"
elif reynolds < 4000:
    flow_regime = "Transitional"
else:
    flow_regime = "Turbulent"


# ---------------------------------------------------------
# RESULTS
# ---------------------------------------------------------

st.header("📊 Results")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Velocity",
        f"{velocity:.3f} m/s"
    )

with col2:
    st.metric(
        "Reynolds Number",
        f"{reynolds:,.0f}"
    )

with col3:
    st.metric(
        "Flow Regime",
        flow_regime
    )


col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "Friction Factor",
        f"{friction_factor:.5f}"
    )

with col5:
    st.metric(
        "Pressure Drop",
        f"{pressure_drop / 1000:.3f} kPa"
    )

with col6:
    st.metric(
        "Head Loss",
        f"{head_loss:.3f} m"
    )


# ---------------------------------------------------------
# PANDAS RESULTS TABLE
# ---------------------------------------------------------

st.subheader("Results Table")

results = pd.DataFrame({
    "Parameter": [
        "Fluid",
        "Density",
        "Dynamic Viscosity",
        "Pipe Diameter",
        "Pipe Length",
        "Flow Rate",
        "Velocity",
        "Reynolds Number",
        "Flow Regime",
        "Friction Factor",
        "Pressure Drop",
        "Head Loss"
    ],
    "Value": [
        fluid,
        f"{density:.3f}",
        f"{viscosity:.6f}",
        f"{diameter:.4f}",
        f"{length:.2f}",
        f"{flow_rate:.6f}",
        f"{velocity:.3f}",
        f"{reynolds:,.0f}",
        flow_regime,
        f"{friction_factor:.5f}",
        f"{pressure_drop / 1000:.3f}",
        f"{head_loss:.3f}"
    ],
    "Unit": [
        "-",
        "kg/m³",
        "Pa·s",
        "m",
        "m",
        "m³/s",
        "m/s",
        "-",
        "-",
        "-",
        "kPa",
        "m"
    ]
})

st.dataframe(
    results,
    use_container_width=True,
    hide_index=True
)

csv_data = results.to_csv(index=False)

st.download_button(
    label="📥 Download Results as CSV",
    data=csv_data,
    file_name="fluid_flow_results.csv",
    mime="text/csv"
)
# ---------------------------------------------------------
# ENGINEERING INTERPRETATION
# ---------------------------------------------------------

st.subheader("Engineering Interpretation")

if flow_regime == "Laminar":
    interpretation = (
        "The flow is laminar. Fluid particles move in relatively orderly "
        "layers, and viscous effects dominate the flow behavior."
    )
elif flow_regime == "Transitional":
    interpretation = (
        "The flow is transitional. The flow is between laminar and turbulent "
        "conditions, so small changes in operating conditions may affect "
        "the flow behavior."
    )
else:
    interpretation = (
        "The flow is turbulent. Mixing is significant and frictional effects "
        "are important when evaluating pressure losses and pipe-system design."
    )

st.info(interpretation)

st.write(
    f"**Pressure-drop assessment:** The calculated pressure drop is "
    f"**{pressure_drop / 1000:.3f} kPa** over the {length:.1f} m pipe. "
    "This value should be considered when evaluating pumping requirements "
    "and pipe diameter selection."
)
# ---------------------------------------------------------
# PRESSURE DROP CHART
# ---------------------------------------------------------

st.subheader("📈 Pressure Drop vs Flow Rate")

flow_rates = np.linspace(
    flow_rate * 0.1,
    flow_rate * 2.0,
    30
)

pressure_drops = []

for q in flow_rates:

    v = calculate_velocity(
        q,
        diameter
    )

    re = calculate_reynolds(
        density,
        v,
        diameter,
        viscosity
    )

    f = calculate_friction_factor(
        re,
        roughness,
        diameter
    )

    dp = calculate_pressure_drop(
        f,
        length,
        diameter,
        density,
        v
    )

    pressure_drops.append(dp / 1000)


fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=flow_rates,
        y=pressure_drops,
        mode="lines+markers",
        name="Pressure Drop"
    )
)

fig.update_layout(
    xaxis_title="Flow Rate (m³/s)",
    yaxis_title="Pressure Drop (kPa)",
    title="Pressure Drop as a Function of Flow Rate",
    template="plotly_white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.caption(
    "Fluid Flow Calculator | Engineering Computing Application"
)