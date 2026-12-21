"""Generates lessons/admission-class-7-mock-2.json

Class 7 admission / aptitude mock test, paper 2 (tests Class 6 level concepts).
Same blueprint as mock 1: Mathematics 40 + Science 40 + Hindi (2nd language) 20 = 100 marks,
120 minutes. All questions and diagrams are new.

Question types (see index.html for the engine side):
  mcq        - options + correctIndices (auto-graded)
  short      - one-line answer, auto-graded (answerType number|text)
  label      - diagram with numbered pointers, one box per number (auto-graded, partial marks)
  subjective - written answer, graded by a parent/teacher on the results screen

Run:  python3 lessons/generate_admission_class7_mock2.py
"""
import json
import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "admission-class-7-mock-2.json")

# ---------------------------------------------------------------- diagrams (inline SVG)


def num_label(n, x, y, tx, ty):
    """Leader line from target (tx,ty) to a numbered circle at (x,y)."""
    return (
        f'<line x1="{tx}" y1="{ty}" x2="{x}" y2="{y}" stroke="#334155" stroke-width="1.3"/>'
        f'<circle cx="{tx}" cy="{ty}" r="2.5" fill="#334155"/>'
        f'<circle cx="{x}" cy="{y}" r="13" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>'
        f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f172a">{n}</text>'
    )


def leaf_from(x, y, rot, length=54, width=14):
    """Leaf whose base sits at (x,y), pointing in direction rot (degrees, SVG clockwise)."""
    return (
        f'<g transform="translate({x} {y}) rotate({rot})">'
        f'<path d="M0 0 Q{length / 2} {-width} {length} 0 Q{length / 2} {width} 0 0 Z" fill="#66bb6a" stroke="#2e7d32" stroke-width="1.5"/>'
        f'<line x1="0" y1="0" x2="{length - 4}" y2="0" stroke="#2e7d32" stroke-width="1.2"/>'
        '</g>'
    )


def flower(cx, cy):
    out = ""
    for i in range(5):
        a = math.radians(i * 72 - 90)
        out += f'<circle cx="{cx + 12 * math.cos(a):.1f}" cy="{cy + 12 * math.sin(a):.1f}" r="10" fill="#f06292" stroke="#ad1457" stroke-width="1.3"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="7" fill="#ffd54f" stroke="#f57f17" stroke-width="1.3"/>'
    return out


PLANT_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 420" font-family="Arial, sans-serif">'
    '<rect width="420" height="420" fill="#ffffff"/>'
    # soil
    '<rect x="0" y="270" width="420" height="150" fill="#f3e5cf"/>'
    '<line x1="0" y1="270" x2="420" y2="270" stroke="#8d6e63" stroke-width="2"/>'
    # roots: tap root + lateral roots
    '<path d="M204 270 L216 270 L211 402 L209 402 Z" fill="#a1887f" stroke="#5d4037" stroke-width="1.3"/>'
    '<g stroke="#795548" stroke-width="2.5" fill="none" stroke-linecap="round">'
    '<path d="M209 292 Q190 302 168 322"/><path d="M211 292 Q232 304 254 324"/>'
    '<path d="M210 330 Q195 342 180 362"/><path d="M210 330 Q226 342 242 360"/>'
    '<path d="M210 365 Q200 375 192 388"/><path d="M210 365 Q220 375 228 388"/>'
    '</g>'
    # stem and branches
    '<path d="M205 270 L206 68 L214 68 L215 270 Z" fill="#7cb342" stroke="#33691e" stroke-width="1.5"/>'
    '<line x1="212" y1="182" x2="300" y2="122" stroke="#7cb342" stroke-width="7" stroke-linecap="round"/>'
    '<line x1="208" y1="212" x2="122" y2="164" stroke="#7cb342" stroke-width="7" stroke-linecap="round"/>'
    # leaves
    + leaf_from(215, 242, -25)
    + leaf_from(205, 138, 205)
    + leaf_from(256, 152, -80, 46, 12)
    # bud (left branch end)
    + '<ellipse cx="116" cy="152" rx="8" ry="13" fill="#f8bbd0" stroke="#ad1457" stroke-width="1.3" transform="rotate(-50 116 152)"/>'
    '<path d="M114 168 Q118 158 126 160 Q124 168 114 168 Z" fill="#558b2f"/>'
    # fruit (hanging from right branch)
    '<line x1="300" y1="122" x2="301" y2="138" stroke="#33691e" stroke-width="2.5"/>'
    '<circle cx="301" cy="152" r="14" fill="#e53935" stroke="#b71c1c" stroke-width="1.5"/>'
    '<path d="M297 140 Q303 134 309 138" fill="none" stroke="#33691e" stroke-width="2"/>'
    # flower (top)
    + flower(210, 54)
    # numbered pointers
    + num_label(1, 360, 34, 222, 52)     # flower
    + num_label(2, 40, 118, 112, 146)    # bud
    + num_label(3, 384, 172, 315, 154)   # fruit
    + num_label(4, 384, 250, 246, 228)   # leaf
    + num_label(5, 40, 62, 210, 96)      # stem
    + num_label(6, 40, 196, 152, 181)    # branch
    + num_label(7, 360, 395, 211, 385)   # tap root
    + num_label(8, 40, 334, 172, 319)    # lateral root
    + '</svg>'
)

PLANT_LABELS = [
    {"n": 1, "answer": "Flower", "accepted": ["flower", "flowers"]},
    {"n": 2, "answer": "Bud", "accepted": ["bud", "flower bud", "buds"]},
    {"n": 3, "answer": "Fruit", "accepted": ["fruit", "fruits"]},
    {"n": 4, "answer": "Leaf", "accepted": ["leaf", "leaves"]},
    {"n": 5, "answer": "Stem", "accepted": ["stem", "main stem", "shoot"]},
    {"n": 6, "answer": "Branch", "accepted": ["branch", "branches"]},
    {"n": 7, "answer": "Tap root (main root)", "accepted": ["tap root", "taproot", "main root", "primary root"]},
    {"n": 8, "answer": "Lateral root (side root)", "accepted": ["lateral root", "lateral roots", "side root", "side roots", "secondary root", "secondary roots", "rootlet", "rootlets"]},
]

