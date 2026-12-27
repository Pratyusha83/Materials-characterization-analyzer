import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import trapezoid

# 1. Load oscilloscope voltage-time data
data = pd.read_csv("teng_data.csv")
time = data["Time_s"].values
voltage = data["Voltage_V"].values

# 2. Remove any baseline DC offset & compute V_pp and V_rms
v_clean = voltage - np.mean(voltage)
v_pp = v_clean.max() - v_clean.min()
v_rms = np.sqrt(np.mean(v_clean ** 2))

# 3. Compute RMS Power across a 1 MOhm load resistor & integrate positive current pulse for Charge (Delta Q)
load_resistance = 1e6  # 1 MOhm
power_uw = ((v_rms ** 2) / load_resistance) * 1e6  # microWatts

current_ua = (v_clean / load_resistance) * 1e6  # microAmperes
first_pulse_mask = (time <= 0.08) & (current_ua > 0)
delta_q_nc = trapezoid(current_ua[first_pulse_mask], time[first_pulse_mask]) * 1e3  # nanoCoulombs

print(f"Peak-to-Peak Voltage (V_pp): {v_pp:.2f} V | RMS Voltage (V_rms): {v_rms:.2f} V")
print(f"Average RMS Power (at 1 MΩ): {power_uw:.2f} µW")
print(f"Transferred Charge per Half-Cycle (ΔQ): {delta_q_nc:.1f} nC")

# 4. Plot voltage pulses & shade integrated charge area
plt.plot(time, v_clean, marker="o", color="darkorange", linewidth=2, label="TENG Output Voltage")
plt.fill_between(time[first_pulse_mask], v_clean[first_pulse_mask], color="gold", alpha=0.4,
                 label=f"Integrated Pulse (ΔQ = {delta_q_nc:.1f} nC)")
plt.axhline(0, color="black", linewidth=0.8, linestyle="--")
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.title(f"TENG Signal Analysis (V_pp = {v_pp:.1f} V, P_rms = {power_uw:.1f} µW)")
plt.legend()
plt.grid(True)
plt.savefig("teng_plot.png", dpi=300)
plt.show()
