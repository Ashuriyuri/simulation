# PHYS101L – Written and Practical Laboratory Exam
## Digital Simulation: Blood Flow & Blocked Artery (Arterial Stenosis)

---

### 1. Selected Topic
**Fluid Mechanics:** Continuity Equation and Bernoulli’s Principle applied to **Blood Flow in Normal vs. Narrowed (Blocked) Arteries**.

---

### 2. Physics Principles, Laws, and Mathematical Equations

#### A. Continuity Equation (Conservation of Mass)
For blood flowing through an artery of varying diameter, the volumetric flow rate $Q$ remains constant:
$$Q = A_1 v_1 = A_2 v_2$$

Where the circular cross-sectional area is $A = \pi \left(\frac{D}{2}\right)^2$, so the blood velocity in the narrowed section is:
$$v_2 = v_1 \left(\frac{D_1}{D_2}\right)^2$$

#### B. Bernoulli’s Equation (Conservation of Energy)
For a horizontal artery ($h_1 = h_2$):
$$P_1 + \frac{1}{2}\rho v_1^2 = P_2 + \frac{1}{2}\rho v_2^2$$

Solving for local blood pressure $P_2$ at the narrowed plaque region:
$$P_2 = P_1 + \frac{1}{2}\rho (v_1^2 - v_2^2)$$

#### C. Variables and Units (SI)
| Symbol | Quantity | SI Unit |
| :--- | :--- | :--- |
| $D_1, D_2$ | Normal and Narrowed Artery Diameters | $\text{m}$ (or $\text{mm}$) |
| $A_1, A_2$ | Cross-sectional Areas | $\text{m}^2$ |
| $v_1, v_2$ | Blood Flow Velocities | $\text{m/s}$ |
| $P_1, P_2$ | Static Blood Pressures | $\text{Pa}$ or $\text{kPa}$ |
| $\rho$ | Blood Density ($1060\text{ kg/m}^3$) | $\text{kg/m}^3$ |

---

### 3. Programming Process
Built in **Python** using **NumPy** and **Matplotlib**:
1. **Dual-Artery Comparison:** Displays a **Normal Artery** (top) and a **Narrowed Artery with Yellow Plaque** (middle) simultaneously.
2. **Red Blood Cell (RBC) Animation:** 75 simulated RBCs move at constant speed in the normal artery and accelerate through the narrowed plaque region.
3. **Live Velocity & Pressure Graph:** Dual-axis plot showing the inverse relationship between blood velocity ($v$) and pressure ($P$).
4. **Interactive Controls:** Sliders for **Artery Narrowing (%)** and **Inlet Velocity ($v_1$)**, plus **Pause/Play** and **Reset** buttons.

---

### 4. Analysis and Interpretation of Results
* **Increasing Artery Narrowing (%):** As plaque narrows $D_2$, the cross-sectional area $A_2$ drops quadratically. Blood velocity $v_2$ spikes sharply, causing a significant drop in local blood pressure $P_2$.
* **Clinical Risk:** At high stenosis ($\ge 60\%$), the sharp pressure drop ($\Delta P$) can cause the artery wall to collapse or flutter, restricting oxygen delivery to tissues.

---

### 5. Real-Life Applications & Program Integration
* **Medical Science:** Explains **arterial stenosis**, **heart murmurs** (turbulent high-speed flow), and **aneurysm/collapse risks**.
* **Multimedia Development:** Translates hemodynamic equations into an intuitive medical-style dashboard with animated RBCs and live graphs.

---

### 6. References
1. Halliday, D., Resnick, R., & Walker, J. (2018). *Fundamentals of Physics* (11th ed.). Wiley.
2. Young, H. D., & Freedman, R. A. (2020). *University Physics with Modern Physics* (15th ed.). Pearson.
3. Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95.
