"""
Carnot Heat Engine & Thermodynamic Cycle Simulator (Interactive Demo Edition)
============================================================================
Course: PHYS101L - Physics Laboratory
Topic: Thermodynamics - First & Second Laws, Carnot Cycle, P-V Diagram

Interactive & Fun Demo Features:
- Spinning Flywheel & Crankshaft mechanically linked to the Piston!
- Temperature-reactive Gas Particles (hot = fast orange/red, cold = slow blue)
- Shaded Net Work (W_net) area inside the live P-V Indicator Diagram
- Real-World Engine Presets: Steam Engine, Car Engine, Cryo/Space, Overdrive!
- Speed Slider (Slow-Mo to Turbo), Pause/Play, Step-by-Stroke, and Reset!

Physics Equations:
1. Ideal Gas Law:               P * V = n * R * T
2. Isothermal Process:          P * V = const  =>  W = n * R * T * ln(V_f / V_i)
3. Adiabatic Process (Q = 0):   P * V^gamma = const   (gamma = 5/3)
4. Carnot Thermal Efficiency:   eta = 1 - (T_C / T_H)
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider, Button
from matplotlib.patches import Rectangle, Circle

# ==============================================================================
# 1. INITIAL THERMODYNAMIC PARAMETERS (SI UNITS)
# ==============================================================================
N_MOLES = 1.0           # Number of moles of ideal gas (mol)
R_GAS = 8.314           # Universal gas constant (J / mol*K)
GAMMA = 5.0 / 3.0       # Heat capacity ratio (monatomic ideal gas)

TH_INIT = 650.0         # Hot reservoir temperature (K)
TC_INIT = 300.0         # Cold reservoir temperature (K)
V1_INIT = 0.010         # Minimum volume at start of expansion (m^3)
V2_INIT = 0.025         # Volume after isothermal expansion (m^3)

is_paused = False
cycle_idx = 0.0
flywheel_angle = 0.0
N_STEPS_PER_STROKE = 35
TOTAL_STEPS = 4 * N_STEPS_PER_STROKE

# ==============================================================================
# 2. CARNOT CYCLE PHYSICS ENGINE
# ==============================================================================
def compute_carnot_cycle(t_h, t_c, v1, v2):
    """Computes (V, P, T, stroke_id) arrays for all 4 strokes of the Carnot cycle."""
    v3 = v2 * (t_h / t_c) ** (1.0 / (GAMMA - 1.0))
    v4 = v1 * (t_h / t_c) ** (1.0 / (GAMMA - 1.0))

    # Stroke 1: Isothermal Expansion (V1 -> V2 at T_H)
    v_s1 = np.linspace(v1, v2, N_STEPS_PER_STROKE, endpoint=False)
    p_s1 = (N_MOLES * R_GAS * t_h) / v_s1
    t_s1 = np.full_like(v_s1, t_h)

    # Stroke 2: Adiabatic Expansion (V2 -> V3, T_H -> T_C)
    v_s2 = np.linspace(v2, v3, N_STEPS_PER_STROKE, endpoint=False)
    p2 = (N_MOLES * R_GAS * t_h) / v2
    p_s2 = p2 * (v2 / v_s2) ** GAMMA
    t_s2 = (p_s2 * v_s2) / (N_MOLES * R_GAS)

    # Stroke 3: Isothermal Compression (V3 -> V4 at T_C)
    v_s3 = np.linspace(v3, v4, N_STEPS_PER_STROKE, endpoint=False)
    p_s3 = (N_MOLES * R_GAS * t_c) / v_s3
    t_s3 = np.full_like(v_s3, t_c)

    # Stroke 4: Adiabatic Compression (V4 -> V1, T_C -> T_H)
    v_s4 = np.linspace(v4, v1, N_STEPS_PER_STROKE, endpoint=False)
    p4 = (N_MOLES * R_GAS * t_c) / v4
    p_s4 = p4 * (v4 / v_s4) ** GAMMA
    t_s4 = (p_s4 * v_s4) / (N_MOLES * R_GAS)

    V = np.concatenate([v_s1, v_s2, v_s3, v_s4])
    P = np.concatenate([p_s1, p_s2, p_s3, p_s4])
    T = np.concatenate([t_s1, t_s2, t_s3, t_s4])
    strokes = np.concatenate([
        np.full(N_STEPS_PER_STROKE, 1),
        np.full(N_STEPS_PER_STROKE, 2),
        np.full(N_STEPS_PER_STROKE, 3),
        np.full(N_STEPS_PER_STROKE, 4),
    ])

    q_in = N_MOLES * R_GAS * t_h * np.log(v2 / v1)
    q_out = N_MOLES * R_GAS * t_c * np.log(v3 / v4)
    w_net = q_in - q_out
    eta = 1.0 - (t_c / t_h)

    return V, P, T, strokes, q_in, q_out, w_net, eta


# ==============================================================================
# 3. DARK-MODE DASHBOARD SETUP
# ==============================================================================
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
fig = plt.figure(figsize=(13, 8.2), facecolor="#0f172a")
fig.canvas.manager.set_window_title("PHYS101L - Thermodynamics: Carnot Heat Engine Simulator")
fig.suptitle("THERMODYNAMICS: Carnot Heat Engine & P-V Cycle Simulator", color="#f8fafc", fontsize=14, fontweight="bold", y=0.97)

# Left: Animated Piston-Cylinder + Spinning Flywheel
ax_eng = fig.add_axes([0.04, 0.25, 0.30, 0.67], facecolor="#1e293b")
# Middle: Live P-V Diagram
ax_pv = fig.add_axes([0.40, 0.25, 0.34, 0.67], facecolor="#1e293b")
# Right: Live Thermodynamic Readout
ax_info = fig.add_axes([0.76, 0.25, 0.22, 0.67], facecolor="#0f172a")
ax_info.axis("off")

for ax in (ax_eng, ax_pv):
    for spine in ax.spines.values():
        spine.set_color("#475569")
    ax.tick_params(colors="#cbd5e1")
    ax.xaxis.label.set_color("#e2e8f0")
    ax.yaxis.label.set_color("#e2e8f0")

# ==============================================================================
# 4. INITIALIZE ENGINE, FLYWHEEL, GAS PARTICLES & P-V DIAGRAM
# ==============================================================================
V_arr, P_arr, T_arr, stroke_arr, q_in, q_out, w_net, eta = compute_carnot_cycle(
    TH_INIT, TC_INIT, V1_INIT, V2_INIT
)

ax_eng.set_xlim(-1.25, 1.25)
ax_eng.set_ylim(-0.25, 4.1)
ax_eng.set_xticks([])
ax_eng.set_yticks([])
ax_eng.set_title("Heat Engine + Flywheel", color="#f8fafc", fontsize=12, fontweight="bold", pad=10)

# Cylinder walls
ax_eng.plot([-0.75, -0.75, 0.75, 0.75], [2.45, 0.2, 0.2, 2.45], color="#94a3b8", lw=4)
reservoir_patch = Rectangle((-0.75, 0.03), 1.5, 0.17, facecolor="#ef4444", alpha=0.9)
ax_eng.add_patch(reservoir_patch)
reservoir_label = ax_eng.text(0, 0.115, "HOT RESERVOIR", color="white", fontsize=8.5, fontweight="bold", ha="center", va="center")

# Gas & Piston
gas_patch = Rectangle((-0.72, 0.22), 1.44, 1.0, facecolor="#ef4444", alpha=0.35)
piston_head = Rectangle((-0.72, 1.22), 1.44, 0.18, facecolor="#cbd5e1", edgecolor="#475569", lw=1.5)
ax_eng.add_patch(gas_patch)
ax_eng.add_patch(piston_head)

# Spinning Flywheel at top (center = (0, 3.25))
FLYWHEEL_CY = 3.25
FLYWHEEL_R = 0.62
flywheel_rim = Circle((0, FLYWHEEL_CY), FLYWHEEL_R, facecolor="#0f172a", edgecolor="#38bdf8", lw=3.5)
flywheel_hub = Circle((0, FLYWHEEL_CY), 0.10, facecolor="#f8fafc", edgecolor="#38bdf8", lw=1.5, zorder=5)
ax_eng.add_patch(flywheel_rim)
ax_eng.add_patch(flywheel_hub)

spoke_1, = ax_eng.plot([], [], color="#64748b", lw=2.5)
spoke_2, = ax_eng.plot([], [], color="#64748b", lw=2.5)
crank_pin, = ax_eng.plot([], [], marker="o", markersize=8, color="#facc15", zorder=6)
piston_rod, = ax_eng.plot([], [], color="#cbd5e1", lw=4, zorder=4)

# Temperature-reactive gas particles
rng = np.random.default_rng(101)
NUM_GAS = 50
gas_px = rng.uniform(-0.66, 0.66, NUM_GAS)
gas_py_norm = rng.uniform(0.05, 0.95, NUM_GAS)
gas_scatter = ax_eng.scatter(gas_px, 0.22 + gas_py_norm * 1.0, c=np.full(NUM_GAS, TH_INIT), cmap="coolwarm", vmin=200, vmax=900, s=32, alpha=0.9)

# P-V Diagram
pv_s1, = ax_pv.plot([], [], color="#ef4444", lw=2.6, label="1. Isothermal Exp (T_H)")
pv_s2, = ax_pv.plot([], [], color="#f59e0b", lw=2.6, label="2. Adiabatic Exp")
pv_s3, = ax_pv.plot([], [], color="#38bdf8", lw=2.6, label="3. Isothermal Comp (T_C)")
pv_s4, = ax_pv.plot([], [], color="#a855f7", lw=2.6, label="4. Adiabatic Comp")
pv_fill = None
pv_dot, = ax_pv.plot([], [], marker="o", markersize=11, color="#ffffff", markeredgecolor="#0f172a", markeredgewidth=1.8, zorder=10)
work_label = ax_pv.text(0.5, 0.45, "", transform=ax_pv.transAxes, color="#fde047", fontsize=10, fontweight="bold", ha="center", alpha=0.9)

ax_pv.set_title("Live Carnot P-V Diagram (Area = Work)", color="#f8fafc", fontsize=12, fontweight="bold", pad=10)
ax_pv.set_xlabel("Volume V (m³)", fontsize=10)
ax_pv.set_ylabel("Pressure P (kPa)", fontsize=10)
ax_pv.grid(True, linestyle=":", color="#334155", alpha=0.7)
ax_pv.legend(loc="upper right", fontsize=8, facecolor="#0f172a", edgecolor="#475569", labelcolor="#f8fafc")

info_text = ax_info.text(
    0.04, 0.98, "", transform=ax_info.transAxes,
    va="top", ha="left", fontsize=9.0, family="monospace", color="#e2e8f0",
    bbox=dict(boxstyle="round,pad=0.6", facecolor="#1e293b", edgecolor="#475569")
)

# ==============================================================================
# 5. INTERACTIVE SLIDERS, PRESETS & DEMO CONTROLS
# ==============================================================================
ax_th  = fig.add_axes([0.15, 0.15, 0.36, 0.022], facecolor="#1e293b")
ax_tc  = fig.add_axes([0.15, 0.11, 0.36, 0.022], facecolor="#1e293b")
ax_v2  = fig.add_axes([0.15, 0.07, 0.36, 0.022], facecolor="#1e293b")
ax_spd = fig.add_axes([0.15, 0.03, 0.36, 0.022], facecolor="#1e293b")

slider_th  = Slider(ax_th,  "Hot Temp T_H (K)", 450.0, 900.0, valinit=TH_INIT, valstep=10.0, color="#ef4444")
slider_tc  = Slider(ax_tc,  "Cold Temp T_C (K)", 200.0, 400.0, valinit=TC_INIT, valstep=10.0, color="#38bdf8")
slider_v2  = Slider(ax_v2,  "Expansion V2 (m³)", 0.015, 0.040, valinit=V2_INIT, valstep=0.001, color="#34d399")
slider_spd = Slider(ax_spd, "Demo Speed", 0.2, 3.0, valinit=1.0, valstep=0.1, color="#facc15")

for s in (slider_th, slider_tc, slider_v2, slider_spd):
    s.label.set_color("#e2e8f0")
    s.valtext.set_color("#f8fafc")

# Preset Buttons (Real-world engines)
ax_b_steam = fig.add_axes([0.56, 0.13, 0.13, 0.04])
ax_b_car   = fig.add_axes([0.70, 0.13, 0.13, 0.04])
ax_b_cryo  = fig.add_axes([0.56, 0.08, 0.13, 0.04])
ax_b_over  = fig.add_axes([0.70, 0.08, 0.13, 0.04])

# Playback Buttons
ax_b_pause = fig.add_axes([0.85, 0.13, 0.13, 0.04])
ax_b_step  = fig.add_axes([0.85, 0.08, 0.13, 0.04])
ax_b_reset = fig.add_axes([0.56, 0.03, 0.42, 0.04])

btn_steam = Button(ax_b_steam, "Steam Engine", color="#1e293b", hovercolor="#334155")
btn_car   = Button(ax_b_car,   "Car Engine",   color="#1e293b", hovercolor="#334155")
btn_cryo  = Button(ax_b_cryo,  "Space / Cryo", color="#1e293b", hovercolor="#334155")
btn_over  = Button(ax_b_over,  "Overdrive!",   color="#7f1d1d", hovercolor="#991b1b")
btn_pause = Button(ax_b_pause, "Pause / Play", color="#1e293b", hovercolor="#334155")
btn_step  = Button(ax_b_step,  "Next Stroke",  color="#1e293b", hovercolor="#334155")
btn_reset = Button(ax_b_reset, "Reset All",    color="#334155", hovercolor="#475569")

for b in (btn_steam, btn_car, btn_cryo, btn_over, btn_pause, btn_step, btn_reset):
    b.label.set_color("#f8fafc")
    b.label.set_fontsize(8.5)


def update_cycle(_=None):
    global V_arr, P_arr, T_arr, stroke_arr, q_in, q_out, w_net, eta, pv_fill
    th = slider_th.val
    tc = min(slider_tc.val, th - 50.0)
    v2 = slider_v2.val

    V_arr, P_arr, T_arr, stroke_arr, q_in, q_out, w_net, eta = compute_carnot_cycle(th, tc, V1_INIT, v2)

    pv_s1.set_data(V_arr[stroke_arr == 1], P_arr[stroke_arr == 1] / 1000.0)
    pv_s2.set_data(V_arr[stroke_arr == 2], P_arr[stroke_arr == 2] / 1000.0)
    pv_s3.set_data(V_arr[stroke_arr == 3], P_arr[stroke_arr == 3] / 1000.0)
    pv_s4.set_data(V_arr[stroke_arr == 4], P_arr[stroke_arr == 4] / 1000.0)

    if pv_fill is not None:
        pv_fill.remove()
    pv_fill = ax_pv.fill(V_arr, P_arr / 1000.0, color="#fde047", alpha=0.12)[0]
    work_label.set_text(f"W_net = {w_net/1000:.2f} kJ")

    ax_pv.set_xlim(min(V_arr) * 0.8, max(V_arr) * 1.15)
    ax_pv.set_ylim(0, max(P_arr) / 1000.0 * 1.15)
    fig.canvas.draw_idle()


def set_preset(th, tc, v2):
    slider_th.set_val(th)
    slider_tc.set_val(tc)
    slider_v2.set_val(v2)


def toggle_pause(_):
    global is_paused
    is_paused = not is_paused


def step_stroke(_):
    global is_paused, cycle_idx
    is_paused = True
    current_stroke = int(cycle_idx) // N_STEPS_PER_STROKE
    cycle_idx = ((current_stroke + 1) % 4) * N_STEPS_PER_STROKE


def reset_all(_):
    slider_th.reset()
    slider_tc.reset()
    slider_v2.reset()
    slider_spd.reset()


slider_th.on_changed(update_cycle)
slider_tc.on_changed(update_cycle)
slider_v2.on_changed(update_cycle)

btn_steam.on_clicked(lambda _: set_preset(500.0, 300.0, 0.020))
btn_car.on_clicked(lambda _: set_preset(850.0, 320.0, 0.028))
btn_cryo.on_clicked(lambda _: set_preset(450.0, 200.0, 0.022))
btn_over.on_clicked(lambda _: set_preset(900.0, 200.0, 0.040))
btn_pause.on_clicked(toggle_pause)
btn_step.on_clicked(step_stroke)
btn_reset.on_clicked(reset_all)

# ==============================================================================
# 6. ANIMATION LOOP
# ==============================================================================
def animate(_frame):
    global cycle_idx, flywheel_angle
    spd = slider_spd.val
    if not is_paused:
        cycle_idx = (cycle_idx + spd) % TOTAL_STEPS
        # Flywheel spins faster when efficiency & speed are higher
        flywheel_angle += 0.12 * spd * (0.5 + eta)

    idx = int(cycle_idx)
    v_curr = V_arr[idx]
    p_curr = P_arr[idx]
    t_curr = T_arr[idx]
    s_curr = stroke_arr[idx]

    # Map volume V to piston height inside cylinder [0.4, 1.85]
    v_min, v_max = min(V_arr), max(V_arr)
    norm_h = (v_curr - v_min) / max(1e-6, (v_max - v_min))
    gas_height = 0.4 + norm_h * 1.45
    piston_top_y = 0.40 + gas_height

    gas_patch.set_height(gas_height)
    piston_head.set_y(0.22 + gas_height)

    # Update Flywheel spokes & Crankpin
    r_pin = 0.42
    pin_x = r_pin * np.cos(flywheel_angle)
    pin_y = FLYWHEEL_CY + r_pin * np.sin(flywheel_angle)
    crank_pin.set_data([pin_x], [pin_y])
    piston_rod.set_data([0, pin_x], [piston_top_y, pin_y])

    s1x = [-FLYWHEEL_R * np.cos(flywheel_angle), FLYWHEEL_R * np.cos(flywheel_angle)]
    s1y = [FLYWHEEL_CY - FLYWHEEL_R * np.sin(flywheel_angle), FLYWHEEL_CY + FLYWHEEL_R * np.sin(flywheel_angle)]
    s2x = [-FLYWHEEL_R * np.cos(flywheel_angle + np.pi/2), FLYWHEEL_R * np.cos(flywheel_angle + np.pi/2)]
    s2y = [FLYWHEEL_CY - FLYWHEEL_R * np.sin(flywheel_angle + np.pi/2), FLYWHEEL_CY + FLYWHEEL_R * np.sin(flywheel_angle + np.pi/2)]
    spoke_1.set_data(s1x, s1y)
    spoke_2.set_data(s2x, s2y)

    # Update reservoir & gas colors based on stroke
    if s_curr == 1:
        reservoir_patch.set_facecolor("#ef4444")
        reservoir_label.set_text("HOT RESERVOIR (Q_in)")
        gas_patch.set_facecolor("#ef4444")
        stroke_name = "1. Isothermal Exp."
    elif s_curr == 2:
        reservoir_patch.set_facecolor("#475569")
        reservoir_label.set_text("INSULATED (Q = 0)")
        gas_patch.set_facecolor("#f59e0b")
        stroke_name = "2. Adiabatic Exp."
    elif s_curr == 3:
        reservoir_patch.set_facecolor("#38bdf8")
        reservoir_label.set_text("COLD RESERVOIR (Q_out)")
        gas_patch.set_facecolor("#38bdf8")
        stroke_name = "3. Isothermal Comp."
    else:
        reservoir_patch.set_facecolor("#475569")
        reservoir_label.set_text("INSULATED (Q = 0)")
        gas_patch.set_facecolor("#a855f7")
        stroke_name = "4. Adiabatic Comp."

    # Particle jitter scales with temperature (hotter = faster)
    jitter_scale = 0.015 + 0.045 * ((t_curr - 200.0) / 700.0)
    jitter_x = np.clip(gas_px + rng.normal(0, jitter_scale, NUM_GAS), -0.68, 0.68)
    gas_scatter.set_offsets(np.column_stack((jitter_x, 0.22 + gas_py_norm * gas_height)))
    gas_scatter.set_array(np.full(NUM_GAS, t_curr))

    pv_dot.set_data([v_curr], [p_curr / 1000.0])

    summary = (
        f"CARNOT ENGINE READOUT\n"
        f"{'-'*23}\n"
        f"Stroke:\n  {stroke_name}\n\n"
        f"LIVE STATE:\n"
        f"  V = {v_curr:.4f} m³\n"
        f"  P = {p_curr/1000:.1f} kPa\n"
        f"  T = {t_curr:.1f} K\n\n"
        f"PERFORMANCE:\n"
        f"  T_H   = {slider_th.val:.0f} K\n"
        f"  T_C   = {slider_tc.val:.0f} K\n"
        f"  Q_in  = {q_in/1000:.2f} kJ\n"
        f"  Q_out = {q_out/1000:.2f} kJ\n"
        f"  W_net = {w_net/1000:.2f} kJ\n\n"
        f"Efficiency (η):\n"
        f"  {eta*100:.1f} %"
    )
    info_text.set_text(summary)
    return gas_patch, piston_head, piston_rod, gas_scatter, pv_dot


update_cycle()
anim = FuncAnimation(fig, animate, interval=30, blit=False, cache_frame_data=False)
plt.show()
