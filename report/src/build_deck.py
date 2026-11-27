"""Builds report/Recall-Presentation.pptx with python-pptx. Run from the repository root: python3 report/src/build_deck.py"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION

IMG = "report/src/img/"
OUT = "report/Recall-Presentation.pptx"

INK = RGBColor(0x17, 0x21, 0x2B)
MUTED = RGBColor(0x55, 0x63, 0x6F)
TEAL = RGBColor(0x0E, 0x7C, 0x6B)
TEAL_SOFT = RGBColor(0xE2, 0xF3, 0xEF)
AMBER = RGBColor(0xB2, 0x6B, 0x00)
AMBER_SOFT = RGBColor(0xFB, 0xF0, 0xDC)
INDIGO = RGBColor(0x4B, 0x53, 0xC7)
INDIGO_SOFT = RGBColor(0xE8, 0xE9, 0xFB)
NAVY = RGBColor(0x12, 0x23, 0x2E)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LINE = RGBColor(0xD5, 0xDC, 0xE2)
SOFT = RGBColor(0xF2, 0xF5, 0xF7)
HEAD = "Cambria"
BODY = "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
slides = {}


def text(slide, x, y, w, h, runs, size=16, color=INK, bold=False, font=BODY, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, name=None, spacing=None):
    """runs: a string, or a list of paragraphs; each paragraph a string or a list of (text, {opts})."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if spacing:
            p.space_after = Pt(spacing)
        parts = para if isinstance(para, list) else [(para, {})]
        for t, o in parts:
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = o.get("font", font)
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", False)
            f.color.rgb = o.get("color", color)
            if "link" in o:
                r.hyperlink.address = o["link"]
    return tb


