"""A* deep dives for the TMUA: logic of implication, graph transformations and spotting the error in a proof."""
from _svg import *


# ---------- Necessary and sufficient ----------
LOGIC = svg(840, 340,
    g(f'<ellipse cx="420" cy="170" rx="300" ry="140" fill="{C["blue"]}" fill-opacity=".10" stroke="{C["blue"]}" stroke-width="2.5"/>',
      text(420, 52, "Q: n is even", 15, weight="700", fill=C["blue"]), s=1),
    g(f'<ellipse cx="420" cy="190" rx="130" ry="70" fill="{C["red"]}" fill-opacity=".14" stroke="{C["red"]}" stroke-width="2.5"/>',
      text(420, 190, "P: n is a multiple of 4", 14, weight="700", fill=C["red"]), s=1),
    g(text(720, 300, "P ⇒ Q: P is SUFFICIENT for Q", 13, "end", weight="700", fill=C["red"]), s=2),
    g(text(120, 300, "Q is NECESSARY for P", 13, "start", weight="700", fill=C["blue"]), s=3),
    g(circle(620, 150, 9, "purple", fo=1), text(620, 128, "n = 6: Q true, P false", 12, weight="700", fill=C["purple"]), s=4),
)
LOGIC_CAPS = [
    "Draw the sets. Every multiple of 4 is even, so the P region sits <b>inside</b> the Q region.",
    "If you are in P you must be in Q: <b>P ⇒ Q</b>. So P is <b>sufficient</b> for Q (‘n is a multiple of 4 only if n is even’).",
    "You cannot be in P without being in Q, so Q is <b>necessary</b> for P (‘n is a multiple of 4 if n is even’ would be the converse, which is false).",
    "A <b>counterexample</b> to the converse: n = 6 is in Q but not P. TMUA answers often turn on finding exactly this kind of point.",
]

# ---------- Graph transformations ----------
X0, Y0, SX, SY = 420, 220, 85, 26     # origin and scale


def _f(x):
    return 0.5 * x ** 3 - 1.5 * x + 1


def _curve(fn, a, b, col, w=3, dash=None):
    pts = [(X0 + (a + (b - a) * i / 60) * SX, Y0 - fn(a + (b - a) * i / 60) * SY) for i in range(61)]
    return path(smooth(pts), col, w, dash=dash)


_TR = [
    ("y = f(x)", lambda x: _f(x), -2.1, 2.1),
    ("y = f(x) + 2: up 2", lambda x: _f(x) + 2, -2.1, 2.1),
    ("y = f(x − 1): right 1", lambda x: _f(x - 1), -1.1, 3.1),
    ("y = 2f(x): vertical stretch ×2", lambda x: 2 * _f(x), -2.1, 2.1),
    ("y = f(2x): horizontal stretch ×½", lambda x: _f(2 * x), -1.05, 1.05),
    ("y = −f(x): reflect in x-axis", lambda x: -_f(x), -2.1, 2.1),
    ("y = f(−x): reflect in y-axis", lambda x: _f(-x), -2.1, 2.1),
]

GRAPHS = svg(840, 400,
    line(60, Y0, 790, Y0, "ink", 1.5), line(X0, 390, X0, 20, "ink", 1.5),
    text(780, Y0 + 16, "x", 13, cls="mu"), text(X0 + 12, 28, "y", 13, cls="mu"),
    *[text(X0 + k * SX, Y0 + 16, str(k), 11, cls="mu") for k in (-3, -2, -1, 1, 2, 3, 4)],
    _curve(_f, -2.1, 2.1, "grey", 3, dash="6 5"),
    text(X0 - 2.1 * SX - 6, Y0 - _f(-2.1) * SY - 18, "f(x)", 12, "end", weight="700", fill=C["grey"]),
    *[g(_curve(fn, a, b, ["blue", "green", "orange", "purple", "red", "teal"][i - 1], 3.5),
        text(70, 40, lab, 16, "start", weight="700", fill=C[["blue", "green", "orange", "purple", "red", "teal"][i - 1]]), only=str(i + 1))
      for i, (lab, fn, a, b) in enumerate(_TR) if i > 0],
    g(text(70, 40, "y = f(x) = ½x³ − 3x/2 + 1", 16, "start", weight="700", fill=C["grey"]), only="1"),
)
GRAPHS_CAPS = [
    "The original curve: a cubic with a local maximum at x = −1 (y = 2) and a local minimum at x = 1 (y = 0). Track these two points through every transformation.",
    "<b>f(x) + a</b> acts <b>outside</b> f, on y: shift up by a. Max moves to (−1, 4).",
    "<b>f(x − a)</b> acts <b>inside</b>, on x, and does the opposite of what it looks like: shift <b>right</b> by a. Min moves to (2, 0).",
    "<b>a f(x)</b>: stretch parallel to the y-axis by factor a. Roots stay put; max becomes (−1, 4).",
    "<b>f(ax)</b>: stretch parallel to the x-axis by factor <b>1/a</b>. Max moves to (−½, 2).",
    "<b>−f(x)</b>: reflect in the x-axis; the max becomes a min at (−1, −2).",
    "<b>f(−x)</b>: reflect in the y-axis; the min moves to (−1, 0). TMUA trick: apply transformations one at a time and track a <b>single point</b>.",
]

