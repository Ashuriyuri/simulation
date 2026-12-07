"""Generates the complete PHYS101L PDF submission using ReportLab."""

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, Preformatted
)

OUTPUT_PDF = "PHYS101L_Carnot_Engine_Submission.pdf"

doc = SimpleDocTemplate(
    OUTPUT_PDF,
    pagesize=letter,
    leftMargin=0.75 * inch,
    rightMargin=0.75 * inch,
    topMargin=0.7 * inch,
    bottomMargin=0.7 * inch,
)

styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    "CustomTitle", parent=styles["Title"], fontSize=18, leading=22, textColor=colors.HexColor("#0f172a"), spaceAfter=6
)
subtitle_style = ParagraphStyle(
    "Subtitle", parent=styles["Normal"], fontSize=11, leading=14, textColor=colors.HexColor("#334155"), spaceAfter=14
)
h2_style = ParagraphStyle(
    "H2", parent=styles["Heading2"], fontSize=13, leading=16, textColor=colors.HexColor("#1e3a8a"), spaceBefore=10, spaceAfter=6
)
body_style = ParagraphStyle(
    "Body", parent=styles["Normal"], fontSize=10, leading=14, spaceAfter=6
)
code_style = ParagraphStyle(
    "Code", fontName="Courier", fontSize=7.2, leading=9.2, textColor=colors.HexColor("#0f172a")
)

story = []

# --- HEADER ---
story.append(Paragraph("PHYS101L (5648) – Written and Practical Laboratory Exam", title_style))
story.append(Paragraph("<b>Topic: Thermodynamics – Carnot Heat Engine &amp; P-V Cycle Simulator</b>", subtitle_style))
story.append(Paragraph("<b>Student Name(s) / Group:</b> _________________________________________________ &nbsp;&nbsp; <b>Date:</b> December 2, 2026", body_style))
story.append(Spacer(1, 10))

# --- 1. TOPIC & PHYSICS PRINCIPLES ---
story.append(Paragraph("1. Selected Topic &amp; Physics Principles", h2_style))
story.append(Paragraph(
    "<b>Topic:</b> Thermodynamics – First and Second Laws of Thermodynamics, Ideal Gas Law, and the <b>Carnot Heat Engine Cycle</b>.",
    body_style
))
story.append(Paragraph(
    "The Carnot cycle represents the most efficient possible heat engine operating between a hot reservoir (T<sub>H</sub>) "
    "and a cold reservoir (T<sub>C</sub>). It consists of four reversible thermodynamic strokes:",
    body_style
))
story.append(Paragraph(
    "1. <b>Isothermal Expansion (T<sub>H</sub> constant):</b> P·V = constant; heat absorbed Q<sub>in</sub> = n·R·T<sub>H</sub>·ln(V<sub>2</sub>/V<sub>1</sub>).<br/>"
    "2. <b>Adiabatic Expansion (Q = 0):</b> P·V<sup>γ</sup> = constant; gas cools from T<sub>H</sub> to T<sub>C</sub>.<br/>"
    "3. <b>Isothermal Compression (T<sub>C</sub> constant):</b> P·V = constant; heat rejected Q<sub>out</sub> = n·R·T<sub>C</sub>·ln(V<sub>3</sub>/V<sub>4</sub>).<br/>"
    "4. <b>Adiabatic Compression (Q = 0):</b> P·V<sup>γ</sup> = constant; gas warms from T<sub>C</sub> back to T<sub>H</sub>.",
    body_style
))
story.append(Paragraph(
    "<b>Ideal Gas Law:</b> P·V = n·R·T &nbsp;&nbsp;|&nbsp;&nbsp; "
    "<b>Net Work:</b> W<sub>net</sub> = Q<sub>in</sub> - Q<sub>out</sub> &nbsp;&nbsp;|&nbsp;&nbsp; "
    "<b>Carnot Efficiency:</b> η = 1 - (T<sub>C</sub> / T<sub>H</sub>)",
    body_style
))

# --- VARIABLES TABLE ---
story.append(Paragraph("2. Variables and SI Units", h2_style))
var_data = [
    ["Symbol", "Quantity", "SI Unit"],
    ["P", "Gas Pressure", "Pa or kPa"],
    ["V", "Cylinder Volume", "m³"],
    ["T_H, T_C", "Hot and Cold Reservoir Temperatures", "K (Kelvin)"],
    ["n", "Number of Moles (1.0 mol)", "mol"],
    ["R", "Universal Gas Constant (8.314)", "J / (mol·K)"],
    ["γ", "Heat Capacity Ratio (5/3, monatomic gas)", "dimensionless"],
    ["Q_in, Q_out", "Heat Absorbed / Heat Rejected", "J or kJ"],
    ["W_net", "Net Mechanical Work Output", "J or kJ"],
    ["η", "Carnot Thermal Efficiency", "%"],
]
var_table = Table(var_data, colWidths=[1.2 * inch, 3.6 * inch, 1.8 * inch])
var_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e3a8a")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 9),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
    ("PADDING", (0, 0), (-1, -1), 5),
]))
story.append(var_table)
story.append(Spacer(1, 8))