def box(slide, x, y, w, h, fill, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, name=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        s.name = name
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    s.shadow.inherit = False
    return s


def circle_num(slide, x, y, n, fill=TEAL):
    c = box(slide, x, y, 0.5, 0.5, fill, shape=MSO_SHAPE.OVAL)
    tf = c.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = str(n)
    r.font.size, r.font.bold, r.font.color.rgb, r.font.name = Pt(16), True, WHITE, BODY
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return c


def content_slide(key, title, subtitle=None):
    s = prs.slides.add_slide(BLANK)
    slides[key] = s
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = WHITE
    text(s, 0.6, 0.35, 11.2, 0.75, title, size=32, bold=True, font=HEAD, name="Title")
    if subtitle:
        text(s, 0.6, 1.05, 11.6, 0.45, subtitle, size=15, color=MUTED, name="Subtitle")
    s.shapes.add_picture(IMG + "tiet-logo.png", Inches(0.6), Inches(6.95), height=Inches(0.32))
    text(s, 4.2, 6.97, 6.0, 0.3, "UCS531 Cloud Computing · Department of Computer Science and Engineering",
         size=10, color=MUTED, align=PP_ALIGN.CENTER)
    return s


def picture(slide, path, x, y, w=None, h=None, name=None):
    kw = {}
    if w:
        kw["width"] = Inches(w)
    if h:
        kw["height"] = Inches(h)
    p = slide.shapes.add_picture(path, Inches(x), Inches(y), **kw)
    p.line.color.rgb = LINE
    p.line.width = Pt(0.75)
    if name:
        p.name = name
    return p


def style_chart(chart, size=12):
    chart.font.name = BODY
    chart.font.size = Pt(size)
    chart.font.color.rgb = INK


# ---------------------------------------------------------------- 1. Title
s = prs.slides.add_slide(BLANK)
slides["title"] = s
s.background.fill.solid()
s.background.fill.fore_color.rgb = NAVY
card = box(s, 0.6, 0.5, 4.6, 0.95, WHITE, radius=0.12)
s.shapes.add_picture(IMG + "tiet-logo.png", Inches(0.8), Inches(0.66), height=Inches(0.62))
text(s, 6.0, 0.55, 6.75, 0.9, [[("Department of Computer Science and Engineering", {"bold": True, "size": 16, "color": WHITE})],
                               [("UCS531 Cloud Computing · Project Evaluation", {"size": 14, "color": RGBColor(0xB9, 0xC6, 0xD0)})]],
     align=PP_ALIGN.RIGHT)
text(s, 0.6, 1.9, 12.1, 1.9, [[("Recall", {"size": 54, "bold": True, "font": HEAD, "color": WHITE})],
                              [("Shared terminal knowledge for development teams, deployed on AWS",
                                {"size": 24, "font": HEAD, "color": RGBColor(0x9F, 0xE1, 0xCB)})]])
text(s, 0.6, 3.75, 11.5, 0.8, "Fix an error once. Recall learns the fix from your terminal and gives it to every teammate who hits the same error.",
     size=17, color=RGBColor(0xD9, 0xE2, 0xE8))
box(s, 0.6, 4.85, 6.6, 1.95, RGBColor(0x1C, 0x31, 0x3F), radius=0.06)
text(s, 0.85, 4.98, 6.2, 1.75, [[("SUBMITTED BY", {"size": 11, "bold": True, "color": RGBColor(0x9F, 0xE1, 0xCB)})],
                                [("Aadita Garg   ·   1024030461", {"size": 16, "color": WHITE})],
                                [("Chetanya   ·   1024030027", {"size": 16, "color": WHITE})],
                                [("Daksh Kohli   ·   1024030423", {"size": 16, "color": WHITE})]], spacing=4)
box(s, 7.5, 4.85, 5.23, 1.95, RGBColor(0x1C, 0x31, 0x3F), radius=0.06)
text(s, 7.75, 4.98, 4.9, 1.75, [[("SUBMITTED TO", {"size": 11, "bold": True, "color": RGBColor(0x9F, 0xE1, 0xCB)})],
                                [("Ms. Ishani Rana", {"size": 18, "bold": True, "color": WHITE})],
                                [("Lab Faculty, UCS531 Cloud Computing", {"size": 14, "color": RGBColor(0xD9, 0xE2, 0xE8)})],
                                [("Thapar Institute of Engineering and Technology, Patiala", {"size": 14, "color": RGBColor(0xD9, 0xE2, 0xE8)})]], spacing=4)
s.notes_slide.notes_text_frame.text = ("Introduce the team and the one-line idea: Recall turns a team's terminal history into shared knowledge, "
                                       "and the whole backend runs on AWS, built by one CloudFormation template.")

# ---------------------------------------------------------------- 2. Agenda (filled with links at the end)
agenda = content_slide("agenda", "Agenda", "Click any item to jump to it. Every slide has an Agenda link to come back.")

# ---------------------------------------------------------------- 3. Problem
s = content_slide("problem", "The problem: the same errors, solved again and again",
                  "The fix usually exists already, in a teammate's terminal history, where nobody else can find it")
problems = [("Error: Cannot find module 'express'", "Missing packages after a fresh clone", "npm install"),
            ("listen EADDRINUSE :::3000", "A port is already in use", "npx kill-port 3000"),
            ("permission denied: ./scripts/reset-data.sh", "A script without execute permission", "chmod +x scripts/reset-data.sh"),
            ("\"How do I undo my last commit?\"", "Commands people forget", "git reset --soft HEAD~1")]
for i, (err, what, fix) in enumerate(problems):
    x = 0.6 + i * 3.08
    box(s, x, 1.75, 2.88, 3.55, SOFT, radius=0.06)
    text(s, x + 0.2, 1.9, 2.5, 0.4, what, size=15, bold=True)
    box(s, x + 0.2, 2.55, 2.48, 1.05, NAVY, radius=0.08)
    text(s, x + 0.3, 2.6, 2.3, 0.95, err, size=12, color=RGBColor(0xFF, 0x9C, 0x8F), font="Courier New", anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.2, 3.75, 2.5, 0.3, "Someone on the team already ran:", size=12, color=MUTED)
    box(s, x + 0.2, 4.1, 2.48, 0.85, TEAL_SOFT, radius=0.08)
    text(s, x + 0.3, 4.13, 2.3, 0.8, fix, size=13, color=TEAL, font="Courier New", bold=True, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 5.55, 12.1, 1.1, [[("Why it is lost: ", {"bold": True}),
                                ("shell history is private to one laptop, matches only exact text, and never records which command fixed which error. "
                                 "Teams rarely keep a \"common problems\" wiki up to date.", {})]], size=16)
s.notes_slide.notes_text_frame.text = "These four are real errors from our demo project. Each one has a one-line fix that a teammate already knows."

# ---------------------------------------------------------------- 4. Solution
s = content_slide("solution", "Our solution: Recall", "A VS Code extension plus a cloud backend that learns fixes from the terminal")
feats = [(TEAL, TEAL_SOFT, "Fixes from teammates", "When a command fails, a pop-up offers the fix a teammate already used, with who found it."),
         (TEAL, TEAL_SOFT, "Learns on its own", "If a command fails and the next one in that terminal fixes it, that becomes the team's fix. No notes."),
         (INDIGO, INDIGO_SOFT, "Search by meaning", "Cmd+Alt+R, type the task in plain English, get one command the team actually ran."),
         (INDIGO, INDIGO_SOFT, "Never invents commands", "Every answer is something a teammate ran. Otherwise Recall says it has no answer."),
         (AMBER, AMBER_SOFT, "Private by design", "Secrets masked on the laptop and again on the server. Each team sees only its own history."),
         (AMBER, AMBER_SOFT, "Works offline", "Commands wait in a queue on the laptop and are sent when the server is reachable.")]
for i, (c, soft, h, d) in enumerate(feats):
    col, row = i % 3, i // 3
    x, y = 0.6 + col * 4.1, 1.75 + row * 2.45
    box(s, x, y, 3.9, 2.2, soft, radius=0.06)
    circle_num(s, x + 0.25, y + 0.25, i + 1, fill=c)
    text(s, x + 0.9, y + 0.28, 2.85, 0.5, h, size=18, bold=True, color=INK)
    text(s, x + 0.25, y + 0.95, 3.45, 1.2, d, size=15, color=INK)
s.notes_slide.notes_text_frame.text = "Six user-facing features. The first two are the core idea; the rest make it safe and usable."

# ---------------------------------------------------------------- 5. Architecture
s = content_slide("arch", "System architecture on AWS",
                  "One CloudFormation stack: EC2 (Docker) runs Caddy, the Spring Boot backend and RabbitMQ; data lives in Amazon RDS")
picture(s, "report/Recall-Architecture-Diagram.png", 2.45, 1.5, h=5.35, name="Architecture diagram")
s.notes_slide.notes_text_frame.text = ("Walk left to right: laptops connect over HTTPS to Caddy on EC2. The backend publishes to RabbitMQ, a worker stores "
                                       "commands in RDS PostgreSQL with pgvector. RDS is private: only the app security group can reach port 5432. "
                                       "GitHub Actions tests every push and publishes the image the EC2 instance pulls.")

# ---------------------------------------------------------------- 6. How a fix travels
s = content_slide("flow", "How a fix travels from laptop A to laptop B", "The write path learns; the read path answers")
steps = [("Capture", "Laptop A runs npm start. It fails. The extension masks secrets and sends the command, exit code and error over HTTPS."),
         ("Queue", "The API masks again, takes the team from the JWT, publishes to RabbitMQ and replies 202 once the broker confirms."),
         ("Learn", "The worker fingerprints the error (ports, paths, versions removed, SHA-256). A's next successful command becomes the fix."),
         ("Answer", "Laptop B hits the same error. The backend finds A's fix for that fingerprint in RDS and the pop-up offers it.")]
for i, (h, d) in enumerate(steps):
    x = 0.6 + i * 3.1
    fill = TEAL if i < 3 else INDIGO
    box(s, x, 1.8, 2.85, 3.6, TEAL_SOFT if i < 3 else INDIGO_SOFT, radius=0.06)
    circle_num(s, x + 0.25, 2.0, i + 1, fill=fill)
    text(s, x + 0.9, 2.03, 1.85, 0.45, h, size=20, bold=True, color=fill)
    text(s, x + 0.25, 2.7, 2.4, 2.6, d, size=15)
    if i < 3:
        a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 2.88), Inches(3.45), Inches(0.2), Inches(0.3))
        a.fill.solid(); a.fill.fore_color.rgb = MUTED; a.line.fill.background()
