import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

os.makedirs("reports", exist_ok=True)

SLIDES = [
    ("1. The Capital Allocation Dilemma", "Where should we test fleet upgrade dollars to reduce passenger dissatisfaction?", [
        ("The Budget Choice", "Physical cabin seat overhauls cost $25M–$50M fleet-wide, while high-speed Wi-Fi and mobile boarding upgrades cost $6M–$8M."),
        ("Scenario Revenue Benchmark", "Using BTS industry averages ($450 round-trip fare across 4 annual trips), illustrative repeat flyer value is modeled at ~$1,800/year."),
        ("Dissatisfaction Segment", "In our 20,781-passenger test group, 11,403 flyers reported neutral or dissatisfied experiences (~$20.5M modeled annual exposure)."),
        ("The Core Question", "Is stated passenger dissatisfaction most strongly tied to seat padding, or to digital and operational friction?")
    ], None),
    ("2. What Customer Information We Examined", "Combining post-flight survey ratings with unprompted public airline reviews", [
        ("124,685 Flight Surveys", "Analyzed passenger satisfaction across 23 journey touchpoints—from online booking and gate boarding to Wi-Fi, seat comfort, and delays."),
        ("Unprompted Customer Reviews", "Examined written public airline reviews to verify what flyers complain about in their own words outside survey scales."),
        ("Observed vs. Modeled Split", "Separated directly measured survey satisfaction from external financial retention assumptions.")
    ], "assets/target_distribution_by_class.png"),
    ("3. Predictive Risk Scoring Performance", "Our scoring tool identifies dissatisfied passengers with 96.3% out-of-sample accuracy", [
        ("96.3% Out-of-Sample Accuracy", "Outperforms simpler trend baselines by +8.8% on 20,781 unseen passenger records while maintaining near-perfect separation."),
        ("Non-Linear Interactions", "Captures tipping points where combined arrival delays and poor Wi-Fi sharply elevate dissatisfaction risk."),
        ("Operational Efficiency", "Balanced accuracy minimizes wasted recovery vouchers while catching high-risk flyers.")
    ], "assets/course_models_benchmark.png"),
    ("4. Diagnostic Error & Delay Threshold Analysis", "Balanced error rates and the 15–20 minute arrival delay tipping point", [
        ("Balanced Prediction Reliability", "Error diagnostics confirm consistent accuracy across both satisfied and dissatisfied passenger groups."),
        ("15–20 Minute Delay Tipping Point", "Satisfaction drops sharply once arrival delays exceed 15–20 minutes, compounding digital friction."),
        ("Proactive Recovery Trigger", "Combining delay alerts with digital touchpoint scores enables automated, real-time service recovery.")
    ], "assets/confusion_matrix_heatmap.png"),
    ("5. Key Finding: Digital Friction Dominates", "Digital touchpoints show >6x stronger association with satisfaction than seat comfort", [
        ("Digital Touchpoints Lead", "Online Boarding and Inflight Wi-Fi account for over 32% of predictive importance across all 23 journey factors."),
        ("Low Weight on Physical Seats", "Physical seat comfort contributes less than 5% of predictive weight—suggesting a $35M seat overhaul is unlikely to lift satisfaction."),
        ("Consistent Across Segments", "Digital friction leads across both business and leisure travel cohorts.")
    ], "assets/satisfaction_feature_importance.png"),
    ("6. Individual Driver Breakdown", "Pinpointing which touchpoint upgrades reduce risk for each passenger", [
        ("Individual-Level Transparency", "Driver attribution quantifies exactly how much each touchpoint pushes an individual flyer toward or away from dissatisfaction."),
        ("Strongest Risk Reducers", "Moving Online Boarding and Inflight Wi-Fi from poor (1–2) to strong (4–5) creates the largest drop in dissatisfaction risk."),
        ("Executive Auditability", "Replaces black-box scoring with clear, plain-language service explanations inside our live simulator.")
    ], "assets/shap_summary.png"),
    ("7. Voice of the Customer: Written Reviews", "Spontaneous passenger language independently confirms operational & digital pain points", [
        ("Zero Survey Framing Bias", "Text analysis of unprompted public airline reviews validates structured survey findings using flyers' own words."),
        ("Top Dissatisfaction Themes", "Operational and digital breakdown words ('refund', 'cancelled', 'worst', 'delay') dominate negative reviews."),
        ("Unified Evidence Base", "Both structured ratings and free-text complaints point away from seat padding toward journey reliability.")
    ], "assets/nlp_sentiment_drivers.png"),
    ("8. Live Product: Capex & Satisfaction Simulator", "Interactive decision tool deployed for Commercial Strategy & CX leaders", [
        ("Passenger Friction Simulator", "Executives adjust Wi-Fi, boarding, and delay sliders to see real-time shifts in predicted dissatisfaction risk."),
        ("Capex & ROI Scenario Planner", "Tests 1,000 budget and retention scenarios under a $6M–$8M digital upgrade budget."),
        ("Automated Data Health Checks", "Built-in data health alerts notify teams automatically if passenger rating patterns drift over time.")
    ], "assets/data_to_action_pipeline.png"),
    ("9. Phased Recommendation & Financial Scenarios", "Validate digital ROI via a 6-month hub-route pilot before fleet-wide Capex rollout", [
        ("1,000-Trial Scenario Range", "Varying fare, repeat frequency, recovery save rate, and $6M–$8M Capex yields a modeled Year-1 net value 95% CI of [$-1.75M, $9.30M]."),
        ("6-Month Hub-Route A/B Pilot", "Upgrade Wi-Fi and mobile boarding on select hub routes first, tracking actual repeat bookings via loyalty IDs."),
        ("Automated Service Recovery", "Deploy targeted recovery vouchers when predicted dissatisfaction risk exceeds 82%.")
    ], "assets/monte_carlo_roi.png"),
    ("10. Observational Boundaries & Next Steps", "Transparent distinction between survey correlations and longitudinal booking proof", [
        ("Boundary — Single-Flight Surveys", "Survey records measure single-flight stated satisfaction rather than multi-year repeat ticket purchases or exact fare paid."),
        ("Mitigation — Controlled Pilot", "The 6-month loyalty-ID pilot directly measures repeat-booking lift prior to full fleet Capex commitment."),
        ("Complete Delivery Package", "Interactive web app, reproducible repository, technical report, and signed peer verification are ready for handoff.")
    ], "assets/economic_value_created.png"),
]

