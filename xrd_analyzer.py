import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter, find_peaks
from scipy.optimize import curve_fit

# 1. Load XRD data
data = pd.read_csv("xrd_data.csv")
two_theta = data["TwoTheta"].values
intensity = data["Intensity"].values

# 2. Smooth experimental noise
smooth_int = savgol_filter(intensity, window_length=5, polyorder=2)

# 3. Define Gaussian peak function & fit the strongest peak
def gaussian(x, amp, center, sigma, offset):
    return amp * np.exp(-((x - center) ** 2) / (2 * sigma ** 2)) + offset

peaks, _ = find_peaks(smooth_int, prominence=200)
peak_idx = peaks[0]
p0 = [smooth_int[peak_idx] - min(smooth_int), two_theta[peak_idx], 0.3, min(smooth_int)]
params, _ = curve_fit(gaussian, two_theta, intensity, p0=p0)
amp, center_2theta, sigma, offset = params

# 4. Calculate FWHM (beta), d-spacing (Bragg's Law), and Crystallite Size (Scherrer)
wavelength = 1.5406  # Cu K-alpha in Angstroms
fwhm_deg = 2.3548 * abs(sigma)
fwhm_rad = np.radians(fwhm_deg)
theta_rad = np.radians(center_2theta / 2)

d_spacing = wavelength / (2 * np.sin(theta_rad))
crystallite_size_nm = (0.9 * wavelength) / (fwhm_rad * np.cos(theta_rad)) / 10

print(f"Peak Position (2θ): {center_2theta:.2f}° | FWHM (β): {fwhm_deg:.3f}°")
print(f"Interplanar Spacing (d): {d_spacing:.3f} Å")
print(f"Crystallite Size (D): {crystallite_size_nm:.1f} nm")

# 5. Plot raw data vs Gaussian fit
x_fine = np.linspace(two_theta.min(), two_theta.max(), 300)
plt.scatter(two_theta, intensity, color="gray", label="Raw XRD Data")
plt.plot(x_fine, gaussian(x_fine, *params), color="darkgreen", linewidth=2,
         label=f"Gaussian Fit (2θ={center_2theta:.2f}°, D={crystallite_size_nm:.1f} nm)")
plt.xlabel("2θ (degrees)")
plt.ylabel("Intensity (a.u.)")
plt.title(f"VO2 (011) XRD Peak Analysis (d = {d_spacing:.3f} Å)")
plt.legend()
plt.grid(True)
plt.savefig("xrd_plot.png", dpi=300)
plt.show()
