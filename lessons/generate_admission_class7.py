"""Generates lessons/admission-class-7-mock-1.json

Class 7 admission / aptitude mock test (tests Class 6 level concepts).
Mathematics 40 + Science 40 + Hindi (2nd language) 20 = 100 marks, 120 minutes.

Question types used (see index.html for the engine side):
  mcq        - options + correctIndices (auto-graded)
  short      - one-line answer, auto-graded (answerType number|text)
  label      - diagram with numbered pointers, one box per number (auto-graded, partial marks)
  subjective - written answer, graded by a parent/teacher on the results screen

Run:  python3 lessons/generate_admission_class7.py
"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "admission-class-7-mock-1.json")

# ---------------------------------------------------------------- diagrams (inline SVG)

def num_label(n, x, y, tx, ty):
    """Leader line from target (tx,ty) to a numbered circle at (x,y)."""
    return (
        f'<line x1="{tx}" y1="{ty}" x2="{x}" y2="{y}" stroke="#334155" stroke-width="1.3"/>'
        f'<circle cx="{tx}" cy="{ty}" r="2.5" fill="#334155"/>'
        f'<circle cx="{x}" cy="{y}" r="13" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>'
        f'<text x="{x}" y="{y + 5}" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f172a">{n}</text>'
    )


FLOWER_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 380" font-family="Arial, sans-serif">'
    '<rect width="420" height="380" fill="#ffffff"/>'
    # stalk
    '<path d="M204 300 L204 372 L216 372 L216 300 Z" fill="#7cb342" stroke="#33691e" stroke-width="1.5"/>'
    # sepals
    '<path d="M185 300 Q140 300 118 270 Q160 276 192 292 Z" fill="#8bc34a" stroke="#33691e" stroke-width="1.5"/>'
    '<path d="M235 300 Q280 300 302 270 Q260 276 228 292 Z" fill="#8bc34a" stroke="#33691e" stroke-width="1.5"/>'
    # petals
    '<path d="M190 292 Q100 262 92 140 Q150 175 198 284 Z" fill="#f8bbd0" stroke="#c2185b" stroke-width="1.5"/>'
    '<path d="M230 292 Q320 262 328 140 Q270 175 222 284 Z" fill="#f8bbd0" stroke="#c2185b" stroke-width="1.5"/>'
    # receptacle
    '<ellipse cx="210" cy="296" rx="34" ry="11" fill="#9ccc65" stroke="#33691e" stroke-width="1.5"/>'
    # stamens (filament + anther)
    '<path d="M192 288 Q172 230 160 182" fill="none" stroke="#f9a825" stroke-width="3"/>'
    '<ellipse cx="158" cy="168" rx="9" ry="16" fill="#ffb300" stroke="#e65100" stroke-width="1.5" transform="rotate(-15 158 168)"/>'
    '<path d="M228 288 Q248 230 260 182" fill="none" stroke="#f9a825" stroke-width="3"/>'
    '<ellipse cx="262" cy="168" rx="9" ry="16" fill="#ffb300" stroke="#e65100" stroke-width="1.5" transform="rotate(15 262 168)"/>'
    # ovary + ovules
    '<ellipse cx="210" cy="258" rx="25" ry="32" fill="#c5e1a5" stroke="#33691e" stroke-width="1.5"/>'
    '<circle cx="201" cy="246" r="5" fill="#fff59d" stroke="#827717"/>'
    '<circle cx="219" cy="246" r="5" fill="#fff59d" stroke="#827717"/>'
    '<circle cx="201" cy="266" r="5" fill="#fff59d" stroke="#827717"/>'
    '<circle cx="219" cy="266" r="5" fill="#fff59d" stroke="#827717"/>'
    # style + stigma
    '<path d="M205 228 L206 142 L214 142 L215 228 Z" fill="#aed581" stroke="#33691e" stroke-width="1.5"/>'
    '<ellipse cx="210" cy="136" rx="17" ry="9" fill="#7cb342" stroke="#33691e" stroke-width="1.5"/>'
    # numbered pointers
    + num_label(1, 380, 62, 226, 134)    # stigma
    + num_label(2, 380, 195, 215, 192)   # style
    + num_label(3, 380, 268, 224, 281)   # ovary
    + num_label(4, 40, 345, 201, 266)    # ovule
    + num_label(5, 40, 100, 150, 163)    # anther
    + num_label(6, 40, 235, 174, 232)    # filament
    + num_label(7, 40, 168, 125, 205)    # petal
    + num_label(8, 40, 295, 150, 289)    # sepal
    + '</svg>'
)

FLOWER_LABELS = [
    {"n": 1, "answer": "Stigma", "accepted": ["stigma"]},
    {"n": 2, "answer": "Style", "accepted": ["style"]},
    {"n": 3, "answer": "Ovary", "accepted": ["ovary"]},
    {"n": 4, "answer": "Ovule", "accepted": ["ovule", "ovules", "egg", "eggs"]},
    {"n": 5, "answer": "Anther", "accepted": ["anther", "anthers"]},
    {"n": 6, "answer": "Filament", "accepted": ["filament", "filaments"]},
    {"n": 7, "answer": "Petal", "accepted": ["petal", "petals", "corolla"]},
    {"n": 8, "answer": "Sepal", "accepted": ["sepal", "sepals", "calyx"]},
]


def _veins():
    # (start x on midrib, end x, end y top, end y bottom) - inside the leaf outline
    veins = [(150, 180, 96, 164), (195, 225, 84, 176), (240, 270, 85, 175), (285, 315, 98, 162), (325, 350, 116, 144)]
    out = ""
    for x0, x1, yt, yb in veins:
        out += f'<path d="M{x0} 130 Q{x0 + 12} {(130 + yt) // 2 + 6} {x1} {yt}" fill="none" stroke="#1b5e20" stroke-width="1.6"/>'
        out += f'<path d="M{x0} 130 Q{x0 + 12} {(130 + yb) // 2 - 6} {x1} {yb}" fill="none" stroke="#1b5e20" stroke-width="1.6"/>'
    return out


LEAF_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 260" font-family="Arial, sans-serif">'
    '<rect width="420" height="260" fill="#ffffff"/>'
    '<path d="M25 126 L112 127 L112 133 L25 134 Z" fill="#66bb6a" stroke="#2e7d32" stroke-width="1.5"/>'
    '<path d="M110 130 Q245 20 380 130 Q245 240 110 130 Z" fill="#81c784" stroke="#2e7d32" stroke-width="2"/>'
    '<line x1="110" y1="130" x2="374" y2="130" stroke="#1b5e20" stroke-width="3"/>'
    + _veins()
    + num_label(1, 230, 25, 228, 110)    # lamina
    + num_label(2, 320, 235, 300, 130)   # midrib
    + num_label(3, 180, 240, 210, 154)   # vein
    + num_label(4, 60, 62, 60, 128)      # petiole
    + '</svg>'
)

LEAF_LABELS = [
    {"n": 1, "answer": "Lamina (leaf blade)", "accepted": ["lamina", "leaf blade", "blade"]},
    {"n": 2, "answer": "Midrib", "accepted": ["midrib", "mid rib", "mid-rib"]},
    {"n": 3, "answer": "Vein", "accepted": ["vein", "veins"]},
    {"n": 4, "answer": "Petiole (leaf stalk)", "accepted": ["petiole", "leaf stalk", "stalk"]},
]

CIRCUIT_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 220" font-family="Arial, sans-serif">'
    '<rect width="360" height="220" fill="#ffffff"/>'
    '<g stroke="#1e293b" stroke-width="3" fill="none">'
    '<line x1="60" y1="50" x2="162" y2="50"/><line x1="198" y1="50" x2="300" y2="50"/>'
    '<line x1="300" y1="50" x2="300" y2="170"/>'
    '<line x1="300" y1="170" x2="210" y2="170"/><line x1="150" y1="170" x2="60" y2="170"/>'
    '<line x1="60" y1="170" x2="60" y2="115"/><line x1="60" y1="100" x2="60" y2="50"/>'
    '</g>'
    # cell
    '<line x1="38" y1="100" x2="82" y2="100" stroke="#1e293b" stroke-width="3"/>'
    '<line x1="50" y1="115" x2="70" y2="115" stroke="#1e293b" stroke-width="6"/>'
    '<text x="92" y="113" font-size="15" fill="#0f172a">Cell</text>'
    # bulb
    '<circle cx="180" cy="50" r="18" fill="#fffde7" stroke="#1e293b" stroke-width="3"/>'
    '<path d="M168 50 Q174 36 180 50 Q186 64 192 50" fill="none" stroke="#f57f17" stroke-width="2"/>'
    '<text x="180" y="22" text-anchor="middle" font-size="15" fill="#0f172a">Bulb</text>'
    # open switch
    '<circle cx="210" cy="170" r="4" fill="#1e293b"/><circle cx="150" cy="170" r="4" fill="#1e293b"/>'
    '<line x1="150" y1="170" x2="200" y2="138" stroke="#1e293b" stroke-width="3"/>'
    '<text x="180" y="200" text-anchor="middle" font-size="15" fill="#0f172a">Switch</text>'
    '</svg>'
)

ANGLE_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 210" font-family="Arial, sans-serif">'
    '<rect width="420" height="210" fill="#ffffff"/>'
    '<line x1="30" y1="170" x2="390" y2="170" stroke="#1e293b" stroke-width="2.5"/>'
    '<line x1="210" y1="170" x2="341" y2="78" stroke="#1e293b" stroke-width="2.5"/>'
    '<line x1="210" y1="170" x2="142" y2="25" stroke="#1e293b" stroke-width="2.5"/>'
    '<path d="M245 170 A35 35 0 0 0 238.7 149.9" fill="none" stroke="#2563eb" stroke-width="2"/>'
    '<path d="M232.9 153.9 A28 28 0 0 0 198.2 144.6" fill="none" stroke="#dc2626" stroke-width="2"/>'
    '<path d="M195.2 138.3 A35 35 0 0 0 175 170" fill="none" stroke="#16a34a" stroke-width="2"/>'
    '<text x="262" y="158" font-size="16" fill="#1d4ed8">35°</text>'
    '<text x="222" y="114" font-size="18" font-style="italic" font-weight="bold" fill="#b91c1c">x</text>'
    '<text x="140" y="142" font-size="16" fill="#15803d">65°</text>'
    '<circle cx="210" cy="170" r="3.5" fill="#1e293b"/>'
    '<text x="22" y="194" font-size="16" font-weight="bold">A</text>'
    '<text x="386" y="194" font-size="16" font-weight="bold">B</text>'
    '<text x="204" y="194" font-size="16" font-weight="bold">O</text>'
    '</svg>'
)

LSHAPE_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 280" font-family="Arial, sans-serif">'
    '<rect width="380" height="280" fill="#ffffff"/>'
    '<path d="M60 40 L210 40 L210 115 L310 115 L310 240 L60 240 Z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="2.5"/>'
    '<text x="135" y="30" text-anchor="middle" font-size="15">6 cm</text>'
    '<text x="218" y="83" font-size="15">3 cm</text>'
    '<text x="260" y="107" text-anchor="middle" font-size="15">4 cm</text>'
    '<text x="318" y="183" font-size="15">5 cm</text>'
    '<text x="185" y="262" text-anchor="middle" font-size="15">10 cm</text>'
    '<text x="12" y="145" font-size="15">8 cm</text>'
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
mcq(M, "What is the smallest 5-digit number that can be made using the digits 3, 0, 7, 1 and 5 (each digit used only once)?",
    ["01357", "10357", "13057", "10375"], 1,
    "A number cannot start with 0.",
    "Put the smallest non-zero digit first (1), then 0, then the rest in increasing order: 10357.")
mcq(M, "Estimate 5,290 + 17,986 by rounding each number to the nearest thousand.",
    ["22,000", "23,000", "24,000", "23,300"], 1,
    "5,290 is close to 5,000 and 17,986 is close to 18,000.",
    "5,290 ≈ 5,000 and 17,986 ≈ 18,000, so the estimate is 5,000 + 18,000 = 23,000.")
mcq(M, "What is the HCF of 36 and 48?",
    ["6", "12", "18", "144"], 1,
    "Find the biggest number that divides both exactly.",
    "36 = 2×2×3×3 and 48 = 2×2×2×2×3. Common factors: 2×2×3 = 12.")
mcq(M, "What is the LCM of 12, 15 and 20?",
    ["30", "60", "120", "180"], 1,
    "Find the smallest number that all three divide exactly.",
    "12 = 2²×3, 15 = 3×5, 20 = 2²×5. LCM = 2²×3×5 = 60.")
mcq(M, "Which of the following is a prime number?",
    ["51", "57", "61", "91"], 2,
    "Check divisibility by 3 and 7.",
    "51 = 3×17, 57 = 3×19, 91 = 7×13. Only 61 has exactly two factors (1 and 61).")
mcq(M, "Find the value of (−8) + 5 − (−3).",
    ["−6", "0", "6", "−16"], 1,
    "Subtracting a negative number is the same as adding it.",
    "(−8) + 5 = −3. Then −3 − (−3) = −3 + 3 = 0.")
mcq(M, "Which of these fractions is the largest?",
    ["3/4", "5/8", "7/12", "2/3"], 0,
    "Convert them to the same denominator (24).",
    "3/4 = 18/24, 5/8 = 15/24, 7/12 = 14/24, 2/3 = 16/24. The largest is 3/4.")
mcq(M, "Which fraction is equal to 0.375?",
    ["3/8", "3/75", "37/5", "375/100"], 0,
    "0.375 = 375/1000. Simplify it.",
    "0.375 = 375/1000. Divide top and bottom by 125: 3/8.")
mcq(M, "What is the ratio of 40 minutes to 2 hours in its simplest form?",
    ["1 : 3", "20 : 1", "2 : 5", "1 : 2"], 0,
    "Change both to the same unit first.",
    "2 hours = 120 minutes. 40 : 120 = 1 : 3.")
mcq(M, "If 7 pens cost ₹84, how much will 12 such pens cost?",
    ["₹132", "₹144", "₹156", "₹168"], 1,
    "Find the cost of one pen first (unitary method).",
    "1 pen = 84 ÷ 7 = ₹12. 12 pens = 12 × 12 = ₹144.")
mcq(M, "Sita is x years old. Her father's age is 4 years more than 3 times Sita's age. Which expression shows her father's age?",
    ["4x + 3", "3x + 4", "3(x + 4)", "x + 12"], 1,
    "First '3 times x', then 'add 4'.",
    "3 times Sita's age = 3x; 4 years more = 3x + 4.")
mcq(M, "What comes next in the pattern: 2, 6, 12, 20, 30, ___ ?",
    ["40", "42", "44", "36"], 1,
    "Look at the differences between the numbers.",
    "Differences are 4, 6, 8, 10, so the next difference is 12. 30 + 12 = 42.")
mcq(M, "In the figure, AOB is a straight line. Find the value of x.",
    ["80°", "90°", "100°", "70°"], 0,
    "Angles on a straight line add up to 180°.",
    "35° + x + 65° = 180°, so x = 180° − 100° = 80°.",
    diagram=ANGLE_SVG)
mcq(M, "Which of these numbers are divisible by BOTH 3 and 4? (Select all that apply)",
    ["48", "64", "84", "90"], [0, 2],
    "Divisible by 3: sum of digits divisible by 3. Divisible by 4: last two digits divisible by 4.",
    "48 (4+8=12, 48÷4=12) ✓; 64 (6+4=10, not divisible by 3) ✗; 84 (8+4=12, 84÷4=21) ✓; 90 (90÷4 is not exact) ✗.")
mcq(M, "Look at the figure (all corners are right angles). What is its area?",
    ["80 sq cm", "68 sq cm", "72 sq cm", "36 sq cm"], 1,
    "Think of it as a big 10 cm × 8 cm rectangle with a small rectangle cut out.",
    "Big rectangle = 10 × 8 = 80 sq cm. Cut-out = 4 × 3 = 12 sq cm. Area = 80 − 12 = 68 sq cm.",
    diagram=LSHAPE_SVG)
mcq(M, "In a pictograph, one ☺ stands for 4 students. The 'Cricket' row shows 6½ symbols. How many students like cricket?",
    ["24", "26", "28", "13"], 1,
    "Half a symbol stands for half of 4.",
    "6 symbols = 6 × 4 = 24 students, half a symbol = 2 students. Total = 26.")

# 6 short answers x 2 = 12
short_num(M, "Find the perimeter of the figure (all corners are right angles).", 36, 2,
          "Add the lengths of all six sides.",
          "6 + 3 + 4 + 5 + 10 + 8 = 36 cm. (It is the same as the perimeter of the full 10 × 8 rectangle.)",
          unit="cm", diagram=LSHAPE_SVG)
short_num(M, "A train leaves the station at 9:45 AM and reaches its destination at 2:20 PM the same day. How long is the journey in MINUTES?", 275, 2,
          "Count 9:45 → 12:00 → 2:20.",
          "9:45 AM to 12:00 noon = 2 h 15 min; 12:00 to 2:20 PM = 2 h 20 min. Total = 4 h 35 min = 4×60 + 35 = 275 minutes.",
          unit="minutes")
short_num(M, "Find the value of 3/4 of 2/3 of 120.", 60, 2,
          "'of' means multiply. Work from the right.",
          "2/3 of 120 = 80. 3/4 of 80 = 60.")
short_num(M, "Ravi had ₹500. He spent ₹125.50 on books and ₹78.75 on a toy. How much money is left with him?", 295.75, 2,
          "Add what he spent, then subtract from 500.",
          "Spent = 125.50 + 78.75 = ₹204.25. Left = 500.00 − 204.25 = ₹295.75.",
          unit="₹")
short_num(M, "Solve for x:  5x − 7 = 23", 6, 2,
          "Add 7 to both sides first.",
          "5x − 7 = 23 → 5x = 30 → x = 6.")
short_num(M, "What is the smallest number which, when divided by 6, 8 and 12, leaves a remainder of 5 in each case?", 29, 2,
          "Find the LCM of 6, 8 and 12, then add the remainder.",
          "LCM of 6, 8, 12 = 24. Required number = 24 + 5 = 29.")

# 3 long answers x 4 = 12
subjective(M, "A rectangular field is 45 m long and 30 m wide.\n(a) Find the perimeter of the field.\n(b) Find the cost of fencing it once at ₹15 per metre.\n(c) If a farmer puts wire around the field 3 times, what total length of wire is needed?\nShow your working.", 4,
           "(a) Perimeter = 2 × (45 + 30) = 2 × 75 = 150 m.\n(b) Cost = 150 × 15 = ₹2,250.\n(c) Wire for 3 rounds = 3 × 150 = 450 m.\n\nMarking: (a) 1.5 marks, (b) 1.5 marks, (c) 1 mark. Give part marks for correct method.",
           "Perimeter of rectangle = 2 × (length + breadth).", lines=10)
subjective(M, "Riya read 2/5 of a storybook on Monday and 1/3 of the book on Tuesday.\n(a) What fraction of the book did she read in the two days?\n(b) What fraction of the book is still left?\n(c) If the book has 300 pages, how many pages are left?\nShow your working.", 4,
           "(a) 2/5 + 1/3 = 6/15 + 5/15 = 11/15.\n(b) Left = 1 − 11/15 = 4/15.\n(c) 4/15 of 300 = 300 ÷ 15 × 4 = 20 × 4 = 80 pages.\n\nMarking: (a) 1.5 marks, (b) 1 mark, (c) 1.5 marks.",
           "Use LCM of 5 and 3 to add the fractions.", lines=10)
subjective(M, "Matchstick pattern: 1 square needs 4 matchsticks, 2 squares in a row need 7 matchsticks, 3 squares in a row need 10 matchsticks.\n(a) How many matchsticks are needed for 5 squares in a row?\n(b) Write a rule for the number of matchsticks needed for n squares.\n(c) How many squares in a row can be made with 61 matchsticks?", 4,
           "(a) Each new square adds 3 sticks: 4, 7, 10, 13, 16 → 16 matchsticks.\n(b) Matchsticks = 3n + 1.\n(c) 3n + 1 = 61 → 3n = 60 → n = 20 squares.\n\nMarking: (a) 1 mark, (b) 1.5 marks, (c) 1.5 marks.",
           "How many new sticks does each extra square add?", lines=10)

# ================= SECTION B : SCIENCE (40) =================
# 16 MCQ x 1 = 16
mcq(S, "Rice, wheat and potatoes are rich in which nutrient that mainly gives us energy?",
    ["Proteins", "Carbohydrates", "Vitamins", "Minerals"], 1,
    "Energy-giving foods.",
    "Rice, wheat and potatoes are rich in carbohydrates (starch), which give us energy.")
mcq(S, "Deficiency of Vitamin C causes which disease?",
    ["Rickets", "Scurvy", "Night blindness", "Beriberi"], 1,
    "Bleeding gums is a sign of this disease.",
    "Lack of Vitamin C causes scurvy (bleeding gums, slow healing of wounds). Rickets – Vitamin D, night blindness – Vitamin A, beriberi – Vitamin B1.")
mcq(S, "A few drops of iodine solution are added to a food sample and it turns blue-black. This shows that the food contains:",
    ["Protein", "Fat", "Starch", "Vitamin"], 2,
    "Iodine test.",
    "Iodine turns blue-black in the presence of starch.")
mcq(S, "Which method is used to get salt from sea water?",
    ["Filtration", "Sedimentation", "Evaporation", "Winnowing"], 2,
    "Water is heated by the sun in salt pans.",
    "Sea water is kept in shallow pits; the water evaporates and salt is left behind.")
mcq(S, "Which is the easiest way to separate iron pins mixed with sand?",
    ["Sieving", "Using a magnet", "Handpicking", "Decantation"], 1,
    "Iron is attracted by…",
    "A magnet attracts the iron pins and leaves the sand behind.")
mcq(S, "Which of the following is a REVERSIBLE change?",
    ["Burning of paper", "Melting of ice", "Cooking of rice", "Rusting of iron"], 1,
    "Can you get the original substance back?",
    "Melted ice (water) can be frozen back into ice. The other changes cannot be reversed.")
mcq(S, "Which type of joint is found at our elbow?",
    ["Ball and socket joint", "Hinge joint", "Pivot joint", "Fixed joint"], 1,
    "It moves only back and forth, like a door.",
    "The elbow has a hinge joint – it allows movement in one direction only, like a door hinge.")
mcq(S, "Which of these helps a camel to live in the desert?",
    ["Thick fur to keep warm", "Long legs and ability to go without water for many days",
     "Webbed feet for swimming", "Gills for breathing"], 1,
    "Deserts are hot, sandy and have very little water.",
    "Long legs keep the camel's body away from hot sand, and it can survive many days without water. Very little water is lost through its body.")
mcq(S, "The motion of the tip of the second hand of a clock is an example of:",
    ["Rectilinear motion", "Circular motion", "Random motion", "Zig-zag motion"], 1,
    "What path does the tip follow?",
    "The tip moves along a circle around the centre of the clock – circular (and also periodic) motion.")
mcq(S, "How many centimetres are there in 1 kilometre?",
    ["1,000", "10,000", "1,00,000", "10,00,000"], 2,
    "1 km = 1000 m and 1 m = 100 cm.",
    "1 km = 1000 m = 1000 × 100 cm = 1,00,000 cm.")
mcq(S, "Which of the following are good conductors of electricity? (Select all that apply)",
    ["Iron nail", "Copper wire", "Rubber band", "Aluminium foil"], [0, 1, 3],
    "Metals usually allow electricity to pass through them.",
    "Iron, copper and aluminium are metals and are good conductors. Rubber is an insulator.")
mcq(S, "The image formed in a pinhole camera is:",
    ["Upright (erect)", "Upside down (inverted)", "Not formed at all", "Always coloured differently"], 1,
    "Light travels in straight lines through the pinhole.",
    "Because light travels in straight lines and crosses at the pinhole, the image is upside down (inverted).")
mcq(S, "Look at the circuit. What happens to the bulb?",
    ["It glows brightly", "It glows dimly", "It does not glow because the circuit is open (incomplete)", "It fuses immediately"], 2,
    "Is the switch closed or open?",
    "The switch is open, so there is a gap in the circuit. Current cannot flow and the bulb does not glow.",
    diagram=CIRCUIT_SVG)
mcq(S, "When the North pole of one bar magnet is brought near the North pole of another bar magnet, they:",
    ["Attract each other", "Repel each other", "Do nothing", "Lose their magnetism"], 1,
    "Like poles …, unlike poles ….",
    "Like poles repel each other; unlike poles attract.")
mcq(S, "Plants lose water in the form of water vapour through tiny pores in their leaves. This process is called:",
    ["Evaporation", "Transpiration", "Condensation", "Precipitation"], 1,
    "It begins with 'trans-'.",
    "Loss of water vapour from leaves through stomata is called transpiration.")
mcq(S, "Which gas makes up about 78% of the air around us?",
    ["Oxygen", "Nitrogen", "Carbon dioxide", "Argon"], 1,
    "It is NOT the gas we need for breathing.",
    "Air is about 78% nitrogen and about 21% oxygen.")

# 4 fill-in-the-blanks x 1 = 4
short_text(S, "Fill in the blank: The green pigment in leaves that helps plants make food is called ______.",
           ["chlorophyll", "chlorophyl"], "Chlorophyll", 1,
           "It traps sunlight.", "Chlorophyll is the green pigment that traps sunlight for photosynthesis.")
short_text(S, "Fill in the blank: A ______ is a device that uses a magnetic needle to find directions.",
           ["compass", "magnetic compass"], "Compass", 1,
           "Sailors and travellers use it.", "A (magnetic) compass has a magnetised needle that always points North–South.")
short_text(S, "Fill in the blank: Materials through which we can see clearly are called ______ materials.",
           ["transparent"], "Transparent", 1,
           "Example: clear glass.", "Transparent materials (like clear glass) let almost all light pass through.")
short_text(S, "Fill in the blank: The change of water vapour into tiny water droplets on cooling is called ______.",
           ["condensation"], "Condensation", 1,
           "Water droplets on a cold glass.", "Condensation: water vapour → water on cooling. It forms clouds and the drops outside a cold glass.")

# 2 label-the-diagram = 4 + 2
add(S, type="label", marks=4,
    text="The figure shows the inside (longitudinal section) of a flower. Write the names of the parts marked 1 to 8.",
    diagram=FLOWER_SVG, diagramCaption="Longitudinal section of a flower",
    labels=FLOWER_LABELS,
    hint="Female part: stigma, style, ovary (with ovules). Male part: anther and filament.",
    explanation="Pistil (female part) = stigma (1) + style (2) + ovary (3) containing ovules (4). Stamen (male part) = anther (5) + filament (6). Petals (7) are colourful to attract insects; sepals (8) are the green leaf-like parts that protect the bud.")
add(S, type="label", marks=2,
    text="Label the parts of the leaf marked 1 to 4.",
    diagram=LEAF_SVG, diagramCaption="Parts of a leaf",
    labels=LEAF_LABELS,
    hint="The stalk joins the leaf to the stem.",
    explanation="1 – Lamina (the broad green part), 2 – Midrib (the thick central vein), 3 – Vein, 4 – Petiole (the stalk that joins the leaf to the stem).")

# 4 short subjective x 2 = 8
subjective(S, "Why do we need roughage (dietary fibre) in our food? Name TWO foods that are good sources of roughage.", 2,
           "Roughage does not give nutrients but helps our body get rid of undigested food and prevents constipation (helps digestion / bowel movement).\nSources: whole grains, pulses, fresh fruits, green vegetables, salad (any two).\n\nMarking: reason 1 mark, two sources 1 mark.",
           "Think about digestion.")
subjective(S, "Give ONE difference between a herb and a shrub, with one example of each.", 2,
           "Herb: small plant with a green, soft, tender stem (e.g. tomato, wheat, mint, grass).\nShrub: medium-sized plant with a hard, woody stem that branches near the base (e.g. rose, hibiscus, lemon, tulsi).\n\nMarking: difference 1 mark, examples ½ mark each.",
           "Look at the stem.")
subjective(S, "Why are the handles of tools used by electricians (like pliers and screwdrivers) covered with plastic or rubber?", 2,
           "Plastic and rubber are insulators – they do not let electricity pass through. The covering protects the electrician from getting an electric shock.\n\nMarking: 'insulator' 1 mark, 'protects from shock' 1 mark.",
           "Conductors vs insulators.")
subjective(S, "Name the male and the female reproductive parts of a flower. Write ONE function of each.", 2,
           "Male part: Stamen (anther + filament) – the anther makes pollen grains.\nFemale part: Pistil (stigma + style + ovary) – the stigma receives pollen / the ovary contains ovules which become seeds.\n\nMarking: ½ mark for each name, ½ mark for each function.",
           "Think about the flower diagram you labelled.")

# 2 long subjective x 3 = 6
subjective(S, "Explain the water cycle in your own words. Use the words evaporation, condensation and precipitation.", 3,
           "The sun heats water in seas, rivers and lakes and it turns into water vapour (evaporation); plants also give out water vapour (transpiration). The vapour rises, cools high up and turns into tiny droplets forming clouds (condensation). When the droplets become heavy, they fall back as rain, hail or snow (precipitation). The water flows back to rivers and seas, and the cycle repeats.\n\nMarking: 1 mark for each correctly explained step.",
           "Sea → clouds → rain → sea.")
subjective(S, "Ravi washed two identical handkerchiefs. He spread one out in the sunlight and kept the other folded in the shade.\n(a) Which one will dry first?\n(b) Give TWO reasons for your answer.\n(c) What does this tell us about evaporation?", 3,
           "(a) The handkerchief spread out in the sunlight dries first.\n(b) 1. Sunlight gives more heat, so water evaporates faster. 2. Spreading out increases the exposed surface area, so more water evaporates at once. (Moving air/wind also helps.)\n(c) Evaporation is faster at higher temperature and when the surface area is larger.\n\nMarking: 1 mark each for (a), (b), (c).",
           "Think about heat and surface area.")

# ================= SECTION C : HINDI (20) =================
PASSAGE_ID = "hindi-passage-1"
passages = {
    PASSAGE_ID: {
        "title": "अपठित गद्यांश – ध्यान से पढ़िए",
        "text": (
            "एक गाँव में रामू नाम का एक किसान रहता था। वह बहुत मेहनती था। हर सुबह सूरज निकलने से पहले "
            "वह अपने खेत पर पहुँच जाता था। एक वर्ष गाँव में बारिश बहुत कम हुई। सभी किसान निराश होकर "
            "बैठ गए, पर रामू ने हार नहीं मानी। उसने गाँव के लोगों को इकट्ठा किया और सबने मिलकर एक "
            "पुराने तालाब की सफ़ाई की। कुछ ही दिनों में तालाब में पानी भरने लगा। उस पानी से सबके खेतों "
            "की सिंचाई हुई और फ़सल अच्छी हुई। गाँव वालों ने रामू की बहुत प्रशंसा की। रामू ने मुस्कुराकर "
            "कहा, \"यह मेरी नहीं, हम सबकी मेहनत का फल है।\""
        ),
    }
}

mcq(H, "रामू कैसा किसान था?", ["मेहनती", "आलसी", "डरपोक", "घमंडी"], 0,
    "गद्यांश की दूसरी पंक्ति पढ़िए।", "गद्यांश में लिखा है – 'वह बहुत मेहनती था।'", passageId=PASSAGE_ID)
mcq(H, "उस वर्ष गाँव में कौन-सी समस्या आई?",
    ["बाढ़ आ गई", "बारिश बहुत कम हुई", "फ़सल में कीड़े लग गए", "तालाब टूट गया"], 1,
    "मौसम के बारे में सोचिए।", "'एक वर्ष गाँव में बारिश बहुत कम हुई।'", passageId=PASSAGE_ID)
mcq(H, "रामू और गाँव वालों ने मिलकर क्या किया?",
    ["नया कुआँ खोदा", "शहर से पानी मँगवाया", "पुराने तालाब की सफ़ाई की", "खेत बेच दिए"], 2,
    "तालाब में पानी कैसे भरा?", "'सबने मिलकर एक पुराने तालाब की सफ़ाई की।'", passageId=PASSAGE_ID)
mcq(H, "इस गद्यांश से हमें क्या शिक्षा मिलती है?",
    ["अकेले काम करना अच्छा है", "मिलकर मेहनत करने से हर समस्या हल हो सकती है",
     "बारिश न हो तो खेती छोड़ देनी चाहिए", "प्रशंसा पाने के लिए काम करना चाहिए"], 1,
    "रामू की अंतिम बात पढ़िए।", "रामू ने कहा – 'यह हम सबकी मेहनत का फल है।' एकता और मेहनत से समस्या हल होती है।",
    passageId=PASSAGE_ID)

mcq(H, "'प्रशंसा' शब्द का विलोम (उल्टा अर्थ) क्या है?", ["निंदा", "तारीफ़", "स्तुति", "बड़ाई"], 0,
    "तारीफ़ का उल्टा।", "प्रशंसा = तारीफ़; इसका विलोम है निंदा। (तारीफ़, स्तुति, बड़ाई – पर्यायवाची हैं।)")
mcq(H, "'पानी' शब्द का पर्यायवाची (समान अर्थ) शब्द कौन-सा है?", ["जल", "अग्नि", "पवन", "धरती"], 0,
    "नीर, वारि, …", "पानी के पर्यायवाची: जल, नीर, वारि। अग्नि = आग, पवन = हवा।")
mcq(H, "'गंगा एक पवित्र नदी है।' – इस वाक्य में व्यक्तिवाचक संज्ञा कौन-सी है?", ["गंगा", "एक", "पवित्र", "नदी"], 0,
    "किसी विशेष व्यक्ति, स्थान या वस्तु का नाम।", "'गंगा' एक विशेष नदी का नाम है, इसलिए व्यक्तिवाचक संज्ञा है। 'नदी' जातिवाचक संज्ञा है।")
mcq(H, "'कहानी' शब्द का बहुवचन क्या है?", ["कहानियाँ", "कहानीयाँ", "कहानिये", "कहानीएँ"], 0,
    "ई-कारांत स्त्रीलिंग शब्द में 'ई' → 'इयाँ'।", "कहानी → कहानियाँ (जैसे नदी → नदियाँ)।")
mcq(H, "'शेर' शब्द का स्त्रीलिंग क्या है?", ["शेरनी", "शेराइन", "शेरी", "शेरानी"], 0,
    "मोर → मोरनी", "शेर → शेरनी।")
mcq(H, "'मोहन मीठे आम खाता है।' – इस वाक्य में विशेषण शब्द कौन-सा है?", ["मोहन", "मीठे", "आम", "खाता"], 1,
    "जो शब्द संज्ञा की विशेषता बताए।", "'मीठे' शब्द आम की विशेषता बता रहा है, इसलिए यह विशेषण है।")
mcq(H, "निम्नलिखित में से सर्वनाम शब्द कौन-सा है?", ["लड़का", "वह", "सुंदर", "दौड़ना"], 1,
    "संज्ञा के स्थान पर आने वाला शब्द।", "'वह' संज्ञा के स्थान पर आता है – सर्वनाम। लड़का – संज्ञा, सुंदर – विशेषण, दौड़ना – क्रिया।")
mcq(H, "मुहावरा 'नौ दो ग्यारह होना' का अर्थ है:", ["भाग जाना", "गिनती करना", "पैसे कमाना", "बहुत खुश होना"], 0,
    "चोर पुलिस को देखकर …", "'नौ दो ग्यारह होना' = भाग जाना। उदाहरण: पुलिस को देखते ही चोर नौ दो ग्यारह हो गया।")

HINDI_TYPING = "\n\n(आप हिंदी में टाइप कर सकते हैं, या रोमन अक्षरों में (Hinglish) लिख सकते हैं, या काग़ज़ पर लिखकर नीचे 'I wrote my answer on paper' पर टिक करें।)"

subjective(H, "नीचे दिए गए शब्दों से एक-एक सार्थक वाक्य बनाइए:\n(क) विद्यालय\n(ख) मित्र\n(ग) बारिश" + HINDI_TYPING, 3,
           "उदाहरण:\n(क) मेरा विद्यालय बहुत सुंदर है।\n(ख) राहुल मेरा सबसे अच्छा मित्र है।\n(ग) कल रात बहुत तेज़ बारिश हुई।\n\nअंक: हर सही, पूरे वाक्य के लिए 1 अंक (वर्तनी की छोटी गलतियों पर अंक न काटें)।",
           "हर वाक्य में कर्ता और क्रिया होनी चाहिए।", lines=6)
subjective(H, "किसी एक विषय पर लगभग 60–80 शब्दों में अनुच्छेद लिखिए:\n(क) मेरा प्रिय त्योहार\n(ख) मेरा विद्यालय\n(ग) पेड़ों का महत्व" + HINDI_TYPING, 5,
           "नमूना – पेड़ों का महत्व:\nपेड़ हमारे सच्चे मित्र हैं। ये हमें शुद्ध हवा (ऑक्सीजन) देते हैं और हवा को साफ़ रखते हैं। पेड़ों से हमें फल, लकड़ी, दवाइयाँ और छाया मिलती है। पक्षी पेड़ों पर अपने घोंसले बनाते हैं। पेड़ बारिश लाने में मदद करते हैं और मिट्टी को बहने से रोकते हैं। आजकल लोग पेड़ काट रहे हैं जिससे प्रदूषण बढ़ रहा है। हमें अधिक से अधिक पेड़ लगाने चाहिए और उनकी रक्षा करनी चाहिए।\n\nअंक: विषय-वस्तु 2, भाषा/वाक्य-रचना 2, शब्द-सीमा व प्रस्तुति 1।",
           "शुरुआत, मुख्य बातें (3–4 वाक्य) और अंत लिखें।", lines=12)

# ---------------------------------------------------------------- paper

sections = [
    {"id": M, "title": "Section A – Mathematics",
     "instructions": "16 MCQs (1 mark), 6 short answers (2 marks), 3 long answers (4 marks). Show working in long answers."},
    {"id": S, "title": "Section B – Science",
     "instructions": "16 MCQs (1 mark), 4 fill-in-the-blanks (1 mark), 2 diagram labelling, 6 written answers (2–3 marks)."},
    {"id": H, "title": "Section C – Hindi (2nd Language)",
     "instructions": "अपठित गद्यांश (4), व्याकरण (8), वाक्य रचना (3), अनुच्छेद लेखन (5)।"},
]

total = sum(q["marks"] for q in questions)
by_section = {s["id"]: sum(q["marks"] for q in questions if q["section"] == s["id"]) for s in sections}
assert total == 100, total
assert by_section == {M: 40, S: 40, H: 20}, by_section

paper = {
    "id": "admission-class-7-mock-1",
    "title": "Class 7 Admission Test – Mock Paper 1",
    "description": "2-hour aptitude test for admission to Class 7: Mathematics (40), Science (40) and Hindi as 2nd language (20). MCQs, short answers, diagram labelling and written answers.",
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