BULB_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 330" font-family="Arial, sans-serif">'
    '<rect width="380" height="330" fill="#ffffff"/>'
    # glass case
    '<path d="M160 200 Q160 178 140 160 Q110 132 112 100 Q116 40 190 36 Q264 40 268 100 Q270 132 240 160 Q220 178 220 200 Z" '
    'fill="#e3f2fd" stroke="#1e3a8a" stroke-width="2.5"/>'
    # thick support wires
    '<path d="M178 200 L178 168 L162 112" fill="none" stroke="#475569" stroke-width="3.5"/>'
    '<path d="M202 200 L202 168 L218 112" fill="none" stroke="#475569" stroke-width="3.5"/>'
    # filament (coil)
    '<path d="M162 112 q4 -12 8 0 q4 -12 8 0 q4 -12 8 0 q4 -12 8 0 q4 -12 8 0 q4 -12 8 0 q4 -12 8 0" '
    'fill="none" stroke="#f57f17" stroke-width="2.5"/>'
    # metal base (side terminal) + bottom tip (terminal)
    '<rect x="156" y="198" width="68" height="58" rx="4" fill="#cfd8dc" stroke="#37474f" stroke-width="2"/>'
    '<g stroke="#78909c" stroke-width="2"><line x1="156" y1="212" x2="224" y2="216"/><line x1="156" y1="226" x2="224" y2="230"/><line x1="156" y1="240" x2="224" y2="244"/></g>'
    '<path d="M170 256 L210 256 L200 272 L180 272 Z" fill="#455a64"/>'
    '<rect x="182" y="272" width="16" height="10" rx="2" fill="#263238"/>'
    # numbered pointers
    + num_label(1, 330, 50, 252, 72)     # glass case
    + num_label(2, 44, 62, 178, 108)     # filament
    + num_label(3, 330, 150, 207, 150)   # thick wire (support)
    + num_label(4, 330, 262, 224, 234)   # terminal
    + num_label(4, 44, 290, 182, 278)    # terminal (bottom tip)
    + '</svg>'
)

BULB_LABELS = [
    {"n": 1, "answer": "Glass case (bulb)", "accepted": ["glass case", "glass", "glass bulb", "bulb", "glass cover", "glass covering"]},
    {"n": 2, "answer": "Filament", "accepted": ["filament", "coil", "filament coil"]},
    {"n": 3, "answer": "Thick wire (supports the filament)", "accepted": ["thick wire", "thick wires", "wire", "wires", "support wire", "support wires", "supporting wire", "supporting wires", "support", "connecting wire"]},
    {"n": 4, "answer": "Terminal", "accepted": ["terminal", "terminals", "metal terminal", "base", "metal base", "metal case", "contact"]},
]


def arc(cx, cy, r, a1, a2, color):
    """Arc of radius r around (cx,cy) from angle a1 to a2 (degrees, measured anticlockwise from +x, y up)."""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    return f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 0 {x2:.1f} {y2:.1f}" fill="none" stroke="{color}" stroke-width="2"/>'


# Triangle drawn to scale: B = 50°, C = 70°, so A = 60°.
_B = (70.0, 238.0)
_BC = 230.0
_C = (_B[0] + _BC, _B[1])
_AB = _BC * math.sin(math.radians(70)) / math.sin(math.radians(60))
_A = (_B[0] + _AB * math.cos(math.radians(50)), _B[1] - _AB * math.sin(math.radians(50)))

TRIANGLE_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 270" font-family="Arial, sans-serif">'
    '<rect width="380" height="270" fill="#ffffff"/>'
    f'<path d="M{_A[0]:.1f} {_A[1]:.1f} L{_B[0]} {_B[1]} L{_C[0]} {_C[1]} Z" fill="#fef3c7" stroke="#1e293b" stroke-width="2.5"/>'
    + arc(_B[0], _B[1], 34, 0, 50, "#2563eb")
    + arc(_C[0], _C[1], 30, 110, 180, "#16a34a")
    + arc(_A[0], _A[1], 26, 230, 290, "#dc2626")
    + f'<text x="{_B[0] + 40}" y="{_B[1] - 10}" font-size="16" fill="#1d4ed8">50°</text>'
    f'<text x="{_C[0] - 72}" y="{_C[1] - 10}" font-size="16" fill="#15803d">70°</text>'
    f'<text x="{_A[0] - 5}" y="{_A[1] + 46}" font-size="18" font-style="italic" font-weight="bold" fill="#b91c1c">x</text>'
    f'<text x="{_A[0] - 6}" y="{_A[1] - 8}" font-size="16" font-weight="bold">A</text>'
    f'<text x="{_B[0] - 20}" y="{_B[1] + 6}" font-size="16" font-weight="bold">B</text>'
    f'<text x="{_C[0] + 8}" y="{_C[1] + 6}" font-size="16" font-weight="bold">C</text>'
    '</svg>'
)

BOOKS = [("Mon", 15), ("Tue", 25), ("Wed", 10), ("Thu", 30), ("Fri", 20)]