box(s, 0.6, 5.65, 12.15, 1.05, SOFT, radius=0.06)
text(s, 0.85, 5.72, 11.7, 0.95, [[("Learning rules: ", {"bold": True}),
                                  ("the fix must succeed, run in the same terminal within 10 minutes and 5 commands, not be trivial (cd, ls), "
                                   "not repeat the failed command, and use the same tool or a known unblocker (kill, npx kill-port, npm install, chmod).", {})]],
     size=15, anchor=MSO_ANCHOR.MIDDLE)

# ---------------------------------------------------------------- 7. AWS services
s = content_slide("aws", "AWS services and cloud concepts we used", "Every resource is created by one template: deploy/aws/recall.yaml")
svc = [("AWS CloudFormation", "Infrastructure as Code", "Builds the whole stack in one upload; the sandbox is wiped each session, so we rebuild it in ~10 min"),
       ("Amazon EC2", "IaaS compute", "t3.small, Amazon Linux 2023; user data installs Docker and runs setup.sh"),
       ("Amazon RDS", "Managed database", "PostgreSQL db.t3.micro with pgvector; not publicly accessible"),
       ("Security groups", "Network isolation", "App: 443/80 public + SSH. DB: 5432 only from the app group"),
       ("CreationPolicy + cfn-signal", "Health-checked deploy", "Stack completes only after /api/v1/health reports UP"),
       ("Docker + RabbitMQ + Caddy", "Containers, queue, HTTPS", "Decoupled ingest with retries; Let's Encrypt certificate via sslip.io")]
