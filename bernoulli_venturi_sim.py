"""
Bernoulli's Principle & Venturi Effect Interactive Simulation
=============================================================
Course: PHYS101L - Physics Laboratory
Topic: Fluid Mechanics - Continuity Equation & Bernoulli's Principle

Unique Features:
- Modern dark-mode scientific dashboard
- Live Piezometer (Pressure Manometer) tubes at Inlet (1) and Throat (2)
- Real-Life Preset Buttons: Water Pipe, Blood Flow (Stenosis), Wind Tunnel (Air)
- Pause / Play & Reset controls for live presentation demonstrations

Physics Principles:
1. Continuity Equation (Conservation of Mass for incompressible flow):
       A1 * v1 = A2 * v2  (or Q = A * v = constant)
   Where:
       A = cross-sectional area of the pipe (m^2) = pi * (D / 2)^2
       v = fluid velocity (m/s)
       Q = volumetric flow rate (m^3/s)

2. Bernoulli's Equation (Conservation of Energy for steady, inviscid, incompressible flow):
       P1 + 0.5 * rho * v1^2 = P2 + 0.5 * rho * v2^2   (horizontal pipe, h1 = h2)
   Therefore, Pressure at any point x along the pipe:
       P(x) = P1 + 0.5 * rho * (v1^2 - v(x)^2)
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider, Button
from matplotlib.patches import Rectangle

# ==============================================================================
# 1. INITIAL SIMULATION PARAMETERS (SI UNITS)
# ==============================================================================
D1_INIT = 0.20          # Inlet pipe diameter (m)
D2_INIT = 0.10          # Throat (narrow) diameter (m)
V1_INIT = 2.0           # Inlet fluid velocity (m/s)
RHO_INIT = 1000.0       # Fluid density (kg/m^3) - Water
P1_INIT = 101325.0      # Inlet static pressure (Pa) - 1 atm

PIPE_LENGTH = 4.0       # Total length of pipe shown (m)
NUM_PARTICLES = 100     # Number of animated fluid particles
INLET_X = 0.4           # X-position of Inlet (1) manometer
THROAT_X = 2.0          # X-position of Throat (2) manometer

is_paused = False       # Animation pause state

# ==============================================================================
# 2. PHYSICS HELPER FUNCTIONS
# ==============================================================================
def pipe_diameter_profile(x, d1, d2):
    """
    Returns the pipe diameter D(x) along the x-axis [0, PIPE_LENGTH].
    Uses a smooth cosine transition into and out of the Venturi throat at x = 2.0 m.
    """
    center = PIPE_LENGTH / 2.0
    throat_half_width = 0.9
    t = np.clip((x - (center - throat_half_width)) / (2 * throat_half_width), 0.0, 1.0)
    bell = 0.5 * (1.0 - np.cos(2.0 * np.pi * t))
    return d1 - (d1 - d2) * bell


def compute_physics(x, d1, d2, v1, rho, p1=P1_INIT):
    """
    Computes diameter D(x), area A(x), velocity v(x), and pressure P(x)
    using the Continuity Equation and Bernoulli's Equation.
    """
    d_x = pipe_diameter_profile(x, d1, d2)
    a1 = np.pi * (d1 / 2.0) ** 2
    a_x = np.pi * (d_x / 2.0) ** 2

    # Continuity Equation: v(x) = v1 * (A1 / A(x))
    v_x = v1 * (a1 / a_x)

    # Bernoulli's Equation (horizontal pipe): P(x) = P1 + 0.5 * rho * (v1^2 - v(x)^2)
    p_x = p1 + 0.5 * rho * (v1 ** 2 - v_x ** 2)

    return d_x, a_x, v_x, p_x


# ==============================================================================
# 3. DARK-MODE FIGURE & LAYOUT SETUP
# ==============================================================================
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
fig = plt.figure(figsize=(12, 8), facecolor="#0f172a")
fig.canvas.manager.set_window_title("PHYS101L - Fluid Mechanics: Bernoulli's Principle & Venturi Effect")
fig.suptitle("FLUID MECHANICS: Bernoulli's Principle & Venturi Effect", color="#f8fafc", fontsize=14, fontweight="bold", y=0.97)

# Top subplot: Venturi Pipe + Manometer Tubes
ax_pipe = fig.add_axes([0.07, 0.53, 0.63, 0.39], facecolor="#1e293b")
# Bottom subplot: Velocity & Pressure Graph
ax_graph = fig.add_axes([0.07, 0.22, 0.63, 0.24], facecolor="#1e293b")
# Right panel: Live Numerical Readouts
ax_info = fig.add_axes([0.73, 0.22, 0.25, 0.70], facecolor="#0f172a")
ax_info.axis("off")

for ax in (ax_pipe, ax_graph):
    for spine in ax.spines.values():
        spine.set_color("#475569")
    ax.tick_params(colors="#cbd5e1")
    ax.xaxis.label.set_color("#e2e8f0")
    ax.yaxis.label.set_color("#e2e8f0")

# ==============================================================================
# 4. INITIALIZE PIPE GEOMETRY, MANOMETERS, PARTICLES, AND GRAPH
# ==============================================================================
x_grid = np.linspace(0, PIPE_LENGTH, 300)
d_grid, _, v_grid, p_grid = compute_physics(x_grid, D1_INIT, D2_INIT, V1_INIT, RHO_INIT)

top_wall_line, = ax_pipe.plot(x_grid, d_grid / 2.0, color="#94a3b8", lw=3)
bot_wall_line, = ax_pipe.plot(x_grid, -d_grid / 2.0, color="#94a3b8", lw=3)
pipe_fill = ax_pipe.fill_between(x_grid, -d_grid / 2.0, d_grid / 2.0, color="#0284c7", alpha=0.25)

# Manometer / Piezometer tubes at Inlet (1) and Throat (2)
tube_width = 0.12
tube1_bg = Rectangle((INLET_X - tube_width / 2, 0.10), tube_width, 0.14, facecolor="#0f172a", edgecolor="#64748b", lw=1.5)
tube2_bg = Rectangle((THROAT_X - tube_width / 2, 0.05), tube_width, 0.19, facecolor="#0f172a", edgecolor="#64748b", lw=1.5)
tube1_fill = Rectangle((INLET_X - tube_width / 2, 0.10), tube_width, 0.11, facecolor="#38bdf8", alpha=0.85)
tube2_fill = Rectangle((THROAT_X - tube_width / 2, 0.05), tube_width, 0.08, facecolor="#f43f5e", alpha=0.85)

for patch in (tube1_bg, tube2_bg, tube1_fill, tube2_fill):
    ax_pipe.add_patch(patch)

ax_pipe.text(INLET_X, 0.25, "Inlet (1)\nHigh P", color="#38bdf8", fontsize=8.5, fontweight="bold", ha="center")
ax_pipe.text(THROAT_X, 0.25, "Throat (2)\nLow P", color="#fb7185", fontsize=8.5, fontweight="bold", ha="center")

ax_pipe.set_xlim(0, PIPE_LENGTH)
ax_pipe.set_ylim(-0.15, 0.29)
ax_pipe.set_ylabel("Radius / Manometer (m)", fontsize=9.5)
ax_pipe.set_title("Bernoulli's Principle & Venturi Effect (Interactive Simulation)", color="#f8fafc", fontsize=13, fontweight="bold", pad=10)
ax_pipe.grid(True, linestyle=":", color="#334155", alpha=0.7)

# Initialize fluid particles
rng = np.random.default_rng(42)
particle_x = rng.uniform(0, PIPE_LENGTH, NUM_PARTICLES)
particle_r_norm = rng.uniform(-0.85, 0.85, NUM_PARTICLES)
d_p, _, v_p, _ = compute_physics(particle_x, D1_INIT, D2_INIT, V1_INIT, RHO_INIT)
particle_y = particle_r_norm * (d_p / 2.0)

scatter = ax_pipe.scatter(
    particle_x, particle_y, c=v_p, cmap="plasma", s=42, edgecolors="#0f172a", linewidths=0.4, vmin=0.5, vmax=14.0
)

# Graph: Velocity (left y-axis) and Pressure in kPa (right y-axis)
line_vel, = ax_graph.plot(x_grid, v_grid, color="#fb7185", lw=2.4, label="Velocity v (m/s)")
ax_graph.set_xlim(0, PIPE_LENGTH)
ax_graph.set_xlabel("Position along Pipe x (m)", fontsize=9.5)
ax_graph.set_ylabel("Velocity (m/s)", color="#fb7185", fontsize=9.5)
ax_graph.tick_params(axis="y", labelcolor="#fb7185")
ax_graph.grid(True, linestyle=":", color="#334155", alpha=0.7)

ax_press = ax_graph.twinx()
ax_press.spines["right"].set_color("#475569")
ax_press.spines["top"].set_color("#475569")
line_press, = ax_press.plot(x_grid, p_grid / 1000.0, color="#38bdf8", lw=2.4, ls="--", label="Pressure P (kPa)")
ax_press.set_ylabel("Pressure (kPa)", color="#38bdf8", fontsize=9.5)
ax_press.tick_params(axis="y", labelcolor="#38bdf8")

lines = [line_vel, line_press]
labels = [l.get_label() for l in lines]
ax_graph.legend(lines, labels, loc="upper right", fontsize=8.5, facecolor="#0f172a", edgecolor="#475569", labelcolor="#f8fafc")

info_text = ax_info.text(
    0.04, 0.98, "", transform=ax_info.transAxes,
    va="top", ha="left", fontsize=9.2, family="monospace", color="#e2e8f0",
    bbox=dict(boxstyle="round,pad=0.6", facecolor="#1e293b", edgecolor="#475569")
)

# ==============================================================================
# 5. INTERACTIVE SLIDERS & PRESET / CONTROL BUTTONS
# ==============================================================================
ax_v1 = fig.add_axes([0.16, 0.13, 0.50, 0.022], facecolor="#1e293b")
ax_d2 = fig.add_axes([0.16, 0.09, 0.50, 0.022], facecolor="#1e293b")
ax_rho = fig.add_axes([0.16, 0.05, 0.50, 0.022], facecolor="#1e293b")

slider_v1 = Slider(ax_v1, "Inlet Velocity v1 (m/s)", 0.5, 5.0, valinit=V1_INIT, valstep=0.1, color="#38bdf8")
slider_d2 = Slider(ax_d2, "Throat Diameter D2 (m)", 0.06, 0.18, valinit=D2_INIT, valstep=0.01, color="#fb7185")
slider_rho = Slider(ax_rho, "Fluid Density ρ (kg/m³)", 1.0, 1500.0, valinit=RHO_INIT, valstep=10.0, color="#34d399")

for s in (slider_v1, slider_d2, slider_rho):
    s.label.set_color("#e2e8f0")
    s.valtext.set_color("#f8fafc")

# Preset & Control Buttons
ax_p_water = fig.add_axes([0.73, 0.13, 0.11, 0.038])
ax_p_blood = fig.add_axes([0.86, 0.13, 0.11, 0.038])
ax_p_air   = fig.add_axes([0.73, 0.08, 0.11, 0.038])
ax_pause   = fig.add_axes([0.86, 0.08, 0.11, 0.038])
ax_reset   = fig.add_axes([0.73, 0.03, 0.24, 0.038])

btn_water = Button(ax_p_water, "Water Pipe", color="#1e293b", hovercolor="#334155")
btn_blood = Button(ax_p_blood, "Blood Flow", color="#1e293b", hovercolor="#334155")
btn_air   = Button(ax_p_air,   "Air (Wing)", color="#1e293b", hovercolor="#334155")
btn_pause = Button(ax_pause,   "Pause/Play", color="#1e293b", hovercolor="#334155")
btn_reset = Button(ax_reset,   "Reset Default", color="#334155", hovercolor="#475569")

for b in (btn_water, btn_blood, btn_air, btn_pause, btn_reset):
    b.label.set_color("#f8fafc")
    b.label.set_fontsize(8.5)


def update_plots(_=None):
    """Recalculates physics and updates pipe walls, manometers, graphs, and info panel."""
    global pipe_fill
    v1 = slider_v1.val
    d2 = slider_d2.val
    rho = slider_rho.val

    d_g, _, v_g, p_g = compute_physics(x_grid, D1_INIT, d2, v1, rho)

    top_wall_line.set_ydata(d_g / 2.0)
    bot_wall_line.set_ydata(-d_g / 2.0)
    pipe_fill.remove()
    pipe_fill = ax_pipe.fill_between(x_grid, -d_g / 2.0, d_g / 2.0, color="#0284c7", alpha=0.25)

    line_vel.set_ydata(v_g)
    line_press.set_ydata(p_g / 1000.0)

    ax_graph.set_ylim(0, max(v_g) * 1.25)
    p_min_kpa = min(p_g) / 1000.0
    p_max_kpa = max(p_g) / 1000.0
    margin = max(1.0, (p_max_kpa - p_min_kpa) * 0.25)
    ax_press.set_ylim(p_min_kpa - margin, p_max_kpa + margin)

    # Calculate key values at Inlet (1) and Throat (2)
    a1 = np.pi * (D1_INIT / 2.0) ** 2
    a2 = np.pi * (d2 / 2.0) ** 2
    q = a1 * v1
    v2 = v1 * (a1 / a2)
    p2 = P1_INIT + 0.5 * rho * (v1 ** 2 - v2 ** 2)
    delta_p = P1_INIT - p2

    # Update Manometer liquid heights visually (scaled to pressure)
    h1 = 0.11
    h2 = np.clip(0.11 * (p2 / P1_INIT), 0.01, 0.13)
    tube1_fill.set_height(h1)
    tube2_fill.set_y(d2 / 2.0)
    tube2_bg.set_y(d2 / 2.0)
    tube2_bg.set_height(0.24 - d2 / 2.0)
    tube2_fill.set_height(h2)

    status = "VALID FLOW" if p2 > 0 else "CAVITATION RISK!"

    summary = (
        f"LIVE PHYSICS READOUT\n"
        f"{'-'*24}\n"
        f"Flow Rate (Q):\n"
        f"  {q:.4f} m³/s\n\n"
        f"INLET (Section 1):\n"
        f"  D1 = {D1_INIT:.2f} m\n"
        f"  A1 = {a1:.4f} m²\n"
        f"  v1 = {v1:.2f} m/s\n"
        f"  P1 = {P1_INIT/1000:.2f} kPa\n\n"
        f"THROAT (Section 2):\n"
        f"  D2 = {d2:.2f} m\n"
        f"  A2 = {a2:.4f} m²\n"
        f"  v2 = {v2:.2f} m/s\n"
        f"  P2 = {p2/1000:.2f} kPa\n\n"
        f"Pressure Drop (ΔP):\n"
        f"  {delta_p/1000:.2f} kPa\n\n"
        f"Status: {status}"
    )
    info_text.set_text(summary)
    fig.canvas.draw_idle()


def set_preset(v1, d2, rho):
    slider_v1.set_val(v1)
    slider_d2.set_val(d2)
    slider_rho.set_val(rho)


def toggle_pause(_):
    global is_paused
    is_paused = not is_paused


def reset_sliders(_):
    slider_v1.reset()
    slider_d2.reset()
    slider_rho.reset()


slider_v1.on_changed(update_plots)
slider_d2.on_changed(update_plots)
slider_rho.on_changed(update_plots)

btn_water.on_clicked(lambda _: set_preset(2.0, 0.10, 1000.0))
btn_blood.on_clicked(lambda _: set_preset(0.8, 0.06, 1060.0))
btn_air.on_clicked(lambda _: set_preset(5.0, 0.12, 1.2))
btn_pause.on_clicked(toggle_pause)
btn_reset.on_clicked(reset_sliders)

# ==============================================================================
# 6. ANIMATION LOOP
# ==============================================================================
def animate(_frame):
    """Advances fluid particles according to local velocity v(x)."""
    global particle_x
    if is_paused:
        return (scatter,)

    dt = 0.025
    v1 = slider_v1.val
    d2 = slider_d2.val
    rho = slider_rho.val

    _, _, v_p_curr, _ = compute_physics(particle_x, D1_INIT, d2, v1, rho)
    particle_x = (particle_x + v_p_curr * dt) % PIPE_LENGTH

    d_p_new, _, v_p_new, _ = compute_physics(particle_x, D1_INIT, d2, v1, rho)
    particle_y_new = particle_r_norm * (d_p_new / 2.0)

    scatter.set_offsets(np.column_stack((particle_x, particle_y_new)))
    scatter.set_array(v_p_new)
    return (scatter,)


update_plots()
anim = FuncAnimation(fig, animate, interval=30, blit=False, cache_frame_data=False)
plt.show()
