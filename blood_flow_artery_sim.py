"""
Blood Flow & Blocked Artery (Arterial Stenosis) Simulator
=========================================================
Course: PHYS101L - Physics Laboratory
Topic: Fluid Mechanics - Continuity Equation & Bernoulli's Principle

Description:
Demonstrates how arterial narrowing (plaque buildup / stenosis) affects
blood flow velocity and local blood pressure by comparing a Normal Artery
against a Narrowed Artery in real time.

Physics Principles:
1. Continuity Equation (Conservation of Mass):
       A1 * v1 = A2 * v2  (Volumetric flow rate Q = A * v = constant)
   Where:
       A = pi * (D / 2)^2  (cross-sectional area in m^2)
       v = blood velocity (m/s)

2. Bernoulli's Equation (Horizontal Artery, h1 = h2):
       P1 + 0.5 * rho * v1^2 = P2 + 0.5 * rho * v2^2
   Therefore, local blood pressure at any point x:
       P(x) = P1 + 0.5 * rho * (v1^2 - v(x)^2)
   Where:
       rho = blood density (~1060 kg/m^3)
       P1  = normal arterial pressure (~13,332 Pa = 100 mmHg)
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider, Button

# ==============================================================================
# 1. INITIAL PARAMETERS (SI UNITS)
# ==============================================================================
D_NORMAL = 0.020        # Normal artery diameter (m) = 20 mm (scaled for clear visual)
STENOSIS_INIT = 50.0    # Initial % diameter narrowing (stenosis)
V1_INIT = 0.40          # Normal blood velocity (m/s)
RHO_BLOOD = 1060.0      # Blood density (kg/m^3)
P1_INIT = 13332.0       # Normal mean arterial pressure (Pa) ~ 100 mmHg

ARTERY_LENGTH = 4.0     # Simulated artery segment length (m, scaled)
NUM_CELLS = 75          # Number of animated Red Blood Cells (RBCs)
is_paused = False

# ==============================================================================
# 2. PHYSICS HELPER FUNCTIONS
# ==============================================================================
def artery_diameter_profile(x, d_normal, stenosis_pct):
    """
    Returns local artery diameter D(x) along x in [0, ARTERY_LENGTH].
    Plaque buildup narrows the artery smoothly around x = 2.0.
    """
    d_min = d_normal * (1.0 - stenosis_pct / 100.0)
    center = ARTERY_LENGTH / 2.0
    plaque_half_width = 0.85
    t = np.clip((x - (center - plaque_half_width)) / (2 * plaque_half_width), 0.0, 1.0)
    bell = 0.5 * (1.0 - np.cos(2.0 * np.pi * t))
    return d_normal - (d_normal - d_min) * bell


def compute_blood_physics(x, d_normal, stenosis_pct, v1):
    """
    Computes diameter D(x), area A(x), blood velocity v(x), and pressure P(x)
    using the Continuity Equation and Bernoulli's Principle.
    """
    d_x = artery_diameter_profile(x, d_normal, stenosis_pct)
    a1 = np.pi * (d_normal / 2.0) ** 2
    a_x = np.pi * (d_x / 2.0) ** 2

    v_x = v1 * (a1 / a_x)
    p_x = P1_INIT + 0.5 * RHO_BLOOD * (v1 ** 2 - v_x ** 2)
    return d_x, a_x, v_x, p_x


# ==============================================================================
# 3. FIGURE & DARK-MODE MEDICAL DASHBOARD LAYOUT
# ==============================================================================
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
fig = plt.figure(figsize=(12, 8), facecolor="#0f172a")
fig.canvas.manager.set_window_title("PHYS101L - Fluid Mechanics: Blood Flow & Blocked Artery Simulator")
fig.suptitle("FLUID MECHANICS: Blood Flow & Blocked Artery Simulator", color="#f8fafc", fontsize=14, fontweight="bold", y=0.97)

# Top: Normal Artery
ax_norm = fig.add_axes([0.07, 0.72, 0.63, 0.19], facecolor="#1e293b")
# Middle: Narrowed (Blocked) Artery
ax_sten = fig.add_axes([0.07, 0.48, 0.63, 0.21], facecolor="#1e293b")
# Bottom: Velocity & Pressure Graph (Narrowed Artery)
ax_graph = fig.add_axes([0.07, 0.20, 0.63, 0.22], facecolor="#1e293b")
# Right: Live Medical & Physics Readout
ax_info = fig.add_axes([0.73, 0.20, 0.25, 0.71], facecolor="#0f172a")
ax_info.axis("off")

for ax in (ax_norm, ax_sten, ax_graph):
    for spine in ax.spines.values():
        spine.set_color("#475569")
    ax.tick_params(colors="#cbd5e1")
    ax.xaxis.label.set_color("#e2e8f0")
    ax.yaxis.label.set_color("#e2e8f0")

# ==============================================================================
# 4. INITIALIZE ARTERIES, PLAQUE, RED BLOOD CELLS & GRAPH
# ==============================================================================
x_grid = np.linspace(0, ARTERY_LENGTH, 300)
d_norm_grid = np.full_like(x_grid, D_NORMAL)
d_sten_grid, _, v_sten_grid, p_sten_grid = compute_blood_physics(x_grid, D_NORMAL, STENOSIS_INIT, V1_INIT)

# Normal Artery Visual
ax_norm.plot(x_grid, d_norm_grid / 2.0, color="#fda4af", lw=2.5)
ax_norm.plot(x_grid, -d_norm_grid / 2.0, color="#fda4af", lw=2.5)
ax_norm.fill_between(x_grid, -d_norm_grid / 2.0, d_norm_grid / 2.0, color="#9f1239", alpha=0.35)
ax_norm.set_xlim(0, ARTERY_LENGTH)
ax_norm.set_ylim(-0.015, 0.015)
ax_norm.set_xticks([])
ax_norm.set_ylabel("Radius (m)", fontsize=8.5)
ax_norm.set_title("Normal Artery (Healthy Flow)", color="#4ade80", fontsize=11, fontweight="bold", pad=6)

# Narrowed Artery Visual + Yellow Plaque Buildup
top_wall_sten, = ax_sten.plot(x_grid, d_sten_grid / 2.0, color="#fda4af", lw=2.5)
bot_wall_sten, = ax_sten.plot(x_grid, -d_sten_grid / 2.0, color="#fda4af", lw=2.5)
ax_sten.plot(x_grid, d_norm_grid / 2.0, color="#64748b", lw=1, ls="--")
ax_sten.plot(x_grid, -d_norm_grid / 2.0, color="#64748b", lw=1, ls="--")

plaque_top = ax_sten.fill_between(x_grid, d_sten_grid / 2.0, d_norm_grid / 2.0, color="#facc15", alpha=0.75, label="Plaque")
plaque_bot = ax_sten.fill_between(x_grid, -d_norm_grid / 2.0, -d_sten_grid / 2.0, color="#facc15", alpha=0.75)
blood_fill = ax_sten.fill_between(x_grid, -d_sten_grid / 2.0, d_sten_grid / 2.0, color="#9f1239", alpha=0.35)

ax_sten.set_xlim(0, ARTERY_LENGTH)
ax_sten.set_ylim(-0.015, 0.015)
ax_sten.set_xticks([])
ax_sten.set_ylabel("Radius (m)", fontsize=8.5)
ax_sten.set_title("Narrowed Artery (Arterial Stenosis / Plaque Buildup)", color="#fb7185", fontsize=11, fontweight="bold", pad=6)

# Red Blood Cells (RBCs) for both arteries
rng = np.random.default_rng(7)
cell_x_norm = rng.uniform(0, ARTERY_LENGTH, NUM_CELLS)
cell_r_norm = rng.uniform(-0.82, 0.82, NUM_CELLS)
scatter_norm = ax_norm.scatter(
    cell_x_norm, cell_r_norm * (D_NORMAL / 2.0), color="#ef4444", s=45, edgecolors="#fecaca", linewidths=0.6
)

cell_x_sten = rng.uniform(0, ARTERY_LENGTH, NUM_CELLS)
cell_r_sten = rng.uniform(-0.82, 0.82, NUM_CELLS)
d_c, _, v_c, _ = compute_blood_physics(cell_x_sten, D_NORMAL, STENOSIS_INIT, V1_INIT)
scatter_sten = ax_sten.scatter(
    cell_x_sten, cell_r_sten * (d_c / 2.0), c=v_c, cmap="autumn_r", s=45, edgecolors="#0f172a", linewidths=0.5, vmin=0.2, vmax=4.0
)

# Graph: Blood Velocity & Pressure
line_vel, = ax_graph.plot(x_grid, v_sten_grid, color="#fb7185", lw=2.3, label="Blood Velocity v (m/s)")
ax_graph.set_xlim(0, ARTERY_LENGTH)
ax_graph.set_xlabel("Position along Artery x (m)", fontsize=9.5)
ax_graph.set_ylabel("Velocity (m/s)", color="#fb7185", fontsize=9.5)
ax_graph.tick_params(axis="y", labelcolor="#fb7185")
ax_graph.grid(True, linestyle=":", color="#334155", alpha=0.7)

ax_press = ax_graph.twinx()
ax_press.spines["right"].set_color("#475569")
ax_press.spines["top"].set_color("#475569")
line_press, = ax_press.plot(x_grid, p_sten_grid / 1000.0, color="#38bdf8", lw=2.3, ls="--", label="Blood Pressure P (kPa)")
ax_press.set_ylabel("Pressure (kPa)", color="#38bdf8", fontsize=9.5)
ax_press.tick_params(axis="y", labelcolor="#38bdf8")

lines = [line_vel, line_press]
ax_graph.legend(lines, [l.get_label() for l in lines], loc="upper right", fontsize=8.5, facecolor="#0f172a", edgecolor="#475569", labelcolor="#f8fafc")

info_text = ax_info.text(
    0.04, 0.98, "", transform=ax_info.transAxes,
    va="top", ha="left", fontsize=9.2, family="monospace", color="#e2e8f0",
    bbox=dict(boxstyle="round,pad=0.6", facecolor="#1e293b", edgecolor="#475569")
)

# ==============================================================================
# 5. INTERACTIVE SLIDERS & BUTTONS
# ==============================================================================
ax_sten_sl = fig.add_axes([0.18, 0.11, 0.48, 0.025], facecolor="#1e293b")
ax_v1_sl   = fig.add_axes([0.18, 0.06, 0.48, 0.025], facecolor="#1e293b")
ax_pause   = fig.add_axes([0.73, 0.09, 0.11, 0.045])
ax_reset   = fig.add_axes([0.86, 0.09, 0.11, 0.045])

slider_sten = Slider(ax_sten_sl, "Artery Narrowing (%)", 0.0, 75.0, valinit=STENOSIS_INIT, valstep=5.0, color="#facc15")
slider_v1   = Slider(ax_v1_sl,   "Inlet Velocity v1 (m/s)", 0.2, 1.0, valinit=V1_INIT, valstep=0.05, color="#fb7185")

for s in (slider_sten, slider_v1):
    s.label.set_color("#e2e8f0")
    s.valtext.set_color("#f8fafc")

btn_pause = Button(ax_pause, "Pause/Play", color="#1e293b", hovercolor="#334155")
btn_reset = Button(ax_reset, "Reset", color="#334155", hovercolor="#475569")
for b in (btn_pause, btn_reset):
    b.label.set_color("#f8fafc")
    b.label.set_fontsize(9)


def update_plots(_=None):
    global plaque_top, plaque_bot, blood_fill
    sten = slider_sten.val
    v1 = slider_v1.val

    d_g, _, v_g, p_g = compute_blood_physics(x_grid, D_NORMAL, sten, v1)

    top_wall_sten.set_ydata(d_g / 2.0)
    bot_wall_sten.set_ydata(-d_g / 2.0)

    for poly in (plaque_top, plaque_bot, blood_fill):
        poly.remove()
    plaque_top = ax_sten.fill_between(x_grid, d_g / 2.0, d_norm_grid / 2.0, color="#facc15", alpha=0.75)
    plaque_bot = ax_sten.fill_between(x_grid, -d_norm_grid / 2.0, -d_g / 2.0, color="#facc15", alpha=0.75)
    blood_fill = ax_sten.fill_between(x_grid, -d_g / 2.0, d_g / 2.0, color="#9f1239", alpha=0.35)

    line_vel.set_ydata(v_g)
    line_press.set_ydata(p_g / 1000.0)
    ax_graph.set_ylim(0, max(v_g) * 1.25)

    p_min = min(p_g) / 1000.0
    p_max = max(p_g) / 1000.0
    margin = max(0.5, (p_max - p_min) * 0.25)
    ax_press.set_ylim(p_min - margin, p_max + margin)

    d2 = D_NORMAL * (1.0 - sten / 100.0)
    a1 = np.pi * (D_NORMAL / 2.0) ** 2
    a2 = np.pi * (d2 / 2.0) ** 2
    v2 = v1 * (a1 / a2)
    p2 = P1_INIT + 0.5 * RHO_BLOOD * (v1 ** 2 - v2 ** 2)
    delta_p = P1_INIT - p2

    risk = "LOW" if sten < 30 else ("MODERATE" if sten < 60 else "HIGH (COLLAPSE RISK)")

    summary = (
        f"ARTERIAL FLOW READOUT\n"
        f"{'-'*24}\n"
        f"Blood Density (ρ):\n"
        f"  {RHO_BLOOD:.0f} kg/m³\n\n"
        f"NORMAL ARTERY:\n"
        f"  D1 = {D_NORMAL*1000:.1f} mm\n"
        f"  v1 = {v1:.2f} m/s\n"
        f"  P1 = {P1_INIT/1000:.2f} kPa\n\n"
        f"BLOCKED SECTION:\n"
        f"  Stenosis = {sten:.0f}%\n"
        f"  D2 = {d2*1000:.1f} mm\n"
        f"  v2 = {v2:.2f} m/s\n"
        f"  P2 = {p2/1000:.2f} kPa\n\n"
        f"Pressure Drop (ΔP):\n"
        f"  {delta_p/1000:.2f} kPa\n\n"
        f"Risk Level:\n"
        f"  {risk}"
    )
    info_text.set_text(summary)
    fig.canvas.draw_idle()


def toggle_pause(_):
    global is_paused
    is_paused = not is_paused


def reset_all(_):
    slider_sten.reset()
    slider_v1.reset()


slider_sten.on_changed(update_plots)
slider_v1.on_changed(update_plots)
btn_pause.on_clicked(toggle_pause)
btn_reset.on_clicked(reset_all)

# ==============================================================================
# 6. ANIMATION LOOP
# ==============================================================================
def animate(_frame):
    global cell_x_norm, cell_x_sten
    if is_paused:
        return scatter_norm, scatter_sten

    dt = 0.04
    sten = slider_sten.val
    v1 = slider_v1.val

    # Normal artery RBCs move at constant speed v1
    cell_x_norm = (cell_x_norm + v1 * dt) % ARTERY_LENGTH
    scatter_norm.set_offsets(np.column_stack((cell_x_norm, cell_r_norm * (D_NORMAL / 2.0))))

    # Narrowed artery RBCs accelerate through the plaque
    _, _, v_curr, _ = compute_blood_physics(cell_x_sten, D_NORMAL, sten, v1)
    cell_x_sten = (cell_x_sten + v_curr * dt) % ARTERY_LENGTH
    d_new, _, v_new, _ = compute_blood_physics(cell_x_sten, D_NORMAL, sten, v1)
    scatter_sten.set_offsets(np.column_stack((cell_x_sten, cell_r_sten * (d_new / 2.0))))
    scatter_sten.set_array(v_new)

    return scatter_norm, scatter_sten


update_plots()
anim = FuncAnimation(fig, animate, interval=30, blit=False, cache_frame_data=False)
plt.show()