# 1. BUILD POWERPOINT (.pptx)
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY_RGB = RGBColor(26, 54, 93)
BLUE_RGB = RGBColor(43, 108, 176)
DARK_RGB = RGBColor(45, 55, 72)

s1 = prs.slides.add_slide(prs.slide_layouts[6])
bg = s1.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg.fill.solid()
bg.fill.fore_color.rgb = NAVY_RGB
bg.line.fill.background()

tbox = s1.shapes.add_textbox(Inches(0.9), Inches(2.2), Inches(11.5), Inches(3.2))
ttf = tbox.text_frame
ttf.word_wrap = True
p = ttf.paragraphs[0]
p.text = "Passenger Satisfaction Prediction & Fleet Capex Allocation"
p.font.size = Pt(38)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 255, 255)

sub = ttf.add_paragraph()
sub.space_before = Pt(14)
sub.text = "Data-Driven Investment Strategy: Digital Experience vs. Physical Cabin Seating\nPrepared for: VP of Customer Experience & Commercial Strategy | Ignacio Flores III (Final Project Delivery)"
sub.font.size = Pt(18)
sub.font.color.rgb = RGBColor(190, 227, 248)

for title_text, subtitle_text, bullets, image_path in SLIDES:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    header = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(1.25))
    header.fill.solid()
    header.fill.fore_color.rgb = NAVY_RGB
    header.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.22), Inches(12.1), Inches(0.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(25)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    p2 = tf.add_paragraph()
    p2.text = subtitle_text
    p2.font.size = Pt(13)
    p2.font.color.rgb = RGBColor(190, 227, 248)

    has_img = image_path and os.path.exists(image_path)
    body_width = Inches(5.9) if has_img else Inches(12.0)
    btb = slide.shapes.add_textbox(Inches(0.6), Inches(1.55), body_width, Inches(5.4))
    btf = btb.text_frame
    btf.word_wrap = True

    for i, (head, desc) in enumerate(bullets):
        bp = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
        bp.space_after = Pt(14)
        r1 = bp.add_run()
        r1.text = f"▪ {head}: "
        r1.font.bold = True
        r1.font.size = Pt(16)
        r1.font.color.rgb = BLUE_RGB

        r2 = bp.add_run()
        r2.text = desc
        r2.font.size = Pt(15)
        r2.font.color.rgb = DARK_RGB

    if has_img:
        slide.shapes.add_picture(image_path, Inches(6.75), Inches(1.6), width=Inches(6.0))

out_pptx = "reports/Stakeholder_Presentation.pptx"
prs.save(out_pptx)

# 2. BUILD MATCHING PDF (.pdf)
PAGE_W, PAGE_H = landscape(letter)
out_pdf = "reports/Stakeholder_Presentation.pdf"
doc = SimpleDocTemplate(out_pdf, pagesize=landscape(letter), leftMargin=36, rightMargin=36, topMargin=30, bottomMargin=28)
styles = getSampleStyleSheet()

NAVY_HEX = colors.HexColor("#1a365d")
DARK_HEX = colors.HexColor("#2d3748")

title_s = ParagraphStyle("T", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=21, leading=25, textColor=colors.white)
b_s = ParagraphStyle("B", parent=styles["Normal"], fontName="Helvetica", fontSize=12.5, leading=17, textColor=DARK_HEX, spaceAfter=12)
hero_t = ParagraphStyle("HT", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=30, leading=36, textColor=colors.white)

story = []
t1 = Table([[Paragraph("Passenger Satisfaction Prediction &amp; Fleet Capex Allocation<br/><br/><font size=14 color=#bee3f8>Data-Driven Investment Strategy: Digital Experience vs. Physical Cabin Seating<br/>Prepared for: VP of Customer Experience &amp; Commercial Strategy | Ignacio Flores III (Final Project Delivery)</font>", hero_t)]], colWidths=[PAGE_W - 84], rowHeights=[PAGE_H - 84])
t1.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), NAVY_HEX), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 32), ("RIGHTPADDING", (0,0), (-1,-1), 32)]))
story.append(t1)
story.append(PageBreak())

for idx, (stitle, ssub, bullets, img_path) in enumerate(SLIDES):
    hdr = Table([[Paragraph(f"{stitle}<br/><font size=11 color=#bee3f8>{ssub}</font>", title_s)]], colWidths=[PAGE_W - 84])
    hdr.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), NAVY_HEX), ("TOPPADDING", (0,0), (-1,-1), 12), ("BOTTOMPADDING", (0,0), (-1,-1), 12), ("LEFTPADDING", (0,0), (-1,-1), 18)]))
    story.append(hdr)
    story.append(Spacer(1, 18))
    b_flow = [Paragraph(f"<b><font color=#2b6cb0>▪ {h}:</font></b> {d}", b_s) for h, d in bullets]
    if img_path and os.path.exists(img_path):
        body_tbl = Table([[b_flow, Image(img_path, width=4.7*inch, height=3.2*inch)]], colWidths=[5.0*inch, 4.7*inch])
        body_tbl.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP")]))
        story.append(body_tbl)
    else:
        for p in b_flow:
            story.append(p)
    if idx < len(SLIDES) - 1:
        story.append(PageBreak())

doc.build(story)
print(f"Successfully generated {out_pptx} and {out_pdf} with all diagnostic, SHAP, NLP, and Monte Carlo charts!")