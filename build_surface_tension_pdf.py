"""Generates the complete PHYS101L PDF submission for Surface Tension - Water Droplets."""

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, Preformatted
)

OUTPUT_PDF = "PHYS101L_Surface_Tension_Submission.pdf"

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
story.append(Paragraph("<b>Topic: Fluid Mechanics – Surface Tension: Formation of Water Droplets</b>", subtitle_style))
story.append(Paragraph("<b>Student Name(s) / Group:</b> _________________________________________________ &nbsp;&nbsp; <b>Date:</b> December 2, 2026", body_style))
story.append(Spacer(1, 10))

# --- 1. TOPIC & PHYSICS PRINCIPLES ---
story.append(Paragraph("1. Selected Topic &amp; Physics Principles", h2_style))
story.append(Paragraph(
    "<b>Topic:</b> Fluid Mechanics – <b>Surface Tension &amp; Formation of Water Droplets</b> (Tate’s Law and Young-Laplace Equation).",
    body_style
))
story.append(Paragraph(
    "1. <b>Surface Tension &amp; Tate’s Law (Pendant Drop Detachment):</b> Cohesive forces between liquid molecules pull the "
    "hanging droplet upward along the nozzle rim with force F<sub>γ</sub> = 2·π·r·γ. As liquid fills the droplet, gravity "
    "(W = m·g = ρ·V·g) pulls downward. Detachment occurs when W &gt; F<sub>γ</sub>.<br/>"
    "2. <b>Young-Laplace Equation (Spherical Droplets):</b> Internal capillary pressure ΔP = 2·γ / R pulls the detached droplet "
    "into a sphere, minimizing surface area for a given volume.",
    body_style
))

# --- 2. VARIABLES TABLE ---
story.append(Paragraph("2. Variables and SI Units", h2_style))
var_data = [
    ["Symbol", "Quantity", "SI Unit"],
    ["γ", "Surface Tension (Pure Water: 0.0728 N/m)", "N/m"],
    ["r", "Nozzle / Dropper Radius", "m (or mm)"],
    ["R", "Equivalent Droplet Radius", "m (or mm)"],
    ["ρ", "Liquid Density (Water: 998 kg/m³)", "kg/m³"],
    ["V", "Droplet Volume", "m³ (or mL)"],
    ["F_γ", "Upward Surface Tension Force", "N (or mN)"],
    ["W", "Downward Droplet Weight (mg)", "N (or mN)"],
    ["ΔP", "Internal Laplace Pressure", "Pa"],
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
    "Developed in <b>Python</b> using <b>NumPy</b> and <b>Matplotlib</b> (FuncAnimation &amp; Widgets):",
    body_style
))
story.append(Paragraph(
    "• <b>Live Droplet Animation:</b> Shows a droplet growing at the nozzle tip, stretching under gravity, detaching when W &gt; F<sub>γ</sub>, and forming a sphere as it falls.<br/>"
    "• <b>Force Vectors &amp; Live Graph:</b> Draws upward F<sub>γ</sub> and downward W arrows alongside a real-time Force vs. Time graph.<br/>"
    "• <b>Interactive Controls &amp; ? Guide Button:</b> Sliders for γ, r, and Flow Rate; presets for Pure Water, Soapy Water, Hot Water, and Mercury; plus a <b>? Guide</b> button that opens an on-screen mechanics and usage guide.",
    body_style
))

# --- 4. ANALYSIS & REAL-LIFE APPLICATIONS ---
story.append(Paragraph("4. Analysis of Results &amp; Real-Life Applications", h2_style))
story.append(Paragraph(
    "• <b>Effect of Lowering Surface Tension (Soapy Water):</b> Soap reduces γ, lowering F<sub>γ</sub> so smaller droplets detach much faster.<br/>"
    "• <b>Effect of Nozzle Radius (r):</b> A wider nozzle increases F<sub>γ</sub> = 2πrγ, allowing larger droplets to form before falling.<br/>"
    "• <b>Real-Life Applications:</b> Raindrop formation, medical IV/eye droppers, inkjet printers, and how soap/detergents break surface tension to clean.<br/>"
    "• <b>Multimedia &amp; SDG Integration:</b> Makes molecular cohesion and capillary forces visually intuitive (SDG 4, SDG 10, SDG 17).",
    body_style
))

# --- 5. SCREENSHOT ---
story.append(Paragraph("5. Simulation Screenshot", h2_style))
story.append(Image("surface_tension_preview.png", width=6.7 * inch, height=4.22 * inch))
story.append(Paragraph("<i>Figure 1: Live Surface Tension &amp; Water Droplet Formation Dashboard.</i>", body_style))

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
story.append(Paragraph("7. Complete Python Source Code (surface_tension_droplet_sim.py)", h2_style))
with open("surface_tension_droplet_sim.py", "r", encoding="utf-8") as f:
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