for i, (h, tag, d) in enumerate(svc):
    col, row = i % 2, i // 2
    x, y = 0.6 + col * 6.12, 1.7 + row * 1.68
    box(s, x, y, 5.95, 1.5, AMBER_SOFT if i < 4 else SOFT, radius=0.06)
    text(s, x + 0.25, y + 0.12, 3.6, 0.45, h, size=18, bold=True)
    text(s, x + 3.7, y + 0.16, 2.1, 0.4, tag, size=12, color=AMBER, bold=True, align=PP_ALIGN.RIGHT)
    text(s, x + 0.25, y + 0.62, 5.5, 0.85, d, size=14, color=INK)

# ---------------------------------------------------------------- 8. Deployment timeline (chart)
s = content_slide("deploy", "Deployment in under 10 minutes",
                  "CloudFormation events from our stack on 27 Nov 2026 (18:34:59 to 18:44:49 IST)")
cd = CategoryChartData()
cd.categories = ["App security group", "DB security group", "RDS database", "EC2 app server + setup"]
cd.add_series("Seconds", (9, 9, 310, 256))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.65), Inches(7.6), Inches(4.9), cd)
ch = gf.chart
style_chart(ch, 13)
ch.has_legend = False
ch.has_title = True
ch.chart_title.text_frame.text = "Time to create each resource (seconds)"
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
plot = ch.plots[0]
plot.gap_width = 60
plot.has_data_labels = True
plot.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
plot.data_labels.font.size = Pt(13)
plot.series[0].format.fill.solid()
plot.series[0].format.fill.fore_color.rgb = AMBER
ch.category_axis.reverse_order = True
ch.value_axis.has_major_gridlines = True
ch.value_axis.major_gridlines.format.line.color.rgb = LINE
ch.value_axis.maximum_scale = 360
ch.value_axis.minimum_scale = 0
for big, label, y, col in [("9 min 50 s", "stack CREATE_IN_PROGRESS → CREATE_COMPLETE", 1.75, AMBER),
                           ("5", "AWS resources created by code, none by hand", 3.35, TEAL),
                           ("3 / 3", "EC2 status checks passed; RDS status Available", 4.95, INDIGO)]:
    text(s, 8.6, y, 4.2, 0.8, big, size=40, bold=True, color=col, font=HEAD)
    text(s, 8.6, y + 0.82, 4.2, 0.6, label, size=14, color=MUTED)