def _bar_graph():
    x0, y0, h, ymax = 70, 250, 200, 35   # origin, plot height, axis max
    out = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 310" font-family="Arial, sans-serif">'
        '<rect width="420" height="310" fill="#ffffff"/>'
        '<text x="230" y="24" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f172a">Books borrowed from the class library</text>'
    )
    for v in range(0, ymax + 1, 5):
        y = y0 - v / ymax * h
        out += f'<line x1="{x0}" y1="{y:.1f}" x2="400" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>'
        out += f'<text x="{x0 - 8}" y="{y + 5:.1f}" text-anchor="end" font-size="13" fill="#334155">{v}</text>'
    for i, (day, v) in enumerate(BOOKS):
        bx = x0 + 22 + i * 64
        bh = v / ymax * h
        out += f'<rect x="{bx}" y="{y0 - bh:.1f}" width="40" height="{bh:.1f}" fill="#60a5fa" stroke="#1d4ed8" stroke-width="1.5"/>'
        out += f'<text x="{bx + 20}" y="{y0 + 20}" text-anchor="middle" font-size="14" fill="#0f172a">{day}</text>'
    out += (
        f'<line x1="{x0}" y1="{y0}" x2="400" y2="{y0}" stroke="#1e293b" stroke-width="2"/>'
        f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="40" stroke="#1e293b" stroke-width="2"/>'
        f'<text x="18" y="{y0 - h / 2}" font-size="13" fill="#334155" transform="rotate(-90 18 {y0 - h / 2})" text-anchor="middle">Number of books</text>'
        f'<text x="235" y="{y0 + 44}" text-anchor="middle" font-size="13" fill="#334155">Day of the week</text>'
        '</svg>'
    )
    return out


BAR_SVG = _bar_graph()
BOOKS_TOTAL = sum(v for _, v in BOOKS)

GARDEN_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 290" font-family="Arial, sans-serif">'
    '<rect width="400" height="290" fill="#ffffff"/>'
    '<rect x="50" y="30" width="300" height="230" fill="#e7e5e4" stroke="#57534e" stroke-width="2"/>'
    '<rect x="80" y="60" width="240" height="170" fill="#bbf7d0" stroke="#166534" stroke-width="2"/>'
    '<text x="200" y="140" text-anchor="middle" font-size="16" fill="#14532d">Garden</text>'
    '<text x="200" y="162" text-anchor="middle" font-size="14" fill="#14532d">20 m × 15 m</text>'
    '<text x="200" y="50" text-anchor="middle" font-size="14" fill="#44403c">Path (2 m wide)</text>'
    '<line x1="200" y1="230" x2="200" y2="260" stroke="#b91c1c" stroke-width="1.5"/>'
    '<text x="208" y="252" font-size="13" fill="#b91c1c">2 m</text>'
    '</svg>'
)

# ---------------------------------------------------------------- questions

questions = []


def add(section, **q):
    q["id"] = len(questions) + 1
    q["section"] = section
    questions.append(q)


def mcq(section, text, options, correct, hint, explanation, **extra):
    add(section, type="mcq", marks=extra.pop("marks", 1), text=text, options=options,
        correctIndices=correct if isinstance(correct, list) else [correct],
        hint=hint, explanation=explanation, **extra)


def short_num(section, text, answer, marks, hint, explanation, unit=None, **extra):
    q = dict(type="short", answerType="number", answer=answer, marks=marks, text=text,
             hint=hint, explanation=explanation, **extra)
    if unit:
        q["unit"] = unit
    add(section, **q)


def short_text(section, text, accepted, display, marks, hint, explanation):
    add(section, type="short", answerType="text", acceptedAnswers=accepted, answerDisplay=display,
        marks=marks, text=text, hint=hint, explanation=explanation)


def subjective(section, text, marks, model, hint, explanation="", lines=None, **extra):
    add(section, type="subjective", marks=marks, text=text, modelAnswer=model, hint=hint,
        explanation=explanation, lines=lines or marks * 3, **extra)


M, S, H = "math", "science", "hindi"

# ================= SECTION A : MATHEMATICS (40) =================
# 16 MCQ x 1 = 16
mcq(M, "What is the difference between the place value and the face value of 7 in 4,73,215?",
    ["0", "69,993", "70,000", "70,007"], 1,
    "Place value of 7 here is 70,000. Face value is the digit itself.",
    "Place value of 7 = 70,000; face value = 7. Difference = 70,000 − 7 = 69,993.")
mcq(M, "Which number does the Roman numeral XLIX stand for?",
    ["49", "51", "59", "69"], 0,
    "XL = 50 − 10 and IX = 10 − 1.",
    "XL = 40 and IX = 9, so XLIX = 49.")
mcq(M, "How many factors does 24 have?",
    ["6", "7", "8", "10"], 2,
    "List them in pairs: 1 × 24, 2 × 12, …",
    "Factors of 24: 1, 2, 3, 4, 6, 8, 12, 24 – that is 8 factors.")
mcq(M, "Which is the prime factorisation of 84?",
    ["2 × 42", "4 × 21", "2 × 2 × 3 × 7", "2 × 3 × 14"], 2,
    "Every factor in a prime factorisation must be a prime number.",
    "84 = 2 × 42 = 2 × 2 × 21 = 2 × 2 × 3 × 7. Only this option uses primes alone.")
mcq(M, "Which shows the integers −5, 3, −1 and 0 in ascending (increasing) order?",
    ["−1, −5, 0, 3", "−5, −1, 0, 3", "0, −1, 3, −5", "3, 0, −1, −5"], 1,
    "On a number line, numbers further to the left are smaller.",
    "On the number line the order from left to right is −5, −1, 0, 3.")
mcq(M, "At 6 AM the temperature in Shimla was −4 °C. By noon it had risen by 9 °C. What was the temperature at noon?",
    ["13 °C", "5 °C", "−13 °C", "−5 °C"], 1,
    "Start at −4 on the number line and move 9 steps to the right.",
    "−4 + 9 = 5, so the temperature at noon was 5 °C.")