# --- 3. PROGRAMMING PROCESS ---
story.append(Paragraph("3. Programming Process &amp; Visual Features", h2_style))
story.append(Paragraph(
    "Developed in <b>Python</b> using <b>NumPy</b> and <b>Matplotlib</b> (FuncAnimation &amp; Widgets). "
    "The simulation synchronizes a mechanical piston, crankshaft, and spinning flywheel with a live P-V indicator diagram:",
    body_style
))
story.append(Paragraph(
    "• <b>Spinning Flywheel &amp; Piston:</b> Piston motion drives a rotating flywheel whose speed scales with thermal efficiency (η).<br/>"
    "• <b>Temperature-Reactive Gas Particles:</b> Particles glow red/orange and move faster at high temperatures, and turn blue and slow down when cooled.<br/>"
    "• <b>Live P-V Diagram:</b> Color-codes all 4 strokes, shades the enclosed Net Work (W<sub>net</sub>) area, and tracks the current state with a moving dot.<br/>"
    "• <b>Interactive Controls &amp; Presets:</b> Sliders for T<sub>H</sub>, T<sub>C</sub>, V<sub>2</sub>, and Demo Speed; presets for Steam Engine, Car Engine, Space/Cryo, and Overdrive; plus Pause/Play, Next Stroke, and Reset.",
    body_style
))

# --- 4. ANALYSIS & REAL-LIFE APPLICATIONS ---
story.append(Paragraph("4. Analysis of Results &amp; Real-Life Applications", h2_style))
story.append(Paragraph(
    "• <b>Effect of Temperature Difference:</b> Increasing T<sub>H</sub> or decreasing T<sub>C</sub> widens the P-V loop, increasing Net Work (W<sub>net</sub>) and raising Carnot Efficiency (η).<br/>"
    "• <b>Effect of Expansion Volume (V<sub>2</sub>):</b> Increasing V<sub>2</sub> increases Q<sub>in</sub> and total work output per cycle.<br/>"
    "• <b>Real-Life Applications:</b> Steam power plants, internal combustion car engines, geothermal turbines, and refrigerators/heat pumps (reverse Carnot cycle).<br/>"
    "• <b>Multimedia &amp; SDG Integration:</b> Converts abstract thermodynamic equations into an interactive visual dashboard (SDG 4: Quality Education, SDG 10: Reduced Inequalities, SDG 17: Partnerships).",
    body_style
))

# --- 5. SCREENSHOT ---
story.append(Paragraph("5. Simulation Screenshot", h2_style))
story.append(Image("carnot_preview.png", width=6.7 * inch, height=4.22 * inch))
story.append(Paragraph("<i>Figure 1: Live Carnot Heat Engine Dashboard showing the Piston/Flywheel, P-V Diagram, and Performance Readout.</i>", body_style))

# --- 6. REFERENCES ---
story.append(Paragraph("6. List of References", h2_style))
story.append(Paragraph(
    "1. Halliday, D., Resnick, R., &amp; Walker, J. (2018). <i>Fundamentals of Physics</i> (11th ed.). Wiley.<br/>"
    "2. Young, H. D., &amp; Freedman, R. A. (2020). <i>University Physics with Modern Physics</i> (15th ed.). Pearson.<br/>"
    "3. Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. <i>Computing in Science &amp; Engineering</i>, 9(3), 90–95.",
    body_style
))

# --- 7. COMPLETE SOURCE CODE ---
story.append(PageBreak())
story.append(Paragraph("7. Complete Python Source Code (carnot_engine_sim.py)", h2_style))
with open("carnot_engine_sim.py", "r", encoding="utf-8") as f:
    code_text = f.read()
story.append(Preformatted(code_text, code_style))

# --- 8. PERFORMANCE RUBRIC (LAST PAGE) ---
story.append(PageBreak())
story.append(Paragraph("UM Perform – Physics Coding and Simulation Rubric", h2_style))
story.append(Paragraph("<b>Last Name(s):</b> ___________________________________________________________________", body_style))
story.append(Spacer(1, 6))

rubric_data = [
    ["Criteria", "Excellent (4)", "Very Satisfactory (3)", "Satisfactory (2)", "Needs Improvement (1)", "Pts", "Score"],
    ["1. Scientific\nAccuracy", "Complete & accurate understanding of physics concepts & equations.", "Accurate understanding with minor errors.", "Basic understanding with some conceptual/calc errors.", "Limited understanding with major scientific errors.", "25", ""],
    ["2. Code\nFunctionality", "Runs smoothly, produces correct results, functions as intended.", "Works with minor technical issues.", "Works partially with noticeable issues.", "Does not function properly or wrong results.", "20", ""],
    ["3. Design &\nVisualization", "Clear, organized, engaging visuals, graphs, labels, animations.", "Appropriate visuals & labels with minor improvements needed.", "Visuals present but lack clarity or detail.", "Visuals unclear, incomplete, or inappropriate.", "15", ""],
    ["4. Creativity &\nInnovation", "Original, creative, innovative approach.", "Shows creativity and some unique features.", "Limited creativity; basic presentation.", "Little creativity or originality.", "10", ""],
    ["5. Analysis &\nInterpretation", "Clearly explains results & variable effects.", "Explains results with minor gaps.", "Basic explanations; lacks analysis.", "Little or incorrect interpretation.", "10", ""],
    ["6. Real-Life\nApplication", "Effectively connects physics to practical & program contexts.", "Relevant real-life & program connection.", "Limited connection to real-life or program.", "No clear real-life or program connection.", "10", ""],
    ["7. Presentation &\nDocumentation", "Presents clearly, explains code & physics, complete docs & refs.", "Clear presentation with minor missing doc details.", "Adequate presentation with incomplete docs.", "Unclear presentation & missing docs.", "10", ""],
    ["TOTAL", "", "", "", "", "100", ""],
]
rubric_table = Table(rubric_data, colWidths=[1.05*inch, 1.35*inch, 1.25*inch, 1.15*inch, 1.10*inch, 0.45*inch, 0.55*inch])
rubric_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e3a8a")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 7.5),
    ("LEADING", (0, 0), (-1, -1), 9.5),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#475569")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ALIGN", (5, 0), (6, -1), "CENTER"),
    ("PADDING", (0, 0), (-1, -1), 4),
]))
story.append(rubric_table)

doc.build(story)
print("PDF_CREATED:", OUTPUT_PDF)
