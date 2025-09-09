import sympy as sp
import random
import json
import os

# Variables (typical algebra vars)
vars_list = ["x", "y"]

flashcards = []


def format_poly(expr):
    """Format polynomial for display: replace ** with ^, remove *."""
    s = sp.sstr(expr, order='lex')
    s = s.replace("**", "^").replace("*", "")
    return s


def format_binomial(term1, term2):
    """Format binomial like (x - 2)."""
    return f"({term1}{'+' if term2[0] != '-' else ''}{term2})"


def format_term(coef, var=None, exp=1, hide_one=True):
    """Format individual term with coefficient rules."""
    if var is None:  # constant
        return str(coef)
    if coef == 1 and hide_one:
        c_str = ""
    elif coef == -1 and hide_one:
        c_str = "-"
    else:
        c_str = str(coef)
    if exp == 1:
        return f"{c_str}{var}"
    return f"{c_str}{var}^{exp}"


def generate_case(case_type):
    # Choose base variable
    x = sp.Symbol(random.choice(vars_list))
    y = sp.Symbol("y" if str(x) == "x" else "x")  # alternate var for mixed cases

    if case_type == 1:
        # (x ± c)(x ± d)
        c, d = random.randint(1, 5), random.randint(1, 5)
        s1, s2 = random.choice([1, -1]), random.choice([1, -1])

        expr = (x + s1 * c) * (x + s2 * d)
        q = f"({x} {'+' if s1 == 1 else '-'} {c})({x} {'+' if s2 == 1 else '-'} {d})"

    elif case_type == 2:
        # (x ± cy)(x ± dy)
        c, d = random.randint(1, 5), random.randint(1, 5)
        s1, s2 = random.choice([1, -1]), random.choice([1, -1])

        expr = (x + s1 * c * y) * (x + s2 * d * y)
        q = f"({x} {'+' if s1 == 1 else '-'} {format_term(c, y)})({x} {'+' if s2 == 1 else '-'} {format_term(d, y)})"

    elif case_type == 3:
        # (ax ± c)(bx ± d)
        a, b = random.randint(1, 3), random.randint(1, 3)
        c, d = random.randint(1, 5), random.randint(1, 5)
        s1, s2 = random.choice([1, -1]), random.choice([1, -1])

        expr = (a * x + s1 * c) * (b * x + s2 * d)
        q = f"({format_term(a, x)} {'+' if s1 == 1 else '-'} {c})({format_term(b, x)} {'+' if s2 == 1 else '-'} {d})"

    else:  # case_type == 4
        # (ax ± cy)(bx ± dy)
        a, b = random.randint(1, 3), random.randint(1, 3)
        c, d = random.randint(1, 5), random.randint(1, 5)
        s1, s2 = random.choice([1, -1]), random.choice([1, -1])

        expr = (a * x + s1 * c * y) * (b * x + s2 * d * y)
        q = f"({format_term(a, x)} {'+' if s1 == 1 else '-'} {format_term(c, y)})({format_term(b, x)} {'+' if s2 == 1 else '-'} {format_term(d, y)})"

    return {"question": q, "answer": format_poly(sp.expand(expr))}


# Generate 200 flashcards (50 per case)
for case_type in range(1, 5):
    for _ in range(50):
        flashcards.append(generate_case(case_type))

# Save to ./public/flashcards.json
output_dir = os.path.join(os.getcwd(), "public")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "flashcards.json")

with open(output_path, "w") as f:
    json.dump(flashcards, f, indent=2)

print(f"✅ flashcards.json generated with {len(flashcards)} flashcards at {output_path}")