mcq(M, "Which improper fraction is equal to 2⅓ (two and one-third)?",
    ["5/3", "6/3", "7/3", "8/3"], 2,
    "Multiply the whole number by the denominator, then add the numerator.",
    "2⅓ = (2 × 3 + 1)/3 = 7/3.")
mcq(M, "What is 0.5 + 0.05 + 0.005?",
    ["0.555", "0.15", "0.0555", "5.55"], 0,
    "Line up the decimal points before adding.",
    "0.500 + 0.050 + 0.005 = 0.555.")
mcq(M, "If 3 : 5 = 12 : x, what is the value of x?",
    ["15", "18", "20", "25"], 2,
    "3 was multiplied by 4 to get 12.",
    "12 = 3 × 4, so x = 5 × 4 = 20. (Check: 3 × 20 = 5 × 12 = 60.)")
mcq(M, "What is the value of 5x − 2 when x = 4?",
    ["18", "20", "22", "52"], 0,
    "5x means 5 × x.",
    "5 × 4 − 2 = 20 − 2 = 18.")
mcq(M, "How many lines of symmetry does a square have?",
    ["1", "2", "4", "Infinitely many"], 2,
    "Count the two diagonals and the two lines through the middles of opposite sides.",
    "A square has 4 lines of symmetry: 2 diagonals and 2 lines joining the midpoints of opposite sides.")
mcq(M, "In triangle ABC, ∠B = 50° and ∠C = 70°. Find the value of x.",
    ["50°", "60°", "70°", "120°"], 1,
    "The three angles of a triangle add up to 180°.",
    "x + 50° + 70° = 180°, so x = 180° − 120° = 60°.",
    diagram=TRIANGLE_SVG)
mcq(M, "What kind of angle do the hour hand and the minute hand of a clock make at exactly 3 o'clock?",
    ["Acute angle", "Right angle", "Obtuse angle", "Straight angle"], 1,
    "The minute hand is on 12 and the hour hand is on 3.",
    "From 12 to 3 is one quarter of a full turn: 360° ÷ 4 = 90°, a right angle.")
mcq(M, "The bar graph shows the number of books borrowed from a class library. On which day were the MOST books borrowed?",
    ["Monday", "Tuesday", "Thursday", "Friday"], 2,
    "Find the tallest bar.",
    "The tallest bar is Thursday's, which reaches 30 books.",
    diagram=BAR_SVG)
mcq(M, "Which of these numbers are even AND multiples of 3? (Select all that apply)",
    ["18", "27", "42", "50"], [0, 2],
    "Even: last digit is 0, 2, 4, 6 or 8. Multiple of 3: sum of digits divisible by 3.",
    "18 (even, 1+8 = 9) ✓; 27 is odd ✗; 42 (even, 4+2 = 6) ✓; 50 (5+0 = 5, not a multiple of 3) ✗.")
mcq(M, "The perimeter of a square is 36 cm. What is its area?",
    ["36 sq cm", "81 sq cm", "144 sq cm", "324 sq cm"], 1,
    "Find the side first: perimeter = 4 × side.",
    "Side = 36 ÷ 4 = 9 cm. Area = 9 × 9 = 81 sq cm.")

# 6 short answers x 2 = 12
short_num(M, f"Look at the bar graph again. How many books were borrowed in the whole week (Monday to Friday)?", BOOKS_TOTAL, 2,
          "Read the height of each bar, then add.",
          "15 + 25 + 10 + 30 + 20 = 100 books.",
          unit="books", diagram=BAR_SVG)
short_num(M, "Meena bought 1.25 kg of tomatoes and used 785 g of them. How many GRAMS of tomatoes are left?", 465, 2,
          "1 kg = 1000 g, so change 1.25 kg into grams first.",
          "1.25 kg = 1250 g. Left = 1250 − 785 = 465 g.",
          unit="g")
short_num(M, "How many numbers from 1 to 100 are divisible by BOTH 4 and 6?", 8, 2,
          "A number divisible by both 4 and 6 is a multiple of their LCM.",
          "LCM of 4 and 6 = 12. Multiples of 12 up to 100: 12, 24, 36, 48, 60, 72, 84, 96 – that is 8 numbers.")
short_num(M, "A rope 15.6 m long is cut into 4 pieces of equal length. How long is each piece?", 3.9, 2,
          "Divide 15.6 by 4.",
          "15.6 ÷ 4 = 3.9 m.",
          unit="m")
short_num(M, "Solve for x:  x/3 + 4 = 10", 18, 2,
          "Subtract 4 from both sides first, then multiply by 3.",
          "x/3 + 4 = 10 → x/3 = 6 → x = 18.")
short_num(M, "A shopkeeper had 1,250 kg of rice. He sold 3/5 of it. How many kg of rice are left?", 500, 2,
          "Find 3/5 of 1,250 first, or find the fraction that is left.",
          "Sold = 3/5 × 1250 = 750 kg. Left = 1250 − 750 = 500 kg. (Or: 2/5 × 1250 = 500 kg.)",
          unit="kg")

# 3 long answers x 4 = 12
subjective(M, "A rectangular garden is 20 m long and 15 m wide. A path 2 m wide is made all around it, OUTSIDE the garden.\n(a) Find the length and breadth of the garden together with the path.\n(b) Find the area of the garden.\n(c) Find the area of the path.\nShow your working.", 4,
           "(a) Length = 20 + 2 + 2 = 24 m; breadth = 15 + 2 + 2 = 19 m.\n(b) Area of garden = 20 × 15 = 300 sq m.\n(c) Area of garden + path = 24 × 19 = 456 sq m. Area of path = 456 − 300 = 156 sq m.\n\nMarking: (a) 1 mark, (b) 1 mark, (c) 2 marks (1 for 456, 1 for subtracting). Give part marks for correct method.",
           "The path adds 2 m on BOTH sides of the length and of the breadth.",
           lines=10, diagram=GARDEN_SVG)
