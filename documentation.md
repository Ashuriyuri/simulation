# PHYS101L – Written and Practical Laboratory Exam
## Digital Simulation: Bernoulli’s Principle & the Venturi Effect

---

### 1. Selected Topic
**Fluid Mechanics:** Bernoulli’s Principle, the Continuity Equation, and the Venturi Effect in a horizontal converging-diverging pipe.

---

### 2. Physics Principles, Laws, and Mathematical Equations

#### A. Continuity Equation (Conservation of Mass)
For an incompressible, steady fluid flowing through a pipe of varying cross-sectional area, the volumetric flow rate $Q$ remains constant:
$$Q = A_1 v_1 = A_2 v_2$$

Where the circular cross-sectional area is:
$$A = \pi \left(\frac{D}{2}\right)^2$$

Therefore, the fluid velocity at any point along the pipe is:
$$v_2 = v_1 \left(\frac{A_1}{A_2}\right) = v_1 \left(\frac{D_1}{D_2}\right)^2$$

#### B. Bernoulli’s Equation (Conservation of Energy)
For steady, incompressible, inviscid flow along a streamline:
$$P_1 + \frac{1}{2}\rho v_1^2 + \rho g h_1 = P_2 + \frac{1}{2}\rho v_2^2 + \rho g h_2$$

For a **horizontal pipe** ($h_1 = h_2$), the gravitational potential energy terms cancel out:
$$P_1 + \frac{1}{2}\rho v_1^2 = P_2 + \frac{1}{2}\rho v_2^2$$

Solving for the static pressure $P_2$ at the narrow throat:
$$P_2 = P_1 + \frac{1}{2}\rho (v_1^2 - v_2^2)$$

And the pressure drop $\Delta P$ between the inlet and the throat is:
$$\Delta P = P_1 - P_2 = \frac{1}{2}\rho (v_2^2 - v_1^2)$$

#### C. Variables and Units (SI)
| Symbol | Quantity | SI Unit |
| :--- | :--- | :--- |
| $D_1, D_2$ | Inlet and Throat Pipe Diameters | $\text{m}$ (meters) |
| $A_1, A_2$ | Cross-sectional Areas | $\text{m}^2$ (square meters) |
| $v_1, v_2$ | Fluid Velocities | $\text{m/s}$ (meters per second) |
| $Q$ | Volumetric Flow Rate | $\text{m}^3/\text{s}$ (cubic meters per second) |
| $P_1, P_2$ | Static Fluid Pressures | $\text{Pa}$ or $\text{kPa}$ (Pascals / kilopascals) |
| $\rho$ | Fluid Density | $\text{kg/m}^3$ (kilograms per cubic meter) |
| $\Delta P$ | Pressure Drop | $\text{Pa}$ or $\text{kPa}$ |

---

### 3. Programming Process
The simulation was developed in **Python** using **NumPy** for numerical computation and **Matplotlib** (`FuncAnimation` and `widgets.Slider`) for real-time visualization and interactivity:
1. **Pipe Geometry Modeling:** A smooth cosine-bell profile defines the converging-diverging Venturi tube from $D_1 = 0.20\text{ m}$ down to $D_2$ at the throat ($x = 2.0\text{ m}$).
2. **Physics Engine:** At every position $x$, `compute_physics()` calculates $A(x)$, $v(x)$ via the Continuity Equation, and $P(x)$ via Bernoulli’s Equation.
3. **Particle Animation:** 90 fluid particles are advected forward each frame using $\Delta x = v(x)\,\Delta t$ and color-coded by their local speed.
4. **Live Manometers, Graphs & Readouts:** Piezometer (pressure manometer) tubes above the Inlet and Throat visually show the pressure drop, alongside a dual-axis Velocity/Pressure graph and a live numerical readout panel.
5. **Interactive Controls & Real-Life Presets:** Sliders adjust Inlet Velocity ($v_1$), Throat Diameter ($D_2$), and Fluid Density ($\rho$), while one-click preset buttons (**Water Pipe**, **Blood Flow**, **Air (Wing)**) and a **Pause/Play** button make live demonstrations effortless.

---

### 4. Analysis and Interpretation of Results
* **Effect of Decreasing Throat Diameter ($D_2$):** Decreasing $D_2$ reduces the throat area $A_2$ quadratically ($A \propto D^2$). By the Continuity Equation, $v_2$ increases sharply, which causes a large drop in static pressure $P_2$ (demonstrating the inverse relationship between fluid speed and pressure).
* **Effect of Increasing Inlet Velocity ($v_1$):** Increasing $v_1$ raises the volumetric flow rate $Q$ and amplifies $v_2^2 - v_1^2$, producing a much larger pressure drop $\Delta P$. At extreme velocities or very narrow throats, $P_2$ can drop below $0\text{ Pa}$ (indicating cavitation risk).
* **Effect of Increasing Fluid Density ($\rho$):** Because $\Delta P = \frac{1}{2}\rho (v_2^2 - v_1^2)$, a denser fluid (e.g., $\rho = 1500\text{ kg/m}^3$) experiences a greater pressure drop for the same velocity change, while velocity $v_2$ itself remains independent of density.

---

### 5. Real-Life Applications & Program Integration
* **Aerodynamics (Airplane Wings):** Air flows faster over the curved upper surface of a wing, creating lower pressure above the wing than below it, generating lift.
* **Medical & Everyday Life:**
  * **Arterial Stenosis:** Narrowing of blood vessels increases blood speed and lowers local pressure, which can cause vessel collapse.
  * **Carburetors & Atomizers / Perfume Sprayers:** Fast-moving air creates a low-pressure zone that draws liquid fuel or perfume up into the airstream.
  * **Venturi Flow Meters:** Used in water treatment plants and pipelines to measure flow rate from the measured pressure drop $\Delta P$.
* **Multimedia Development Integration:** Transforming abstract differential/algebraic equations into color-coded particle motion, synchronized dual-axis graphs, and interactive sliders makes fluid dynamics intuitive and visually engaging.

---

### 6. References
1. Halliday, D., Resnick, R., & Walker, J. (2018). *Fundamentals of Physics* (11th ed.). Wiley. (Chapter 14: Fluids).
2. Young, H. D., & Freedman, R. A. (2020). *University Physics with Modern Physics* (15th ed.). Pearson.
3. Munson, B. R., Okiishi, T. H., Huebsch, W. W., & Rothmayer, A. P. (2013). *Fundamentals of Fluid Mechanics* (7th ed.). Wiley.
4. Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95.
