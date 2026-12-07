"""
Fluid Mechanics: Surface Tension - Formation of Water Droplets Simulator
========================================================================
Course: PHYS101L - Physics Laboratory
Topic: Fluid Mechanics - Surface Tension, Tate's Law & Young-Laplace Equation

Interactive Features:
- Live animated pendant droplet growing at a nozzle, stretching, and detaching
- Real-time Force Vectors: Upward Surface Tension (F_gamma) vs. Gravity (W = mg)
- Live Graph of Forces over Time + Detachment Threshold
- One-Click Liquid Presets: Pure Water, Soapy Water, Hot Water, Mercury
- Interactive "? Guide" button toggling an on-screen Mechanics & How-To-Use panel

Physics Principles:
1. Tate's Law (Pendant Drop Detachment):
       F_gamma = 2 * pi * r * gamma
   A droplet detaches when its weight W = rho * V * g exceeds F_gamma.
2. Young-Laplace Equation (Internal Capillary Pressure):
       Delta_P = (2 * gamma) / R
   Smaller droplets have higher internal pressure, pulling them into spheres.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider, Button
from matplotlib.patches import Rectangle, Ellipse

# ==============================================================================
# 1. INITIAL PARAMETERS (SI UNITS)
# ==============================================================================
GAMMA_INIT = 0.0728     # Surface tension of pure water at 20 C (N/m)
R_NOZZLE_INIT = 1.5     # Nozzle radius (mm) -> converted to m in physics
FLOW_INIT = 0.015       # Flow rate (mL/s) -> 1 mL = 1e-6 m^3
RHO_INIT = 998.0        # Density of water (kg/m^3)
G_ACCEL = 9.81          # Gravitational acceleration (m/s^2)

is_paused = False
show_guide = False
drop_count = 0
sim_time = 0.0
drop_vol = 1e-9         # Current pendant droplet volume (m^3)
state = "GROWING"       # "GROWING" or "FALLING"
fall_y = 0.0            # Falling droplet y-offset
fall_vy = 0.0           # Falling droplet velocity
fall_radius_vis = 0.15  # Visual radius of detached droplet

time_hist = []
weight_hist = []
fgamma_hist = []

# ==============================================================================
# 2. PHYSICS HELPER FUNCTIONS
# ==============================================================================
def compute_droplet_physics(gamma, r_mm, rho, vol_m3):
    """
    Computes the physical forces and pressures acting on the pendant droplet.
    Parameters:
        gamma  : Surface tension coefficient of the liquid (N/m)
        r_mm   : Radius of the dropper nozzle (mm)
        rho    : Liquid density (kg/m^3)
        vol_m3 : Current volume of the hanging droplet (m^3)
    Returns:
        f_gamma : Maximum upward surface tension force (N)
        weight  : Downward gravitational force / weight (N)
        r_drop  : Equivalent spherical radius of the droplet (m)
        delta_p : Internal capillary pressure via Young-Laplace equation (Pa)
        mass    : Mass of the droplet (kg)
    """
    r_m = r_mm / 1000.0                               # Convert nozzle radius from mm to meters
    f_gamma = 2.0 * np.pi * r_m * gamma               # Tate's Law: F_gamma = 2 * pi * r * gamma
    mass = rho * vol_m3                               # Mass = Density * Volume
    weight = mass * G_ACCEL                           # Weight W = m * g (downward force)
    r_drop = ((3.0 * vol_m3) / (4.0 * np.pi)) ** (1.0 / 3.0)  # Sphere volume V = (4/3)*pi*R^3 solved for R
    delta_p = (2.0 * gamma) / max(r_drop, 1e-6)       # Young-Laplace: Delta_P = 2 * gamma / R
    return f_gamma, weight, r_drop, delta_p, mass


# ==============================================================================
# 3. DARK-MODE DASHBOARD LAYOUT
# ==============================================================================
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
fig = plt.figure(figsize=(13, 8.2), facecolor="#0f172a")
fig.canvas.manager.set_window_title("PHYS101L - Fluid Mechanics: Surface Tension & Water Droplets")
fig.suptitle("FLUID MECHANICS: Surface Tension – Formation of Water Droplets", color="#f8fafc", fontsize=14, fontweight="bold", y=0.97)

# Left: Animated Dropper & Droplet Formation
ax_drop = fig.add_axes([0.05, 0.24, 0.30, 0.67], facecolor="#1e293b")
# Middle: Force Balance Graph
ax_graph = fig.add_axes([0.41, 0.24, 0.33, 0.67], facecolor="#1e293b")
# Right: Live Physics Readout
ax_info = fig.add_axes([0.76, 0.24, 0.22, 0.67], facecolor="#0f172a")
ax_info.axis("off")

for ax in (ax_drop, ax_graph):
    for spine in ax.spines.values():
        spine.set_color("#475569")
    ax.tick_params(colors="#cbd5e1")
    ax.xaxis.label.set_color("#e2e8f0")
    ax.yaxis.label.set_color("#e2e8f0")

# ==============================================================================
# 4. INITIALIZE DROPPER, DROPLET, FORCE VECTORS & GRAPH
# ==============================================================================
ax_drop.set_xlim(-1.0, 1.0)
ax_drop.set_ylim(-2.2, 1.2)
ax_drop.set_xticks([])
ax_drop.set_yticks([])
ax_drop.set_title("Live Droplet Formation", color="#f8fafc", fontsize=12, fontweight="bold", pad=10)

# Dropper Nozzle & Water Surface Pool at bottom
nozzle_tube = Rectangle((-0.18, 0.65), 0.36, 0.55, facecolor="#64748b", edgecolor="#cbd5e1", lw=1.5)
nozzle_water = Rectangle((-0.14, 0.65), 0.28, 0.55, facecolor="#38bdf8", alpha=0.75)
pool_water = Rectangle((-1.0, -2.2), 2.0, 0.25, facecolor="#0284c7", alpha=0.55)
ax_drop.add_patch(nozzle_tube)
ax_drop.add_patch(nozzle_water)
ax_drop.add_patch(pool_water)

# Pendant / Falling Droplet
droplet_patch = Ellipse((0, 0.55), width=0.25, height=0.25, facecolor="#38bdf8", edgecolor="#bae6fd", lw=1.8, alpha=0.9)
ax_drop.add_patch(droplet_patch)

# Force Arrows (Surface Tension UP, Gravity DOWN)
arrow_tension = ax_drop.annotate(
    "", xy=(0.35, 0.90), xytext=(0.35, 0.55),
    arrowprops=dict(arrowstyle="->", color="#22d3ee", lw=2.5)
)
arrow_gravity = ax_drop.annotate(
    "", xy=(-0.35, 0.20), xytext=(-0.35, 0.55),
    arrowprops=dict(arrowstyle="->", color="#fb7185", lw=2.5)
)
lbl_tension = ax_drop.text(0.40, 0.72, "F_γ (Tension)", color="#22d3ee", fontsize=8.5, fontweight="bold")
lbl_gravity = ax_drop.text(-0.92, 0.35, "W = mg", color="#fb7185", fontsize=8.5, fontweight="bold")
state_badge = ax_drop.text(0, -1.85, "Status: Forming Droplet...", color="#fde047", fontsize=9.5, fontweight="bold", ha="center")

# Graph: Force vs. Time
line_fg, = ax_graph.plot([], [], color="#22d3ee", lw=2.4, ls="--", label="Max Surface Tension F_γ (mN)")
line_wt, = ax_graph.plot([], [], color="#fb7185", lw=2.4, label="Droplet Weight W = mg (mN)")
ax_graph.set_title("Force Balance (Detachment at W > F_γ)", color="#f8fafc", fontsize=11.5, fontweight="bold", pad=10)
ax_graph.set_xlabel("Time (s)", fontsize=10)
ax_graph.set_ylabel("Force (mN)", fontsize=10)
ax_graph.set_xlim(0, 10)
ax_graph.set_ylim(0, 1.5)
ax_graph.grid(True, linestyle=":", color="#334155", alpha=0.7)
ax_graph.legend(loc="upper left", fontsize=8.5, facecolor="#0f172a", edgecolor="#475569", labelcolor="#f8fafc")

info_text = ax_info.text(
    0.04, 0.98, "", transform=ax_info.transAxes,
    va="top", ha="left", fontsize=9.0, family="monospace", color="#e2e8f0",
    bbox=dict(boxstyle="round,pad=0.6", facecolor="#1e293b", edgecolor="#475569")
)

# ==============================================================================
# 5. "? GUIDE" OVERLAY PANEL (HIDDEN BY DEFAULT)
# ==============================================================================
GUIDE_TEXT = (
    "HOW IT WORKS & USER GUIDE\n"
    "==================================================\n"
    "1. THE MECHANICS (SURFACE TENSION):\n"
    "   • Water molecules attract each other (cohesion).\n"
    "   • Surface Tension (γ) pulls the droplet upward\n"
    "     along the nozzle rim:  F_γ = 2 · π · r · γ\n"
    "   • As water fills the droplet, Gravity (W = mg)\n"
    "     pulls downward. When W > F_γ, it detaches!\n"
    "   • Young-Laplace Pressure: ΔP = 2γ / R pulls\n"
    "     the falling droplet into a sphere.\n\n"
    "2. HOW TO USE THIS SIMULATOR:\n"
    "   • Adjust Surface Tension (γ) or click 'Soapy\n"
    "     Water' to see smaller drops detach faster.\n"
    "   • Adjust Nozzle Radius (r) to hold bigger drops.\n"
    "   • Watch the Force Graph: detachment happens\n"
    "     the instant the pink line crosses the cyan line!\n\n"
    "   [Click '? Guide' again to close this window]"
)

guide_overlay = fig.text(
    0.50, 0.56, GUIDE_TEXT,
    ha="center", va="center", fontsize=10, family="monospace", color="#f8fafc",
    bbox=dict(boxstyle="round,pad=1.0", facecolor="#0f172a", edgecolor="#38bdf8", lw=2.5),
    zorder=100, visible=False
)

# ==============================================================================
# 6. INTERACTIVE SLIDERS, PRESETS & "? GUIDE" BUTTON
# ==============================================================================
ax_gam  = fig.add_axes([0.16, 0.14, 0.36, 0.022], facecolor="#1e293b")
ax_rad  = fig.add_axes([0.16, 0.09, 0.36, 0.022], facecolor="#1e293b")
ax_flow = fig.add_axes([0.16, 0.04, 0.36, 0.022], facecolor="#1e293b")

slider_gamma = Slider(ax_gam,  "Surface Tension γ (N/m)", 0.020, 0.500, valinit=GAMMA_INIT, valstep=0.005, color="#22d3ee")
slider_rad   = Slider(ax_rad,  "Nozzle Radius r (mm)",    0.5,   3.0,   valinit=R_NOZZLE_INIT, valstep=0.1, color="#38bdf8")
slider_flow  = Slider(ax_flow, "Flow Rate (mL/s)",        0.005, 0.050, valinit=FLOW_INIT, valstep=0.005, color="#34d399")

for s in (slider_gamma, slider_rad, slider_flow):
    s.label.set_color("#e2e8f0")
    s.valtext.set_color("#f8fafc")

# Liquid Preset Buttons
ax_b_water = fig.add_axes([0.57, 0.13, 0.12, 0.04])
ax_b_soap  = fig.add_axes([0.70, 0.13, 0.12, 0.04])
ax_b_hot   = fig.add_axes([0.57, 0.08, 0.12, 0.04])
ax_b_merc  = fig.add_axes([0.70, 0.08, 0.12, 0.04])

# Control & "? Guide" Buttons
ax_b_pause = fig.add_axes([0.84, 0.13, 0.13, 0.04])
ax_b_reset = fig.add_axes([0.84, 0.08, 0.13, 0.04])
ax_b_guide = fig.add_axes([0.57, 0.03, 0.40, 0.04])

btn_water = Button(ax_b_water, "Pure Water", color="#1e293b", hovercolor="#334155")
btn_soap  = Button(ax_b_soap,  "Soapy Water", color="#1e293b", hovercolor="#334155")
btn_hot   = Button(ax_b_hot,   "Hot Water",  color="#1e293b", hovercolor="#334155")
btn_merc  = Button(ax_b_merc,  "Mercury",    color="#1e293b", hovercolor="#334155")
btn_pause = Button(ax_b_pause, "Pause / Play", color="#1e293b", hovercolor="#334155")
btn_reset = Button(ax_b_reset, "Reset",      color="#334155", hovercolor="#475569")
btn_guide = Button(ax_b_guide, "? Guide (Mechanics & How to Use)", color="#0369a1", hovercolor="#0284c7")

for b in (btn_water, btn_soap, btn_hot, btn_merc, btn_pause, btn_reset, btn_guide):
    b.label.set_color("#f8fafc")
    b.label.set_fontsize(8.5)
btn_guide.label.set_fontweight("bold")

current_rho = RHO_INIT
current_color = "#38bdf8"


def set_liquid(gamma_val, rho_val, color_hex):
    """Applies a liquid preset by updating density, droplet color, and slider value."""
    global current_rho, current_color
    current_rho = rho_val
    current_color = color_hex
    slider_gamma.set_val(gamma_val)
    nozzle_water.set_facecolor(color_hex)
    droplet_patch.set_facecolor(color_hex)


def toggle_pause(_):
    """Pauses or resumes the droplet animation."""
    global is_paused
    is_paused = not is_paused


def toggle_guide(_):
    """Toggles the on-screen '? Guide' mechanics and usage overlay."""
    global show_guide
    show_guide = not show_guide
    guide_overlay.set_visible(show_guide)
    fig.canvas.draw_idle()


def reset_all(_):
    """Resets all sliders, counters, and graph history back to initial Pure Water defaults."""
    global drop_count, sim_time, drop_vol, state
    set_liquid(GAMMA_INIT, RHO_INIT, "#38bdf8")
    slider_rad.reset()
    slider_flow.reset()
    drop_count = 0
    sim_time = 0.0
    drop_vol = 1e-9
    state = "GROWING"
    time_hist.clear()
    weight_hist.clear()
    fgamma_hist.clear()


btn_water.on_clicked(lambda _: set_liquid(0.0728, 998.0, "#38bdf8"))
btn_soap.on_clicked(lambda _: set_liquid(0.0250, 998.0, "#a7f3d0"))
btn_hot.on_clicked(lambda _: set_liquid(0.0589, 972.0, "#fb923c"))
btn_merc.on_clicked(lambda _: set_liquid(0.4860, 13546.0, "#cbd5e1"))
btn_pause.on_clicked(toggle_pause)
btn_reset.on_clicked(reset_all)
btn_guide.on_clicked(toggle_guide)

# ==============================================================================
# 7. ANIMATION LOOP
# ==============================================================================
def animate(_frame):
    global sim_time, drop_vol, state, fall_y, fall_vy, fall_radius_vis, drop_count

    gamma = slider_gamma.val
    r_mm = slider_rad.val
    flow_ml_s = slider_flow.val

    # Scale nozzle width visually
    nozzle_w = 0.16 * (r_mm / 1.5)
    nozzle_tube.set_x(-nozzle_w)
    nozzle_tube.set_width(2 * nozzle_w)
    nozzle_water.set_x(-nozzle_w * 0.78)
    nozzle_water.set_width(2 * nozzle_w * 0.78)

    dt = 0.04
    if not is_paused:
        sim_time += dt
        if state == "GROWING":
            drop_vol += (flow_ml_s * 1e-6) * dt
            f_gamma, weight, r_drop, delta_p, mass = compute_droplet_physics(gamma, r_mm, current_rho, drop_vol)

            # Visual size & elongation as weight approaches F_gamma
            ratio = min(weight / max(f_gamma, 1e-9), 1.15)
            vis_r = 0.12 + 0.24 * (ratio ** 0.45)
            stretch = 1.0 + 0.65 * ratio

            droplet_patch.set_center((0, 0.65 - (vis_r * stretch) / 2.0))
            droplet_patch.set_width(vis_r * 1.4)
            droplet_patch.set_height(vis_r * stretch)

            # Update Force Arrows
            arrow_tension.xy = (0.42, 0.65 + 0.45)
            arrow_tension.set_position((0.42, 0.65))
            arrow_gravity.xy = (-0.42, 0.65 - 0.55 * ratio)
            arrow_gravity.set_position((-0.42, 0.65))
            state_badge.set_text(f"Growing... ({ratio*100:.0f}% to detachment)")

            # Record history (in mN)
            time_hist.append(sim_time)
            weight_hist.append(weight * 1000.0)
            fgamma_hist.append(f_gamma * 1000.0)
            if len(time_hist) > 150:
                time_hist.pop(0)
                weight_hist.pop(0)
                fgamma_hist.pop(0)

            # Detachment condition (Tate's Law: W > F_gamma)
            if weight >= f_gamma:
                state = "FALLING"
                drop_count += 1
                fall_y = 0.65 - (vis_r * stretch) / 2.0
                fall_vy = 0.0
                fall_radius_vis = vis_r
        else:
            # Falling droplet pulled into a sphere by Young-Laplace pressure
            fall_vy += 4.5 * dt
            fall_y -= fall_vy * dt
            droplet_patch.set_center((0, fall_y))
            droplet_patch.set_width(fall_radius_vis * 1.2)
            droplet_patch.set_height(fall_radius_vis * 1.2)
            state_badge.set_text("DETACHED! Falling into pool...")

            f_gamma, weight, r_drop, delta_p, mass = compute_droplet_physics(gamma, r_mm, current_rho, drop_vol)
            if fall_y <= -1.95:
                state = "GROWING"
                drop_vol = 1e-9
    else:
        f_gamma, weight, r_drop, delta_p, mass = compute_droplet_physics(gamma, r_mm, current_rho, drop_vol)

    # Update Graph
    if len(time_hist) > 1:
        line_fg.set_data(time_hist, fgamma_hist)
        line_wt.set_data(time_hist, weight_hist)
        ax_graph.set_xlim(time_hist[0], max(time_hist[-1], time_hist[0] + 4.0))
        max_f = max(max(fgamma_hist), max(weight_hist), 0.5)
        ax_graph.set_ylim(0, max_f * 1.25)

    # Update Readout Panel
    summary = (
        f"SURFACE TENSION READOUT\n"
        f"{'-'*24}\n"
        f"Droplets Detached: {drop_count}\n\n"
        f"LIQUID & NOZZLE:\n"
        f"  γ   = {gamma:.4f} N/m\n"
        f"  ρ   = {current_rho:.0f} kg/m³\n"
        f"  r   = {r_mm:.1f} mm\n\n"
        f"DROPLET STATE:\n"
        f"  Vol = {drop_vol*1e6:.4f} mL\n"
        f"  R   = {r_drop*1000:.2f} mm\n"
        f"  ΔP  = {delta_p:.1f} Pa\n\n"
        f"FORCE BALANCE:\n"
        f"  F_γ = {f_gamma*1000:.3f} mN (UP)\n"
        f"  W   = {weight*1000:.3f} mN (DOWN)"
    )
    info_text.set_text(summary)
    return droplet_patch, line_fg, line_wt


anim = FuncAnimation(fig, animate, interval=35, blit=False, cache_frame_data=False)
plt.show()