subjective(M, "The ages of Aman and his brother Bhanu are in the ratio 3 : 5. The sum of their ages is 48 years.\n(a) Find the age of each brother.\n(b) What will be the ratio of their ages after 6 years? Give it in its simplest form.\n(c) How many years ago was Bhanu exactly twice as old as Aman?\nShow your working.", 4,
           "(a) Total parts = 3 + 5 = 8; 1 part = 48 ÷ 8 = 6. Aman = 3 × 6 = 18 years, Bhanu = 5 × 6 = 30 years.\n(b) After 6 years: 24 and 36. Ratio 24 : 36 = 2 : 3.\n(c) 6 years ago they were 12 and 24, and 24 = 2 × 12. So 6 years ago.\n(Trying values is fine: 1 year ago 17 & 29, 2 years ago 16 & 28, … 6 years ago 12 & 24.)\n\nMarking: (a) 1.5 marks, (b) 1.5 marks, (c) 1 mark.",
           "Split 48 into 3 + 5 = 8 equal parts.", lines=10)
subjective(M, "Three school bells ring at intervals of 12 minutes, 18 minutes and 24 minutes. They all ring together at 8:00 AM.\n(a) After how many minutes will they next ring together?\n(b) At what time will that be?\n(c) How many times will they ring together from 8:00 AM to 12:00 noon (count 8:00 AM too)?\nShow your working.", 4,
           "(a) LCM of 12, 18 and 24: 12 = 2²×3, 18 = 2×3², 24 = 2³×3 → LCM = 2³×3² = 72 minutes.\n(b) 8:00 AM + 72 min = 9:12 AM.\n(c) 8:00 to 12:00 = 240 minutes. Together at 0, 72, 144 and 216 minutes (8:00, 9:12, 10:24, 11:36). The next would be 288 min (12:48 PM), which is after noon. So 4 times.\n\nMarking: (a) 1.5 marks, (b) 1 mark, (c) 1.5 marks.",
           "'Ring together again' means a common multiple of all three intervals.", lines=10)

# ================= SECTION B : SCIENCE (40) =================
# 16 MCQ x 1 = 16
mcq(S, "Which of these foods is the richest source of PROTEIN?",
    ["Rice", "Pulses (dal)", "Sugar", "Butter"], 1,
    "Body-building foods.",
    "Pulses, beans, eggs, milk, fish and meat are rich in proteins. Rice and sugar mainly give carbohydrates; butter gives fat.")
mcq(S, "Which vitamin keeps our eyes healthy? Its deficiency causes night blindness.",
    ["Vitamin A", "Vitamin B1", "Vitamin C", "Vitamin D"], 0,
    "Found in carrots, papaya and milk.",
    "Vitamin A keeps the eyes and skin healthy. Lack of it causes night blindness (poor vision in dim light).")
mcq(S, "A food item is rubbed on a piece of paper. The paper shows an oily patch that lets light through. The food contains:",
    ["Starch", "Protein", "Fat", "Vitamin C"], 2,
    "Test with paper.",
    "An oily (translucent) patch on paper shows the presence of fat.")
mcq(S, "Jute fibre is obtained from which part of the jute plant?",
    ["Root", "Stem", "Leaf", "Seed"], 1,
    "Like coir comes from the coconut's husk, jute comes from …",
    "Jute fibre is obtained from the stem of the jute plant. (Cotton comes from the seed pods.)")
mcq(S, "Farmers separate the light husk from heavier grain with the help of wind. This method is called:",
    ["Threshing", "Winnowing", "Sieving", "Churning"], 1,
    "The wind blows the lighter part away.",
    "In winnowing, the mixture is dropped from a height; wind carries the light husk away and the heavier grains fall in a heap.")
mcq(S, "When muddy water is left undisturbed, the heavier mud settles at the bottom. This process is called:",
    ["Sedimentation", "Evaporation", "Condensation", "Filtration"], 0,
    "The settled layer is called sediment.",
    "Settling of heavier insoluble particles at the bottom is sedimentation. Pouring off the clear water afterwards is decantation.")
mcq(S, "Which of the following is an IRREVERSIBLE change?",
    ["Folding a paper", "Melting of wax", "Ripening of a mango", "Blowing up a balloon"], 2,
    "Can a ripe mango ever become raw again?",
    "A ripe mango cannot turn back into a raw mango, so ripening is irreversible. The other changes can be undone.")
mcq(S, "Which of these plants has FIBROUS roots?",
    ["Carrot", "Radish", "Wheat", "Mustard"], 2,
    "Grass-like plants have a bunch of thin roots of the same size.",
    "Wheat, maize, grass and rice have fibrous roots. Carrot, radish and mustard have tap roots.")
mcq(S, "The veins in a banana leaf run side by side along its length. This type of venation is called:",
    ["Reticulate venation", "Parallel venation", "Net venation", "Cross venation"], 1,
    "The veins do not form a net.",
    "When veins run parallel to each other, it is parallel venation. A net-like pattern is reticulate venation.")
mcq(S, "Which joint allows our arm to move in almost all directions at the shoulder?",
    ["Hinge joint", "Pivot joint", "Ball and socket joint", "Fixed joint"], 2,
    "A rounded bone end fits into a cup-like hollow.",
    "The shoulder has a ball and socket joint, so the arm can rotate in all directions.")
mcq(S, "An earthworm moves with the help of:",
    ["Legs and wings", "Muscles and tiny bristles", "Fins and tail", "Bones and joints"], 1,
    "It has no bones; it stretches and contracts its body.",
    "An earthworm has no bones. It moves by stretching and contracting its body muscles, and tiny bristles help it grip the soil.")
