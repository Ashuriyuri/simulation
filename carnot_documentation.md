# PHYS101L – Written and Practical Laboratory Exam
## Digital Simulation: Carnot Heat Engine & Thermodynamic P-V Cycle

---

### 1. Selected Topic
**Thermodynamics:** The First and Second Laws of Thermodynamics, Ideal Gas Law, and the **Carnot Heat Engine Cycle** (Isothermal & Adiabatic Processes).

---

### 2. Physics Principles, Laws, and Mathematical Equations

#### A. Ideal Gas Law
$$P V = n R T$$

#### B. The Four Strokes of the Carnot Cycle
1. **Isothermal Expansion ($T_H$ constant):** $P V = \text{constant}$, heat absorbed $Q_{\text{in}} = n R T_H \ln(V_2 / V_1)$
2. **Adiabatic Expansion ($Q = 0$):** $P V^\gamma = \text{constant}$, temperature drops from $T_H$ to $T_C$
3. **Isothermal Compression ($T_C$ constant):** $P V = \text{constant}$, heat rejected $Q_{\text{out}} = n R T_C \ln(V_3 / V_4)$
4. **Adiabatic Compression ($Q = 0$):** $P V^\gamma = \text{constant}$, temperature rises from $T_C$ back to $T_H$

#### C. Net Work & Carnot Thermal Efficiency
$$W_{\text{net}} = Q_{\text{in}} - Q_{\text{out}}$$
$$\eta = 1 - \frac{T_C}{T_H}$$

#### D. Variables and Units (SI)
| Symbol | Quantity | SI Unit |
| :--- | :--- | :--- |
| $P$ | Gas Pressure | $\text{Pa}$ or $\text{kPa}$ |
| $V$ | Cylinder Volume | $\text{m}^3$ |
| $T_H, T_C$ | Hot and Cold Reservoir Temperatures | $\text{K}$ (Kelvin) |
| $n$ | Number of Moles ($1.0\text{ mol}$) | $\text{mol}$ |
| $R$ | Universal Gas Constant ($8.314$) | $\text{J}/(\text{mol}\cdot\text{K})$ |
| $\gamma$ | Heat Capacity Ratio ($5/3$) | dimensionless |
| $\eta$ | Carnot Thermal Efficiency | $\%$ |

---

### 3. Programming Process
Built in **Python** using **NumPy** and **Matplotlib**:
1. **Synchronized Piston, Crankshaft & Spinning Flywheel:** A moving piston drives a rotating flywheel whose speed reflects the engine's thermal efficiency, while the thermal reservoir baseplate changes color in real time (`Red` = Hot, `Gray` = Insulated, `Blue` = Cold) and gas particles change color and speed with temperature.
2. **Live $P$-$V$ Indicator Diagram:** Traces all 4 thermodynamic strokes with a shaded Net Work ($W_{\text{net}}$) area and a moving white indicator dot synced 1-to-1 with the piston.
3. **Interactive Demo Controls & Presets:** Sliders for **Hot Temp $T_H$**, **Cold Temp $T_C$**, **Expansion Volume $V_2$**, and **Demo Speed**, plus one-click engine presets (**Steam Engine**, **Car Engine**, **Space / Cryo**, **Overdrive!**) and **Pause/Play**, **Next Stroke**, and **Reset** buttons.

---

### 4. Analysis and Interpretation of Results
* **Increasing $T_H$ or Decreasing $T_C$:** Widens the temperature gap, increasing the enclosed area of the $P$-$V$ loop ($W_{\text{net}}$) and raising the maximum theoretical **Carnot Efficiency ($\eta$)**.
* **Increasing Expansion Volume $V_2$:** Increases $Q_{\text{in}}$ and total work output per cycle, visibly stretching the $P$-$V$ loop to the right.

---

### 5. Real-Life Applications & Program Integration
* **Power Plants & Engines:** Steam turbines, internal combustion engines, and geothermal power plants all operate on thermodynamic heat engine cycles bounded by Carnot efficiency.
* **Refrigerators & Heat Pumps:** Operate as a Carnot cycle in reverse.
* **Multimedia Development:** Translates abstract $P$-$V$ curves into a synchronized mechanical animation with color-coded thermal states.

---

### 6. References
1. Halliday, D., Resnick, R., & Walker, J. (2018). *Fundamentals of Physics* (11th ed.). Wiley. (Chapters 19–20: First & Second Laws of Thermodynamics).
2. Young, H. D., & Freedman, R. A. (2020). *University Physics with Modern Physics* (15th ed.). Pearson.
3. Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95.
