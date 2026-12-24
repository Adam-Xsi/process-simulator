# Process Simulator

A Python model of semiconductor etching and deposition. Shows how temperature, pressure, time, and gas flow affect etch rate and deposited layer thickness.

## What it does

- Etch rate via Arrhenius-type equation
- Deposition thickness from the same inputs
- SI terminal for command-line parameter input
- Interactive Streamlit web interface with sliders
- Temperature optimizer for target thickness
- Output in nanometers per second and nanometers

## Parameters

- Temperature — Kelvin
- Pressure — Pascals
- Time — seconds
- Gas flow — sccm

## Run

```bash
git clone https://github.com/Adam-Xsi/process-simulator.git
cd process-simulator
pip3 install -r requirements.txt
python3 simulation.py

```markdown
## SI Terminal

```bash
python3 si_terminal.py

```markdown
## Web interface

```bash
streamlit run app.py

```markdown
## Optimizer

```bash
python3 optimize.py

## Example output

![Etch rate plot](https://raw.githubusercontent.com/Adam-Xsi/process-simulator/main/Figure_1.png)

Etch rate: 0.0003 nm/s
Deposited thickness: 0.00 nm

## Limitations

Simplified single-step model. Real fab processes use multi-step recipes, plasma chemistry, and chamber geometry. This is a baseline for exploring parameter sensitivity.

## Next steps

- scipy optimizer for target thickness
- Streamlit web interface