mcq(S, "Which feature helps a fish move easily through water?",
    ["Thick fur", "Streamlined body", "Long legs", "Large ears"], 1,
    "Think of the shape of a boat.",
    "A fish has a streamlined body (pointed at both ends), which lets water flow past it easily. Fins help it swim and steer.")
mcq(S, "Which of the following is a LUMINOUS object (gives out its own light)?",
    ["The Moon", "A mirror", "The Sun", "A book"], 2,
    "The Moon only reflects light.",
    "The Sun gives out its own light, so it is luminous. The Moon and a mirror only reflect light; a book does neither.")
mcq(S, "A shadow is formed when light is blocked by:",
    ["A transparent object", "An opaque object", "Clear water", "Air"], 1,
    "Light cannot pass through this kind of object at all.",
    "An opaque object does not let light pass through it, so a dark shadow forms behind it.")
mcq(S, "Which of these are attracted by a magnet? (Select all that apply)",
    ["Iron nail", "Rubber eraser", "Iron key", "Glass marble"], [0, 2],
    "Magnets attract iron, nickel and cobalt.",
    "Iron nail and iron key are made of iron, so they are attracted. Rubber and glass are non-magnetic.")
mcq(S, "In vermicomposting, which animals are used to turn kitchen waste into manure?",
    ["Ants", "Red worms", "Snails", "Houseflies"], 1,
    "'Vermi' means worm.",
    "Red worms eat kitchen and plant waste and turn it into rich manure called vermicompost.")

# 4 fill-in-the-blanks x 1 = 4
short_text(S, "Fill in the blank: Green plants make their own food using sunlight, water and carbon dioxide. This process is called ______.",
           ["photosynthesis", "photo synthesis"], "Photosynthesis", 1,
           "'Photo' means light.", "Photosynthesis: plants make food (glucose) from carbon dioxide and water using sunlight and chlorophyll.")
short_text(S, "Fill in the blank: Animals that eat ONLY plants, like cows and deer, are called ______.",
           ["herbivores", "herbivore", "herbivorous", "herbivorous animals"], "Herbivores", 1,
           "Plant-eaters.", "Herbivores eat only plants. Carnivores eat only animals; omnivores eat both.")
short_text(S, "Fill in the blank: A freely hanging bar magnet always comes to rest pointing in the ______ direction.",
           ["north-south", "north south", "northsouth", "n-s", "ns", "north to south", "north and south"], "North–South", 1,
           "This is how a compass works.", "A freely suspended magnet always rests in the North–South direction.")
short_text(S, "Fill in the blank: The thin blanket of air that surrounds the Earth is called the ______.",
           ["atmosphere"], "Atmosphere", 1,
           "It begins with 'atmo-'.", "The atmosphere is the layer of air around the Earth.")

# 2 label-the-diagram = 4 + 2
add(S, type="label", marks=4,
    text="The figure shows a flowering plant. Write the names of the parts marked 1 to 8.",
    diagram=PLANT_SVG, diagramCaption="Parts of a flowering plant",
    labels=PLANT_LABELS,
    hint="Above the ground is the shoot (stem, branches, leaves, flowers). Below the ground are the roots.",
    explanation="1 – Flower, 2 – Bud (a flower that has not opened yet), 3 – Fruit, 4 – Leaf, 5 – Stem, 6 – Branch, 7 – Tap root (the main root), 8 – Lateral root (the smaller side roots).")
add(S, type="label", marks=2,
    text="The figure shows a torch bulb. Name the parts marked 1 to 4. (Both pointers marked 4 show the same kind of part.)",
    diagram=BULB_SVG, diagramCaption="Inside a torch bulb",
    labels=BULB_LABELS,
    hint="Electricity enters and leaves the bulb through its two metal ends.",
    explanation="1 – Glass case, 2 – Filament (the thin coil that glows), 3 – Thick wires that support the filament, 4 – Terminals (the metal side case and the metal tip at the bottom are the bulb's two terminals).")

# 4 short subjective x 2 = 8
subjective(S, "What is a balanced diet? Why is it important for growing children?", 2,
           "A balanced diet contains all the nutrients – carbohydrates, proteins, fats, vitamins and minerals – along with roughage and water, in the right amounts.\nIt is important because it gives energy, helps the body grow and repair itself, and protects it from deficiency diseases.\n\nMarking: meaning 1 mark, importance 1 mark.",
           "Think of all the nutrients together.")
subjective(S, "Give ONE difference between tap roots and fibrous roots, with one example of each.", 2,
           "Tap root: one main thick root with smaller side (lateral) roots, e.g. carrot, radish, mustard, mango.\nFibrous roots: a bunch of thin roots of about the same size with no main root, e.g. wheat, grass, maize, rice, onion.\n\nMarking: difference 1 mark, examples ½ mark each.",
           "Is there one main root or many similar roots?")
subjective(S, "Neha put a new cell in her torch but the bulb did not glow. On looking closely she saw that the filament was broken. Why did the bulb not glow?", 2,
           "A broken filament makes a gap in the path of electricity, so the circuit is incomplete (open). Current cannot flow through the bulb, so it does not glow. Such a bulb is called a fused bulb.\n\nMarking: 'gap / incomplete circuit' 1 mark, 'current cannot flow' 1 mark.",
           "Electricity needs a complete path.")
subjective(S, "What are the 'three Rs' that help us reduce waste? Explain any ONE with an example.", 2,
           "Reduce, Reuse and Recycle.\nExample – Reuse: using old jam bottles to store spices / using the blank side of paper. Reduce: carrying a cloth bag instead of taking new plastic bags. Recycle: old newspapers and plastic are processed into new paper/plastic things.\n\nMarking: three Rs 1 mark, one explained with example 1 mark.",
           "R… , R… , R… .")

