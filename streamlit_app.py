import streamlit as st

APP_NAME = "SMART CIRCUIT SIMULATOR PRO"
APP_VERSION = "v6.3 Web Demo"

st.set_page_config(
    page_title=APP_NAME,
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
.stApp {
    background: linear-gradient(180deg, #111827 0%, #0f172a 100%);
    color: #f8fafc;
}
.block-container {
    padding-top: 1.5rem;
    max-width: 1250px;
}
.card {
    background: #172033;
    border: 1px solid rgba(148, 163, 184, .25);
    border-radius: 10px;
    padding: 18px;
    margin-bottom: 14px;
}
.title {
    color: #2dd4bf;
    font-weight: 800;
    text-transform: uppercase;
    font-size: .9rem;
}
.note {
    color: #a7b5c8;
}
.circuit {
    font-size: 1.25rem;
    line-height: 1.8;
}
.small {
    color: #94a3b8;
    font-size: .92rem;
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    f"""
<div class="card">
    <div class="title">{APP_VERSION}</div>
    <h1>⚡ {APP_NAME}</h1>
    <p class="note">
        Online demo version for university mini project presentation.
        The full desktop version is built with Python Tkinter, while this version
        shows the main project idea online using Streamlit.
    </p>
</div>
""",
    unsafe_allow_html=True,
)

st.sidebar.header("Circuit Setup")

preset = st.sidebar.selectbox(
    "Choose circuit",
    [
        "Basic DC Resistor Circuit",
        "LED Indicator Circuit",
        "Switch Controlled Load",
    ],
)

voltage = st.sidebar.number_input(
    "Voltage (V)",
    min_value=0.0,
    value=12.0,
    step=1.0,
)

resistance = st.sidebar.number_input(
    "Resistance (Ω)",
    min_value=0.0,
    value=1000.0,
    step=100.0,
)

led_voltage = 0.0
if preset == "LED Indicator Circuit":
    led_voltage = st.sidebar.number_input(
        "LED Voltage Drop (V)",
        min_value=0.0,
        value=2.0,
        step=0.1,
    )

switch_closed = True
if preset == "Switch Controlled Load":
    switch_closed = st.sidebar.toggle("Switch Closed", value=True)

left, right = st.columns([1.2, 0.8])

with left:
    st.subheader("Circuit Board")

    if preset == "Basic DC Resistor Circuit":
        circuit_title = "🔋 Battery → 🟧 Resistor → ⏚ Ground"
        circuit_note = "A simple DC circuit using Ohm's Law."
    elif preset == "LED Indicator Circuit":
        circuit_title = "🔋 Battery → 🟧 Resistor → 💡 LED → ⏚ Ground"
        circuit_note = "A basic LED circuit with a current-limiting resistor."
    else:
        state = "Closed" if switch_closed else "Open"
        circuit_title = f"🔋 Battery → 🔘 Switch ({state}) → 🟧 Resistor → ⏚ Ground"
        circuit_note = "A load controlled by an ON/OFF switch."

    st.markdown(
        f"""
<div class="card">
    <div class="circuit">{circuit_title}</div>
    <p class="note">{circuit_note}</p>
</div>
""",
        unsafe_allow_html=True,
    )

with right:
    st.subheader("Project Information")
    st.info(
        """
Desktop Version:
- Python Tkinter UI
- Component system
- Wire management
- Node detection
- Matrix/KCL solver
- Simulation engine

Web Version:
- Streamlit online demo
- Shareable link
- Presentation-ready interface
"""
    )

st.divider()
st.subheader("Simulation")

if st.button("Run Simulation", type="primary", use_container_width=True):
    if not switch_closed:
        st.error("Circuit is open. No current flows.")
        current = 0.0
        power = 0.0
        effective_voltage = 0.0
    elif resistance <= 0:
        st.error("Resistance must be greater than zero.")
        current = None
        power = None
        effective_voltage = None
    else:
        effective_voltage = voltage - led_voltage

        if effective_voltage <= 0:
            current = 0.0
            power = 0.0
        else:
            current = effective_voltage / resistance
            power = effective_voltage * current

        st.success("Simulation completed successfully.")

    if current is not None:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Source Voltage", f"{voltage:.2f} V")
        col2.metric("Resistance", f"{resistance:.2f} Ω")
        col3.metric("Current", f"{current:.6f} A")
        col4.metric("Power", f"{power:.6f} W")

        st.subheader("Engineering Explanation")

        if preset == "LED Indicator Circuit":
            st.write(
                f"""
The LED voltage drop is subtracted from the source voltage.

Effective Voltage = Source Voltage - LED Voltage Drop

Effective Voltage = {voltage:.2f} - {led_voltage:.2f} = {effective_voltage:.2f} V
"""
            )
        elif preset == "Switch Controlled Load":
            st.write(
                f"""
The switch state controls whether current can flow.

Switch State = {"Closed" if switch_closed else "Open"}
"""
            )

        st.write(
            f"""
Using Ohm's Law:

Current = Voltage / Resistance

Current = {effective_voltage:.2f} / {resistance:.2f}

Current = {current:.6f} A

Power = Voltage × Current

Power = {effective_voltage:.2f} × {current:.6f}

Power = {power:.6f} W
"""
        )

else:
    st.markdown(
        """
<div class="card">
    <p class="note">
        Choose a circuit from the sidebar, adjust the values, then run the simulation.
    </p>
</div>
""",
        unsafe_allow_html=True,
    )

st.divider()
st.subheader("Future Roadmap")

st.markdown(
    """
<div class="card">
<ul>
<li><b>v7.0</b> → Professional web interface and improved circuit layout</li>
<li><b>v8.0</b> → More components: capacitor, diode, transistor, AC source</li>
<li><b>v10.0</b> → Cloud saving and project export/import</li>
<li><b>v12.0</b> → AI circuit error detection</li>
<li><b>v14.0</b> → Full professional online circuit simulator platform</li>
</ul>
</div>
""",
    unsafe_allow_html=True,
)

st.subheader("Presentation Note")
st.write(
    """
This online demo represents SMART CIRCUIT SIMULATOR PRO v6.3.
The full desktop source code is available in the GitHub repository,
while this Streamlit version is used as an online presentation demo.
"""
)
