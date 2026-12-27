# Materials Characterization & Device Data Analyzer

An automated Python data-processing pipeline for analyzing X-ray diffraction (XRD) patterns, VO₂ metal–insulator transition (MIT) hysteresis loops, and triboelectric nanogenerator (TENG) electrical outputs.

---

## 1. XRD Peak & Crystallite Size Analyzer (`xrd_analyzer.py`)
* **Input:** 2θ vs. Intensity diffraction data (`xrd_data.csv`).
* **Method:** Applies Savitzky–Golay noise smoothing (`scipy.signal.savgol_filter`), automated peak detection (`find_peaks`), and Gaussian curve fitting (`curve_fit`) to extract exact peak positions and Full Width at Half Maximum (FWHM, β).
* **Calculated Metrics:** Interplanar spacing (*d*) via **Bragg's Law** (`nλ = 2d sinθ`) and crystallite size (*D*) via the **Scherrer Equation** (`D = Kλ / (β cosθ)`).

![XRD Peak Fit](xrd_plot.png)

---

## 2. VO₂ Resistance–Temperature Hysteresis Analyzer (`vo2_analyzer.py`)
* **Input:** Heating and cooling resistance vs. temperature curves across the 30 °C–90 °C transition (`vo2_data.csv`).
* **Method:** Computes the numerical derivative `d(log₁₀R) / dT` to pinpoint exact phase-transition temperatures during heating (`T_MIT,h`) and cooling (`T_MIT,c`).
* **Calculated Metrics:** Thermal hysteresis width (`ΔT = |T_MIT,h - T_MIT,c|`) and resistance contrast ratio (`ΔR / R`).

![VO2 Hysteresis Loop](vo2_hysteresis.png)

---

## 3. TENG / Photodetector Signal Processor (`teng_processor.py`)
* **Input:** Time-series open-circuit voltage oscilloscope data (`teng_data.csv`).
* **Method:** Removes baseline DC offset and isolates individual periodic pulses for numerical integration (`scipy.integrate.trapezoid`).
* **Calculated Metrics:** Peak-to-peak voltage (`V_pp`), RMS voltage (`V_rms`), average power across a 1 MΩ load (`P = V_rms² / R_L`), and transferred charge per half-cycle (`ΔQ`).

![TENG Signal Analysis](teng_plot.png)

---

## How to Run Locally
```bash
pip install numpy pandas scipy matplotlib
python xrd_analyzer.py
python vo2_analyzer.py
python teng_processor.py
```