# 2 long subjective x 3 = 6
subjective(S, "Rohan accidentally mixed some common salt with sand. Explain, step by step, how he can get back BOTH the sand and the salt. Name each method used.", 3,
           "1. Add water to the mixture and stir – the salt dissolves, the sand does not (dissolving).\n2. Filter the mixture through filter paper – the sand stays on the paper and the salt solution passes through (filtration). Dry the sand. (Decantation can also be used to pour off the solution.)\n3. Heat the salt solution (or keep it in the sun) until all the water evaporates – the salt is left behind (evaporation).\n\nMarking: 1 mark for each correct step with the method named.",
           "Salt dissolves in water but sand does not.")
subjective(S, "(a) Name the THREE things needed to form a shadow.\n(b) Why is the shadow of a red ball black and not red?\n(c) At what time of the day is your shadow the shortest? Why?", 3,
           "(a) A source of light, an opaque object, and a screen (a surface on which the shadow falls).\n(b) A shadow is just the dark area where light is blocked by the object. No light reaches there, so it is dark (black) whatever the colour of the object.\n(c) Around noon (midday), because the Sun is almost overhead.\n\nMarking: 1 mark each for (a), (b), (c).",
           "A shadow is where light does not reach.")

# ================= SECTION C : HINDI (20) =================
PASSAGE_ID = "hindi-passage-1"
passages = {
    PASSAGE_ID: {
        "title": "अपठित गद्यांश – ध्यान से पढ़िए",
        "text": (
            "मीना कक्षा छह में पढ़ती थी। एक दिन विद्यालय से लौटते समय उसे सड़क के किनारे एक बटुआ "
            "पड़ा मिला। बटुए में कुछ रुपये और एक कागज़ पर किसी का पता लिखा था। मीना के मन में आया कि "
            "इन रुपयों से वह नई किताबें खरीद सकती है, पर उसने तुरंत सोचा कि जिसका बटुआ खोया है, वह "
            "कितना परेशान होगा। वह अपनी माँ के साथ उस पते पर गई। वहाँ एक बूढ़े दादाजी रहते थे। बटुआ "
            "देखकर उनकी आँखों में आँसू आ गए। उन्होंने बताया कि ये रुपये उनकी दवाइयों के लिए थे। दादाजी ने "
            "मीना को ढेर सारा आशीर्वाद दिया। अगले दिन प्रधानाचार्य जी ने प्रार्थना-सभा में मीना की "
            "ईमानदारी की प्रशंसा की।"
        ),
    }
}

mcq(H, "मीना को बटुआ कहाँ मिला?",
    ["विद्यालय में", "सड़क के किनारे", "बाज़ार में", "बस में"], 1,
    "गद्यांश की दूसरी पंक्ति पढ़िए।", "'उसे सड़क के किनारे एक बटुआ पड़ा मिला।'", passageId=PASSAGE_ID)
mcq(H, "बटुए में रखे रुपये किस काम के लिए थे?",
    ["किताबें खरीदने के लिए", "दादाजी की दवाइयों के लिए", "घर का किराया देने के लिए", "मिठाई खरीदने के लिए"], 1,
    "दादाजी ने क्या बताया?", "दादाजी ने बताया कि 'ये रुपये उनकी दवाइयों के लिए थे।'", passageId=PASSAGE_ID)
mcq(H, "मीना बटुआ लौटाने किसके साथ गई?",
    ["अपनी सहेली के साथ", "अपने भाई के साथ", "अपनी माँ के साथ", "अकेली"], 2,
    "बटुए में लिखे पते पर कौन गया?", "'वह अपनी माँ के साथ उस पते पर गई।'", passageId=PASSAGE_ID)
mcq(H, "इस गद्यांश से हमें क्या शिक्षा मिलती है?",
    ["मिली हुई चीज़ अपने पास रख लेनी चाहिए", "हमें सदा ईमानदार रहना चाहिए",
     "अनजान लोगों के घर नहीं जाना चाहिए", "हमेशा नई किताबें खरीदनी चाहिए"], 1,
    "प्रधानाचार्य जी ने किस गुण की प्रशंसा की?", "मीना ने बटुआ लौटाकर ईमानदारी दिखाई। शिक्षा: हमें सदा ईमानदार रहना चाहिए।",
    passageId=PASSAGE_ID)

mcq(H, "'सच' शब्द का विलोम (उल्टा अर्थ) क्या है?", ["सत्य", "झूठ", "सही", "ठीक"], 1,
    "जो सच न हो।", "सच का विलोम है झूठ। (सत्य – सच का पर्यायवाची है।)")
mcq(H, "'सूरज' शब्द का पर्यायवाची (समान अर्थ) शब्द कौन-सा है?", ["चंद्रमा", "रवि", "तारा", "बादल"], 1,
    "दिनकर, भानु, …", "सूरज के पर्यायवाची: रवि, सूर्य, दिनकर, भानु। चंद्रमा = चाँद।")
mcq(H, "निम्नलिखित में से भाववाचक संज्ञा कौन-सी है?", ["मीठा", "मिठाई", "मिठास", "आम"], 2,
    "जो किसी गुण या भाव का नाम हो, जिसे देखा-छुआ न जा सके।", "'मिठास' एक गुण (भाव) का नाम है – भाववाचक संज्ञा। मीठा – विशेषण; मिठाई, आम – जातिवाचक संज्ञा।")
mcq(H, "'पुस्तक' शब्द का बहुवचन क्या है?", ["पुस्तकें", "पुस्तकों", "पुस्तके", "पुस्तकाएँ"], 0,
    "अ-कारांत स्त्रीलिंग शब्द में 'एँ/एं' लगता है।", "पुस्तक → पुस्तकें (जैसे बात → बातें)।")