s.notes_slide.notes_text_frame.text = ("Data from the stack's Events tab. RDS is the slowest step. The EC2 step includes installing Docker, pulling the image, "
                                       "starting containers and waiting for the health check; only then does the instance send cfn-signal.")

# ---------------------------------------------------------------- 9. Demo: AWS console
s = content_slide("demo_aws", "Live deployment in the AWS console", "What each screen shows")
picture(s, IMG + "aws-stacks.jpg", 0.6, 1.6, w=6.0, name="CloudFormation stacks")
picture(s, IMG + "aws-ec2.jpg", 0.6, 3.35, w=6.0, name="EC2 instance")
picture(s, IMG + "aws-rds.jpg", 0.6, 4.4, w=6.0, name="RDS database")
notes = [("CloudFormation", "Stack recall is CREATE_COMPLETE. The other stack is AWS Academy's own sandbox template."),
         ("EC2", "recall-server i-06703ca07426e3be9: Running, t3.small, 3/3 checks passed, public IP 100.53.240.245."),
         ("RDS", "recall-database: PostgreSQL, db.t3.micro, Available, private (port 5432 only from the app group)."),
         ("HTTPS", "The app answers at https://100-53-240-245.sslip.io with health {status: UP, db: UP, queue: UP, embedder: UP}.")]
for i, (h, d) in enumerate(notes):
    y = 1.6 + i * 1.28
    circle_num(s, 6.95, y + 0.05, i + 1, fill=AMBER)
    text(s, 7.6, y, 5.2, 0.4, h, size=17, bold=True)
    text(s, 7.6, y + 0.4, 5.2, 0.85, d, size=14)

# ---------------------------------------------------------------- 10. Demo: two laptops
s = content_slide("demo_app", "Two-laptop demonstration: a fix travels through AWS",
                  "Laptop A fixes errors once; laptop B, on another Node.js version, receives them automatically")
picture(s, IMG + "a-learns-fix.jpg", 0.6, 1.6, h=3.4, name="Laptop A learns a fix")
picture(s, IMG + "b-gets-fix.jpg", 4.25, 1.6, h=3.4, name="Laptop B gets the fix")
picture(s, IMG + "b-search.jpg", 0.6, 5.2, w=6.8, name="Search answered from the team")
items = [("Laptop A", "npm start fails (missing packages); npm install in the same terminal fixes it. Recall learns the fix."),
         ("Laptop B", "npm start fails with EADDRINUSE :::3000. Pop-up: \"a teammate fixed this — npx kill-port 3000\". Insert, Enter, server starts."),
         ("Search", "Cmd+Alt+R in plain English returns git reset --soft HEAD~1, labelled From your team.")]
for i, (h, d) in enumerate(items):
    y = 1.6 + i * 1.65
    circle_num(s, 7.85, y + 0.05, i + 1, fill=TEAL if i < 2 else INDIGO)
    text(s, 8.5, y, 4.3, 0.4, h, size=17, bold=True)
    text(s, 8.5, y + 0.4, 4.3, 1.2, d, size=14)

# ---------------------------------------------------------------- 11. Search ranking (chart)
s = content_slide("search", "Search by meaning: how Recall picks one answer",
                  "The question and every command are turned into 384-number vectors by all-MiniLM-L6-v2, then compared with pgvector")
