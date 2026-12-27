import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load heating and cooling data
data = pd.read_csv("vo2_data.csv")
t_h, r_h = data["Temp_H"], data["Res_H"]
t_c, r_c = data["Temp_C"], data["Res_C"]

# 2. Find transition temperatures using d(log10 R)/dT
grad_h = np.gradient(np.log10(r_h), t_h)
grad_c = np.gradient(np.log10(r_c), t_c)

t_mit_h = t_h[np.argmin(grad_h)]   # Steepest drop during heating
t_mit_c = t_c[np.argmin(grad_c)]   # Steepest rise during cooling (since Temp_C goes 90 -> 30)

# 3. Calculate Hysteresis Width (Delta T) and Contrast Ratio (Delta R / R)
delta_t = abs(t_mit_h - t_mit_c)
r_max, r_min = r_h.max(), r_h.min()
contrast_ratio = (r_max - r_min) / r_min

print(f"Heating T_MIT: {t_mit_h} °C | Cooling T_MIT: {t_mit_c} °C")
print(f"Hysteresis Width (Delta T): {delta_t} °C")
print(f"Resistance Contrast Ratio (Delta R / R): {contrast_ratio:.1f}")

# 4. Plot the full hysteresis loop
plt.plot(t_h, r_h, marker="o", color="crimson", label=f"Heating (T_MIT = {t_mit_h}°C)")
plt.plot(t_c, r_c, marker="s", color="royalblue", label=f"Cooling (T_MIT = {t_mit_c}°C)")
plt.yscale("log")
plt.xlabel("Temperature (°C)")
plt.ylabel("Resistance (Ohms)")
plt.title(f"VO2 Hysteresis Loop (ΔT = {delta_t}°C, ΔR/R = {contrast_ratio:.0f})")
plt.legend()
plt.grid(True)
plt.savefig("vo2_hysteresis.png", dpi=300)
plt.show()