# ---------- Spot the error ----------
_LINES = [
    "Let a = b, with a, b > 0.",
    "Then a² = ab.",
    "So a² − b² = ab − b².",
    "So (a + b)(a − b) = b(a − b).",
    "So a + b = b.",
    "So 2b = b, and hence 2 = 1.",
]

PROOF = svg(840, 300,
    *[g(text(120, 40 + i * 42, f"({i + 1})", 15, "end", weight="700", fill=C["grey"]), text(140, 40 + i * 42, ln, 16, "start"), s=1) for i, ln in enumerate(_LINES)],
    g(f'<rect x="100" y="{40 + 4 * 42 - 20}" width="420" height="38" rx="8" fill="{C["red"]}" fill-opacity=".14" stroke="{C["red"]}" stroke-width="2"/>',
      text(540, 40 + 4 * 42, "✗ divides both sides by a − b = 0", 14, "start", weight="700", fill=C["red"]), s=2),
    g(text(540, 40 + 3 * 42, "✓ true (both sides are 0)", 13, "start", weight="700", fill=C["green"]), s=3),
)
PROOF_CAPS = [
    "A classic ‘proof’ that 2 = 1. Each line looks harmless. Paper 2 asks: <b>which line contains the first error?</b>",
    "Line (4) to line (5) divides by (a − b). Since a = b, that is <b>division by zero</b>, so line (5) does not follow.",
    "Note that line (4) is still <b>true</b> (0 = 0). TMUA answers distinguish a <b>false statement</b> from an <b>invalid step</b>: the error is in deducing (5), even though nothing before it is false.",
]


DEEP = [
    dict(topic="logic", title="Necessary, sufficient and the converse, made visual",
         intro="Paper 2 rewards clear thinking about <b>direction</b>. Picture the sets and the logic becomes mechanical.",
         blocks=[
             ("anim", "Necessary vs sufficient as nested sets", LOGIC, LOGIC_CAPS),
             ("table", ["Statement", "Logically equivalent to", "Not equivalent to"], [
                 ["If A then B (A ⇒ B)", "If not B then not A (contrapositive); (not A) or B", "If B then A (converse)"],
                 ["A only if B", "A ⇒ B", "B ⇒ A"],
                 ["A if B", "B ⇒ A", "A ⇒ B"],
                 ["Not (for all x, P(x))", "There exists x with not P(x)", "For all x, not P(x)"],
             ]),
             ("check", [("Is ‘x² > 4’ necessary, sufficient, both or neither for ‘x > 2’?", "Necessary but not sufficient: x > 2 ⇒ x² > 4, but x = −3 gives x² > 4 without x > 2."),
                        ("Negate: ‘every student passed some test’.", "Some student failed every test (there exists a student who passed no test).")]),
         ]),
    dict(topic="graphs", title="Graph transformations: track one point",
         intro="TMUA graph questions are fast if you know which way each transformation acts. Step through all six.",
         blocks=[
             ("anim", "Six transformations of one cubic", GRAPHS, GRAPHS_CAPS),
             ("tip", "For combined transformations like y = 2f(x − 1) + 3, work from the inside out: shift right 1, then stretch by 2, then shift up 3. Track the maximum point at each stage."),
         ]),
    dict(topic="errors", title="Spotting the error in a proof",
         intro="‘Which line is the first error?’ questions test whether each <b>step</b> is valid, not just whether each line is true.",
         blocks=[
             ("anim", "Find the faulty step", PROOF, PROOF_CAPS),
             ("table", ["Common hidden error", "Example", "Check"], [
                 ["Dividing by something that could be zero", "Cancelling (x − 2) from both sides", "Could the factor be 0?"],
                 ["Squaring both sides", "x = −3 ⇒ x² = 9, but x² = 9 does not give x = −3", "Squaring is one-way: check solutions"],
                 ["Square-rooting", "√(x²) = x is false for x < 0", "√(x²) = |x|"],
                 ["Multiplying an inequality by a negative", "−x > 2 ⇒ x > −2 ✗", "Flip the sign"],
                 ["Proving the converse", "Showing B ⇒ A when asked for A ⇒ B", "Which direction was asked?"],
             ]),
         ]),
]
