import streamlit as st
import simulation

st.title("Process Simulator")
st.write("Interactive semiconductor etch and deposition model")

temperature = st.slider("Temperature (K)", 300, 800, 673)
pressure = st.slider("Pressure (Pa)", 10, 200, 50)
time = st.slider("Time (s)", 10, 300, 60)
gas_flow = st.slider("Gas flow (sccm)", 10, 300, 100)

etch = simulation.etch_rate(temperature, pressure, time, gas_flow)
dep = simulation.deposition_thickness(temperature, pressure, time, gas_flow)

col1, col2 = st.columns(2)
col1.metric("Etch rate", f"{etch:.4f} nm/s")
col2.metric("Deposited thickness", f"{dep:.2f} nm")

temps = list(range(300, 801, 50))
rates = [simulation.etch_rate(t, pressure, time, gas_flow) for t in temps]
st.line_chart(dict(zip(temps, rates)))