cd = CategoryChartData()
cd.categories = ["Meaning", "Usage", "Recency", "Same repo"]
cd.add_series("Weight", (0.60, 0.15, 0.15, 0.10))
gf = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, Inches(0.6), Inches(1.65), Inches(6.0), Inches(5.0), cd)
ch = gf.chart
style_chart(ch, 13)
ch.has_title = True
ch.chart_title.text_frame.text = "Score weights"
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.RIGHT
ch.legend.include_in_layout = False
ch.legend.font.size = Pt(13)
plot = ch.plots[0]
plot.has_data_labels = True
plot.data_labels.number_format = '0%'
plot.data_labels.number_format_is_linked = False
plot.data_labels.font.size = Pt(13)
plot.data_labels.font.bold = True
plot.data_labels.font.color.rgb = WHITE
for idx, col in enumerate([INDIGO, TEAL, AMBER, MUTED]):
    pt = plot.series[0].points[idx]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = col
box(s, 7.0, 1.75, 5.75, 1.25, INDIGO_SOFT, radius=0.06)
text(s, 7.25, 1.82, 5.3, 1.15, [[("score = 0.60·meaning + 0.15·usage + 0.15·recency + 0.10·context", {"font": "Courier New", "size": 13, "bold": True})],
                                [("Answer only if score ≥ 0.55, otherwise \"no answer\"", {"size": 15})]], anchor=MSO_ANCHOR.MIDDLE)
text(s, 7.0, 3.25, 5.75, 0.4, "Glossary trick", size=17, bold=True)
text(s, 7.0, 3.65, 5.75, 1.3, "Before a command is embedded, plain-English phrases from a 160-rule glossary are added: "
                              "git reset --soft HEAD~1 : \"undo my last commit but keep the changes\". Questions and commands then share words.", size=14)
text(s, 7.0, 5.05, 5.75, 0.4, "Why a local model", size=17, bold=True)
text(s, 7.0, 5.45, 5.75, 1.2, "The ~90 MB model runs inside the Java process on the 2 GB EC2 instance: no API key, no per-request cost, and team data never leaves our server.", size=14)

# ---------------------------------------------------------------- 12. Results (chart + table)
s = content_slide("results", "Results: verified on the live AWS deployment",
                  "Scripted check with three test users against https://100-53-240-245.sslip.io (27 Nov 2026)")
cd = CategoryChartData()
cd.categories = ["Missing package, same Node.js", "Missing package, other Node.js", "Port 8080 after fix for 3000", "Script permission denied"]
cd.add_series("Match", (1.00, 0.99, 1.00, 1.00))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.65), Inches(6.4), Inches(4.0), cd)
ch = gf.chart
style_chart(ch, 12)
ch.has_legend = False
ch.has_title = True
ch.chart_title.text_frame.text = "How closely laptop B's error matched A's (offer threshold 80%)"
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(13)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
plot = ch.plots[0]
plot.gap_width = 70
plot.has_data_labels = True
plot.data_labels.number_format = '0%'
plot.data_labels.number_format_is_linked = False
plot.data_labels.position = XL_LABEL_POSITION.INSIDE_END
plot.data_labels.font.color.rgb = WHITE
plot.data_labels.font.bold = True
plot.series[0].format.fill.solid()
plot.series[0].format.fill.fore_color.rgb = TEAL
ch.category_axis.reverse_order = True
ch.value_axis.minimum_scale = 0
ch.value_axis.maximum_scale = 1
ch.value_axis.tick_labels.number_format = '0%'
ch.value_axis.tick_labels.number_format_is_linked = False
ch.value_axis.major_gridlines.format.line.color.rgb = LINE
text(s, 0.6, 5.8, 6.4, 0.9, "Every case offered the right fix. Port numbers, paths and Node.js versions are removed before the error is fingerprinted.", size=14, color=MUTED)
rows = [("Check", "Result"), ("Health endpoint", "UP: db, queue, embedder"), ("\"something is already using my port\"", "npx kill-port 3000"),
        ("\"make a script executable\"", "chmod +x scripts/reset-data.sh"), ("\"undo my last commit but keep the changes\"", "git reset --soft HEAD~1"),
        ("\"deploy to kubernetes\"", "No answer (never invents)"), ("Automated tests T1–T10 (GitHub Actions)", "All passing")]
