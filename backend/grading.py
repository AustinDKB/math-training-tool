from __future__ import annotations
import re
from fractions import Fraction


def normalize_factored(expr: str) -> str:
    """Normalize (x+a)(x+b) so factor order doesn't matter."""
    s = expr.replace(' ', '')
    factors = re.findall(r'\(x([+-]\d+)\)', s)
    if len(factors) < 2:
        return expr
    return ''.join(f'(x{f})' for f in sorted(factors))


def normalize(raw: str) -> str:
    s = raw.strip()
    # Strip leading backslash (e.g. \3/4 → 3/4, \sin → sin)
    if s.startswith("\\"):
        s = s[1:]
    # \frac{a}{b} → a/b
    s = re.sub(r"\\?frac\{([^}]+)\}\{([^}]+)\}", r"\1/\2", s)
    # "a frac b" → a/b
    s = re.sub(r"(\d+)\s+frac\s+(\d+)", r"\1/\2", s)
    # x^1 → x  (strip ^1 when base is a letter)
    s = re.sub(r"([a-zA-Z])\^1\b", r"\1", s)
    # x^-1 → 1/x
    s = re.sub(r"([a-zA-Z])\^-1\b", r"1/\1", s)
    # Remove spaces around operators and normalize ×/÷
    s = s.replace("×", "*").replace("÷", "/").replace(" ", "")
    return s.strip()


def answers_equal(submitted: str, correct: str) -> bool:
    s = normalize(submitted)
    c = normalize(correct)
    if s.lower() == c.lower():
        return True
    # Two-value answers like "2,5" or "-3,4" — sort and compare each part
    if "," in s and "," in c:
        s_parts = sorted(s.split(","))
        c_parts = sorted(c.split(","))
        return all(answers_equal(a, b) for a, b in zip(s_parts, c_parts))
    # Factored-form answers: (x+3)(x-2) order-independent
    if re.search(r'\(x[+-]\d+\)', s) and re.search(r'\(x[+-]\d+\)', c):
        return normalize_factored(s) == normalize_factored(c)
    # Numeric comparison
    try:
        s_frac = Fraction(s)
        c_frac = Fraction(c)
        return s_frac == c_frac
    except (ValueError, ZeroDivisionError):
        pass
    try:
        s_val = float(s)
        c_val = float(c)
        return abs(s_val - c_val) < 0.001 * max(1, abs(c_val))
    except ValueError:
        pass
    return False