mcq(H, "'घोड़ा' शब्द का स्त्रीलिंग क्या है?", ["घोड़ी", "घोड़िन", "घोड़नी", "घोड़ाइन"], 0,
    "लड़का → लड़की", "आ-कारांत पुल्लिंग शब्द में 'आ' → 'ई': घोड़ा → घोड़ी।")
mcq(H, "'बच्चे मैदान में खेल रहे हैं।' – इस वाक्य में क्रिया कौन-सी है?", ["बच्चे", "मैदान", "में", "खेल रहे हैं"], 3,
    "जो शब्द काम का होना या करना बताए।", "'खेल रहे हैं' काम के होने को बताता है, इसलिए यह क्रिया है।")
mcq(H, "'जो ईश्वर में विश्वास करता हो' – इसके लिए एक शब्द है:", ["नास्तिक", "आस्तिक", "पुजारी", "भक्त"], 1,
    "इसका उल्टा 'नास्तिक' है।", "ईश्वर में विश्वास करने वाला – आस्तिक; विश्वास न करने वाला – नास्तिक।")
mcq(H, "मुहावरा 'आँखों का तारा' का अर्थ है:", ["बहुत प्यारा", "आँख में चोट लगना", "रात में तारे देखना", "बहुत चालाक"], 0,
    "माँ के लिए उसका बच्चा …", "'आँखों का तारा' = बहुत प्यारा। उदाहरण: छोटा मोहन अपनी दादी की आँखों का तारा है।")

HINDI_TYPING = "\n\n(आप हिंदी में टाइप कर सकते हैं, या रोमन अक्षरों में (Hinglish) लिख सकते हैं, या काग़ज़ पर लिखकर नीचे 'I wrote my answer on paper' पर टिक करें।)"

subjective(H, "नीचे दिए गए वाक्यों को शुद्ध करके लिखिए:\n(क) मैं कल दिल्ली जाऊँगी था।\n(ख) सीता खाना खा रहा है।\n(ग) बच्चे पार्क में खेलता है।" + HINDI_TYPING, 3,
           "(क) मैं कल दिल्ली जाऊँगी। (या: मैं कल दिल्ली गई थी।)\n(ख) सीता खाना खा रही है।\n(ग) बच्चे पार्क में खेलते हैं।\n\nअंक: हर सही वाक्य के लिए 1 अंक।",
           "कर्ता के लिंग, वचन और काल के अनुसार क्रिया बदलती है।", lines=6)
subjective(H, "अपने विद्यालय के प्रधानाचार्य को दो दिन के अवकाश (छुट्टी) के लिए एक प्रार्थना-पत्र लिखिए। (कारण: बड़ी बहन का विवाह)" + HINDI_TYPING, 5,
           "नमूना:\nसेवा में,\nप्रधानाचार्य जी,\nसरस्वती विद्या मंदिर, जयपुर\n\nविषय: दो दिन के अवकाश हेतु प्रार्थना-पत्र\n\nमहोदय,\nसविनय निवेदन है कि मेरी बड़ी बहन का विवाह 12 और 13 तारीख़ को है। विवाह में शामिल होने के कारण मैं इन दो दिनों विद्यालय नहीं आ सकूँगा/सकूँगी। अतः आपसे प्रार्थना है कि मुझे दो दिन का अवकाश देने की कृपा करें।\n\nधन्यवाद।\n\nआपका आज्ञाकारी शिष्य / आपकी आज्ञाकारिणी शिष्या\nनाम: अमित\nकक्षा: छह\nदिनांक: 10 जनवरी\n\nअंक: प्रारूप (सेवा में, विषय, संबोधन, समापन, नाम-दिनांक) 2, विषय-वस्तु 2, भाषा 1।",
           "सेवा में → विषय → महोदय → निवेदन → धन्यवाद → नाम, कक्षा, दिनांक।", lines=14)

# ---------------------------------------------------------------- paper

sections = [
    {"id": M, "title": "Section A – Mathematics",
     "instructions": "16 MCQs (1 mark), 6 short answers (2 marks), 3 long answers (4 marks). Show working in long answers."},
    {"id": S, "title": "Section B – Science",
     "instructions": "16 MCQs (1 mark), 4 fill-in-the-blanks (1 mark), 2 diagram labelling, 6 written answers (2–3 marks)."},
    {"id": H, "title": "Section C – Hindi (2nd Language)",
     "instructions": "अपठित गद्यांश (4), व्याकरण (8), वाक्य शुद्धि (3), प्रार्थना-पत्र लेखन (5)।"},
]

total = sum(q["marks"] for q in questions)
by_section = {s["id"]: sum(q["marks"] for q in questions if q["section"] == s["id"]) for s in sections}
assert total == 100, total
assert by_section == {M: 40, S: 40, H: 20}, by_section
assert BOOKS_TOTAL == 100

paper = {
    "id": "admission-class-7-mock-2",
    "title": "Class 7 Admission Test – Mock Paper 2",
    "description": "2-hour aptitude test for admission to Class 7: Mathematics (40), Science (40) and Hindi as 2nd language (20). MCQs, short answers, diagram labelling and written answers. All-new questions (different from Mock Paper 1).",
    "durationMinutes": 120,
    "totalMarks": total,
    "instructions": [
        "Time allowed: 2 hours. Maximum marks: 100.",
        "The paper has three sections: A – Mathematics (40), B – Science (40), C – Hindi (20).",
        "All questions are compulsory. There is no negative marking.",
        "Keep a rough sheet, pencil and eraser ready. Calculators are NOT allowed.",
        "For written answers you may type, or write on paper and tick 'I wrote my answer on paper'.",
        "Your answers are saved automatically – if the page reloads, open the paper again and choose Resume.",
        "Written answers are checked by a parent/teacher after you submit.",
    ],
    "sections": sections,
    "passages": passages,
    "questions": questions,
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(paper, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"Wrote {OUT}: {len(questions)} questions, {total} marks {by_section}")