tbl = s.shapes.add_table(len(rows), 2, Inches(7.35), Inches(1.7), Inches(5.4), Inches(4.4)).table
tbl.columns[0].width = Inches(3.0)
tbl.columns[1].width = Inches(2.4)
for r, (a, b) in enumerate(rows):
    for c, val in enumerate((a, b)):
        cell = tbl.cell(r, c)
        cell.text = val
        para = cell.text_frame.paragraphs[0]
        para.runs[0].font.size = Pt(13)
        para.runs[0].font.name = BODY
        para.runs[0].font.bold = r == 0 or c == 1
        para.runs[0].font.color.rgb = WHITE if r == 0 else (TEAL if c == 1 else INK)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY if r == 0 else (WHITE if r % 2 else SOFT)
        cell.margin_left = cell.margin_right = Inches(0.08)

# ---------------------------------------------------------------- 13. By the numbers
s = content_slide("numbers", "The project by the numbers", "Counted from the repository")
stats = [("~3,000", "lines of Java in the Spring Boot backend", TEAL), ("~1,600", "lines of TypeScript in the VS Code extension", TEAL),
         ("10", "acceptance tests (T1–T10) on real PostgreSQL and RabbitMQ", INDIGO), ("80%", "minimum line coverage enforced by CI", INDIGO),
         ("160", "glossary rules linking commands to plain English", AMBER), ("11", "secret-masking rules, run on laptop and server", AMBER),
         ("31", "shared test cases keep both maskers identical", MUTED), ("5", "database migrations (Flyway V1–V5)", MUTED)]
for i, (n, label, col) in enumerate(stats):
    cx, cy = i % 4, i // 4
    x, y = 0.6 + cx * 3.08, 1.75 + cy * 2.5
    box(s, x, y, 2.88, 2.25, SOFT, radius=0.06)
    text(s, x + 0.25, y + 0.2, 2.5, 0.9, n, size=40, bold=True, color=col, font=HEAD)
    text(s, x + 0.25, y + 1.1, 2.45, 1.05, label, size=14)

# ---------------------------------------------------------------- 14. Limitations
s = content_slide("limits", "Limitations and future work", "What we would change for a production version")
lim = [("Fixes stored as typed", "A fix for port 3000 is offered for 8080 too. Recall only inserts it, so the user edits before running."),
       ("Learning depends on order", "Ctrl+C on a server counts as a failure; the next fix-like command can be learned wrongly. \"Didn't work\" removes it."),
       ("Sandbox deployment", "One EC2 instance, no RDS backups, and the lab session deletes everything each time.")]
fut = ["Application Load Balancer + Auto Scaling group across two AZs", "RDS Multi-AZ with automated backups",
       "Custom domain with ACM certificate", "AWS Secrets Manager for credentials", "CloudWatch dashboards and alarms",
       "Ignore interrupt exit codes (130, 143) when learning"]
for i, (h, d) in enumerate(lim):
    y = 1.7 + i * 1.65
    box(s, 0.6, y, 6.3, 1.45, AMBER_SOFT, radius=0.06)
    text(s, 0.85, y + 0.12, 5.9, 0.4, h, size=17, bold=True)
    text(s, 0.85, y + 0.52, 5.9, 0.9, d, size=14)
box(s, 7.25, 1.7, 5.5, 4.75, TEAL_SOFT, radius=0.04)
text(s, 7.5, 1.85, 5.1, 0.45, "Future work", size=18, bold=True, color=TEAL)
tb = text(s, 7.5, 2.4, 5.1, 3.9, fut[0], size=15)
for f in fut[1:]:
    p = tb.text_frame.add_paragraph()
    r = p.add_run(); r.text = f; r.font.size = Pt(15); r.font.name = BODY; r.font.color.rgb = INK
for p in tb.text_frame.paragraphs:
    p.space_after = Pt(8)
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(Emu(Inches(0.25))))
    pPr.set("indent", str(-Emu(Inches(0.25))))
    from pptx.oxml.ns import qn
    bu = pPr.makeelement(qn("a:buChar"), {"char": "•"})
    pPr.append(bu)

# ---------------------------------------------------------------- 15. Thank you
s = prs.slides.add_slide(BLANK)
slides["end"] = s
s.background.fill.solid()
s.background.fill.fore_color.rgb = NAVY
text(s, 0.6, 1.0, 12.1, 1.2, "Thank you", size=54, bold=True, font=HEAD, color=WHITE)
text(s, 0.6, 2.2, 12.1, 0.8, "One person fixed it once. Recall learned it and gave it to the next person, privately, for our team only.",
     size=20, color=RGBColor(0x9F, 0xE1, 0xCB), font=HEAD)
links = [("Source code", "https://github.com/bhargavchetanya/Recall-cloud-"),
         ("VS Code extension (recall.vsix)", "https://github.com/bhargavchetanya/Recall-cloud-/releases/latest"),
         ("Demo project", "https://github.com/bhargavchetanya/recall-playground")]
for i, (label, url) in enumerate(links):
    y = 3.4 + i * 0.75
    text(s, 0.6, y + 0.08, 3.8, 0.5, label, size=16, bold=True, color=WHITE)
    box(s, 4.3, y, 8.45, 0.6, WHITE, radius=0.2)
    text(s, 4.5, y + 0.08, 8.1, 0.45, [[(url, {"link": url})]], size=16)
text(s, 0.6, 6.0, 12.1, 0.8, "Aadita Garg · Chetanya · Daksh Kohli  —  Questions?", size=18, color=RGBColor(0xD9, 0xE2, 0xE8))

# ---------------------------------------------------------------- Agenda links and back-links
order = [("problem", "The problem"), ("solution", "Our solution: Recall"), ("arch", "System architecture on AWS"),
         ("flow", "How a fix travels"), ("aws", "AWS services and concepts"), ("deploy", "Deployment timeline"),
         ("demo_aws", "Demo: AWS console"), ("demo_app", "Demo: two laptops"), ("search", "Search by meaning"),
         ("results", "Results"), ("numbers", "By the numbers"), ("limits", "Limitations and future work")]
for i, (key, label) in enumerate(order):
    col, row = i // 6, i % 6
    x, y = 0.6 + col * 6.12, 1.7 + row * 0.82
    b = box(agenda, x, y, 5.95, 0.68, SOFT, radius=0.12, name=f"Agenda: {label}")
    b.click_action.target_slide = slides[key]
    circle_num(agenda, x + 0.1, y + 0.09, i + 1, fill=TEAL if i < 6 else INDIGO).click_action.target_slide = slides[key]
    t = text(agenda, x + 0.75, y + 0.1, 5.0, 0.5, label, size=17, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    t.click_action.target_slide = slides[key]
for key, _ in order:
    s = slides[key]
    b = text(s, 11.4, 6.95, 1.35, 0.32, [[("◂ Agenda", {"color": TEAL, "bold": True})]], size=11, align=PP_ALIGN.RIGHT, name="Back to agenda")
    b.click_action.target_slide = agenda

for i, sl in enumerate(prs.slides, start=1):
    if i in (1, len(prs.slides)):
        continue
    text(sl, 10.4, 6.97, 0.9, 0.3, str(i), size=10, color=MUTED, align=PP_ALIGN.RIGHT)

prs.core_properties.title = "Recall: shared terminal knowledge on AWS"
prs.core_properties.author = "Aadita Garg, Chetanya, Daksh Kohli"
prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
