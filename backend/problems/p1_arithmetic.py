from __future__ import annotations
import random
from fractions import Fraction
from math import gcd, lcm
from ..models import Problem, ProblemType, Difficulty
from .base import TopicGenerator


class P1Generator(TopicGenerator):
    topic_id = "P1"

    def gen_fill_blank(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._fill_blank_easy()
        if difficulty == Difficulty.medium:
            return self._fill_blank_medium()
        return self._fill_blank_hard()

    # ── Easy (12 variants) ───────────────────────────────────────────────────

    def _fill_blank_easy(self) -> Problem:
        kind = random.choice([
            "add_small", "add_large", "add_three",
            "sub_small", "sub_from_round",
            "mul_tables", "mul_2digit",
            "div_simple", "square", "sqrt", "abs_diff", "missing_addend",
        ])

        if kind == "add_small":
            a, b = random.randint(3, 50), random.randint(3, 50)
            q = f"What is \\({a} + {b}\\)?"
            ans = str(a + b)
            steps = [f"\\({a} + {b} = {a+b}\\)."]

        elif kind == "add_large":
            a = random.randint(100, 600)
            b = random.randint(100, 600)
            q = f"What is \\({a} + {b}\\)?"
            ans = str(a + b)
            steps = [f"Line up digits and add column by column: \\({a} + {b} = {a+b}\\)."]

        elif kind == "add_three":
            a, b, c = random.randint(2, 25), random.randint(2, 25), random.randint(2, 25)
            q = f"What is \\({a} + {b} + {c}\\)?"
            ans = str(a + b + c)
            steps = [
                f"Add left to right: \\({a} + {b} = {a+b}\\).",
                f"Then \\({a+b} + {c} = {a+b+c}\\).",
            ]

        elif kind == "sub_small":
            b = random.randint(1, 30)
            a = random.randint(b + 1, b + 40)
            q = f"What is \\({a} - {b}\\)?"
            ans = str(a - b)
            steps = [f"\\({a} - {b} = {a-b}\\)."]

        elif kind == "sub_from_round":
            base = random.choice([50, 100, 200, 500, 1000])
            b = random.randint(1, base - 1)
            q = f"What is \\({base} - {b}\\)?"
            ans = str(base - b)
            steps = [f"Count up from \\({b}\\) to \\({base}\\): difference is \\({base - b}\\)."]

        elif kind == "mul_tables":
            a, b = random.randint(3, 12), random.randint(3, 12)
            q = f"What is \\({a} \\times {b}\\)?"
            ans = str(a * b)
            steps = [f"\\({a}\\) groups of \\({b}\\): \\({a} \\times {b} = {a*b}\\)."]

        elif kind == "mul_2digit":
            a = random.randint(11, 99)
            b = random.randint(2, 9)
            q = f"What is \\({a} \\times {b}\\)?"
            ans = str(a * b)
            steps = [
                f"Multiply ones digit: \\({a % 10} \\times {b} = {(a%10)*b}\\).",
                f"Multiply tens digit: \\({a // 10} \\times {b} = {(a//10)*b}\\) (tens place).",
                f"Total: \\({a * b}\\).",
            ]

        elif kind == "div_simple":
            b = random.randint(2, 15)
            c = random.randint(2, 20)
            a = b * c
            q = f"What is \\({a} \\div {b}\\)?"
            ans = str(c)
            steps = [f"Ask: \\({b} \\times ? = {a}\\). Answer: \\({c}\\)."]

        elif kind == "square":
            a = random.randint(2, 15)
            q = f"What is \\({a}^2\\)?"
            ans = str(a * a)
            steps = [f"\\({a}^2 = {a} \\times {a} = {a*a}\\)."]

        elif kind == "sqrt":
            a = random.randint(2, 12)
            val = a * a
            q = f"What is \\(\\sqrt{{{val}}}\\)?"
            ans = str(a)
            steps = [f"\\({a}^2 = {val}\\), so \\(\\sqrt{{{val}}} = {a}\\)."]

        elif kind == "abs_diff":
            a = random.randint(1, 60)
            b = random.randint(1, 60)
            q = f"What is \\(|{a} - {b}|\\)?"
            ans = str(abs(a - b))
            steps = [
                f"\\({a} - {b} = {a-b}\\).",
                f"Absolute value: \\(|{a-b}| = {abs(a-b)}\\).",
            ]

        else:  # missing_addend
            b = random.randint(3, 40)
            missing = random.randint(3, 40)
            total = b + missing
            q = f"\\({b} + \\square = {total}\\). What is \\(\\square\\)?"
            ans = str(missing)
            steps = [f"Subtract: \\({total} - {b} = {missing}\\)."]

        return Problem(
            id=self._make_id("fill_blank", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.easy,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like counting items in groups — arithmetic builds the foundation for all higher math.",
            answer_format_hint="Enter a whole number.",
            youtube_search_query="basic arithmetic addition subtraction multiplication division for beginners",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm practicing basic arithmetic: addition, subtraction, multiplication, division, squares, and square roots. Can you quiz me with 5 problems and explain any I get wrong?",
            web_search_query="basic arithmetic operations examples site:khanacademy.org",
        )

    # ── Medium (7 variants) ──────────────────────────────────────────────────

    def _fill_blank_medium(self) -> Problem:
        kind = random.choice([
            "frac_add", "frac_sub", "frac_mul", "frac_div",
            "pct_of", "what_pct", "pct_change",
        ])

        if kind == "frac_add":
            a = Fraction(random.randint(1, 5), random.randint(2, 9))
            b = Fraction(random.randint(1, 5), random.randint(2, 9))
            result = a + b
            lcd = lcm(a.denominator, b.denominator)
            q = (
                f"Simplify \\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} + "
                f"\\dfrac{{{b.numerator}}}{{{b.denominator}}}\\)."
            )
            an = a.numerator * (lcd // a.denominator)
            bn = b.numerator * (lcd // b.denominator)
            steps = [
                f"LCD of \\({a.denominator}\\) and \\({b.denominator}\\) is \\({lcd}\\).",
                f"\\(\\dfrac{{{an}}}{{{lcd}}} + \\dfrac{{{bn}}}{{{lcd}}} = \\dfrac{{{an+bn}}}{{{lcd}}}\\).",
                f"Simplified: \\(\\dfrac{{{result.numerator}}}{{{result.denominator}}}\\).",
            ]
            ans = str(result)
            hint = "Enter as a fraction (e.g. 3/4) or whole number."
            yt_search = "adding fractions different denominators LCD arithmetic step by step"
            llm_prompt = "I'm learning to add fractions with different denominators. Can you teach me the LCD method, show 2 examples, and give me 3 practice problems?"

        elif kind == "frac_sub":
            a = Fraction(random.randint(2, 7), random.randint(2, 9))
            b = Fraction(random.randint(1, 5), random.randint(2, 9))
            if a < b:
                a, b = b, a
            result = a - b
            lcd = lcm(a.denominator, b.denominator)
            an = a.numerator * (lcd // a.denominator)
            bn = b.numerator * (lcd // b.denominator)
            q = (
                f"Simplify \\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} - "
                f"\\dfrac{{{b.numerator}}}{{{b.denominator}}}\\)."
            )
            steps = [
                f"LCD of \\({a.denominator}\\) and \\({b.denominator}\\) is \\({lcd}\\).",
                f"\\(\\dfrac{{{an}}}{{{lcd}}} - \\dfrac{{{bn}}}{{{lcd}}} = \\dfrac{{{an-bn}}}{{{lcd}}}\\).",
                f"Simplified: \\(\\dfrac{{{result.numerator}}}{{{result.denominator}}}\\).",
            ]
            ans = str(result)
            hint = "Enter as a fraction (e.g. 3/4) or whole number."
            yt_search = "subtracting fractions different denominators LCD arithmetic"
            llm_prompt = "I'm learning to subtract fractions with different denominators. Can you teach me the LCD method, show 2 examples, then give me 3 practice problems?"

        elif kind == "frac_mul":
            a = Fraction(random.randint(1, 6), random.randint(2, 9))
            b = Fraction(random.randint(1, 6), random.randint(2, 9))
            result = a * b
            q = (
                f"Simplify \\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} \\times "
                f"\\dfrac{{{b.numerator}}}{{{b.denominator}}}\\)."
            )
            steps = [
                "Multiply numerators, multiply denominators.",
                f"\\(\\dfrac{{{a.numerator} \\times {b.numerator}}}{{{a.denominator} \\times {b.denominator}}} = "
                f"\\dfrac{{{a.numerator*b.numerator}}}{{{a.denominator*b.denominator}}}\\).",
                f"Simplified: \\(\\dfrac{{{result.numerator}}}{{{result.denominator}}}\\).",
            ]
            ans = str(result)
            hint = "Enter as a fraction (e.g. 3/4) or whole number."
            yt_search = "multiplying fractions numerator denominator arithmetic"
            llm_prompt = "I'm learning to multiply fractions. Can you explain multiply-across (top × top, bottom × bottom), show 2 examples, and give me 3 practice problems?"

        elif kind == "frac_div":
            a = Fraction(random.randint(1, 5), random.randint(2, 7))
            b = Fraction(random.randint(1, 5), random.randint(2, 7))
            result = a / b
            q = (
                f"Simplify \\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} \\div "
                f"\\dfrac{{{b.numerator}}}{{{b.denominator}}}\\)."
            )
            steps = [
                "Dividing by a fraction = multiplying by its reciprocal.",
                f"\\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} \\times "
                f"\\dfrac{{{b.denominator}}}{{{b.numerator}}} = "
                f"\\dfrac{{{a.numerator*b.denominator}}}{{{a.denominator*b.numerator}}}\\).",
                f"Simplified: \\(\\dfrac{{{result.numerator}}}{{{result.denominator}}}\\).",
            ]
            ans = str(result)
            hint = "Enter as a fraction (e.g. 3/4) or whole number."
            yt_search = "dividing fractions flip multiply reciprocal arithmetic"
            llm_prompt = "I'm learning to divide fractions using the keep-change-flip (multiply by reciprocal) method. Can you explain why it works, show 2 examples, and give me 3 practice problems?"

        elif kind == "pct_of":
            pct = random.choice([5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80])
            base = random.choice([20, 40, 48, 60, 80, 100, 120, 150, 200, 240, 250])
            ans_val = pct * base // 100
            q = f"What is \\({pct}\\%\\) of \\({base}\\)?"
            steps = [
                f"Convert: \\({pct}\\% = {pct}/100\\).",
                f"Multiply: \\({pct}/100 \\times {base} = {ans_val}\\).",
            ]
            ans = str(ans_val)
            hint = "Enter a whole number."
            yt_search = "find percent of a number arithmetic percentage examples"
            llm_prompt = "I'm learning to find a percent of a number (like 25% of 80). Can you explain converting % to decimal and multiplying, show 2 examples, and give me 3 practice problems?"

        elif kind == "what_pct":
            base = random.choice([25, 40, 50, 80, 100, 120, 200, 250])
            pct = random.choice([10, 20, 25, 40, 50, 75, 80])
            part = pct * base // 100
            q = f"\\({part}\\) is what percent of \\({base}\\)?"
            steps = [
                f"Divide: \\({part} \\div {base}\\).",
                f"Multiply by 100: \\({pct}\\%\\).",
            ]
            ans = str(pct)
            hint = "Enter the percent as a whole number (e.g. 25)."
            yt_search = "what percent is this of that arithmetic percentage how to find"
            llm_prompt = "I'm learning to find what percent one number is of another. Can you show me the formula (part÷whole×100), 2 examples, and give me 3 practice problems?"

        else:  # pct_change
            original = random.choice([20, 40, 50, 60, 80, 100, 120, 200])
            change_pct = random.choice([10, 20, 25, 50])
            delta = original * change_pct // 100
            direction = random.choice(["increase", "decrease"])
            new_val = original + delta if direction == "increase" else original - delta
            op = "+" if direction == "increase" else "-"
            q = (
                f"A value of \\({original}\\) {direction}s by \\({change_pct}\\%\\). "
                f"What is the new value?"
            )
            steps = [
                f"\\({change_pct}\\%\\) of \\({original}\\) = \\({delta}\\).",
                f"New value: \\({original} {op} {delta} = {new_val}\\).",
            ]
            ans = str(new_val)
            hint = "Enter a whole number."
            yt_search = "percent increase decrease change arithmetic find new value"
            llm_prompt = "I'm learning percent change problems (increase/decrease). Can you explain the formula, show 2 examples (one increase, one decrease), and give me 3 practice problems?"

        return Problem(
            id=self._make_id("fill_blank", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.medium,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like converting currencies — a common denominator is the shared unit that makes fractions comparable.",
            answer_format_hint=hint,
            youtube_search_query=yt_search,
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt=llm_prompt,
            web_search_query=f"{yt_search} site:khanacademy.org OR site:mathispower4u.com",
        )

    # ── Hard (8 variants) ────────────────────────────────────────────────────

    def _fill_blank_hard(self) -> Problem:
        kind = random.choice([
            "pemdas_paren", "pemdas_multi", "pemdas_nested",
            "power_pos", "power_neg",
            "fraction_chain", "lcm_two", "gcd_two",
        ])

        if kind == "pemdas_paren":
            a = random.randint(2, 9)
            b = random.randint(2, 7)
            c = random.randint(2, 9)
            d = random.randint(1, 6)
            ans_val = a * (b + c) - d
            q = f"Evaluate \\({a}({b} + {c}) - {d}\\)."
            steps = [
                f"Parentheses: \\({b} + {c} = {b+c}\\).",
                f"Multiply: \\({a} \\times {b+c} = {a*(b+c)}\\).",
                f"Subtract: \\({a*(b+c)} - {d} = {ans_val}\\).",
            ]
            ans = str(ans_val)
            hint = "Enter a whole number."
            yt_search = "PEMDAS order of operations parentheses arithmetic explained"
            channels_h = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_h = "I'm learning PEMDAS (order of operations). Can you explain the rules, show 3 examples with parentheses, exponents, and mixed operations, and quiz me?"

        elif kind == "pemdas_multi":
            a = random.randint(2, 9)
            b = random.randint(2, 7)
            c = random.randint(2, 9)
            d = random.randint(1, 6)
            ans_val = a + b * c - d
            q = f"Evaluate \\({a} + {b} \\times {c} - {d}\\)."
            steps = [
                "Multiplication before addition/subtraction (PEMDAS).",
                f"\\({b} \\times {c} = {b*c}\\).",
                f"\\({a} + {b*c} - {d} = {a + b*c} - {d} = {ans_val}\\).",
            ]
            ans = str(ans_val)
            hint = "Enter a whole number."
            yt_search = "order of operations PEMDAS multiplication before addition arithmetic"
            channels_h = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_h = "I'm learning that multiplication comes before addition/subtraction in PEMDAS. Can you explain why, show 3 examples, and quiz me?"

        elif kind == "pemdas_nested":
            a = random.randint(2, 6)
            b = random.randint(2, 5)
            c = random.randint(1, 4)
            d = random.randint(2, 5)
            inner = b * b - c
            ans_val = a * inner + d
            q = f"Evaluate \\({a}({b}^2 - {c}) + {d}\\)."
            steps = [
                f"Exponent: \\({b}^2 = {b*b}\\).",
                f"Parentheses: \\({b*b} - {c} = {inner}\\).",
                f"Multiply: \\({a} \\times {inner} = {a*inner}\\).",
                f"Add: \\({a*inner} + {d} = {ans_val}\\).",
            ]
            ans = str(ans_val)
            hint = "Enter a whole number."
            yt_search = "PEMDAS nested parentheses exponents order of operations arithmetic"
            channels_h = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_h = "I'm learning PEMDAS with nested expressions (exponents inside parentheses). Can you walk me through the priority order and give me 3 practice problems?"

        elif kind == "power_pos":
            base = random.choice([2, 3, 4, 5])
            exp = random.choice([3, 4, 5, 6] if base == 2 else [3, 4])
            ans_val = base ** exp
            q = f"What is \\({base}^{{{exp}}}\\)?"
            steps = [f"\\({base}^{{{exp}}} = {' \\times '.join([str(base)]*exp)} = {ans_val}\\)."]
            ans = str(ans_val)
            hint = "Enter a whole number."
            yt_search = "exponents powers arithmetic base exponent examples"
            channels_h = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_h = "I'm learning about exponents (powers). Can you explain what b^n means, show examples with different bases and exponents, and give me 3 practice problems?"

        elif kind == "power_neg":
            base = random.randint(2, 5)
            exp = random.choice([2, 3, 4])
            val = base ** exp
            ans_val = val if exp % 2 == 0 else -val
            q = f"What is \\((-{base})^{{{exp}}}\\)?"
            parity = "even" if exp % 2 == 0 else "odd"
            sign = "positive" if exp % 2 == 0 else "negative"
            steps = [
                f"Negative base with {parity} exponent → {sign} result.",
                f"\\({base}^{{{exp}}} = {val}\\), so \\((-{base})^{{{exp}}} = {ans_val}\\).",
            ]
            ans = str(ans_val)
            hint = "Enter a whole number (may be negative)."
            yt_search = "negative base exponent even odd sign result arithmetic"
            channels_h = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_h = "I'm learning about negative bases raised to powers, like (-3)^4. Can you explain why even exponents give positive results and odd give negative, and quiz me with 3 examples?"

        elif kind == "fraction_chain":
            a = Fraction(random.randint(1, 4), random.randint(3, 7))
            b = Fraction(random.randint(1, 3), random.randint(2, 5))
            c = Fraction(random.randint(1, 3), random.randint(2, 5))
            bc = b * c
            result = a + bc
            q = (
                f"Evaluate \\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} + "
                f"\\dfrac{{{b.numerator}}}{{{b.denominator}}} \\times "
                f"\\dfrac{{{c.numerator}}}{{{c.denominator}}}\\)."
            )
            steps = [
                f"Multiply first: \\(\\dfrac{{{b.numerator}}}{{{b.denominator}}} \\times "
                f"\\dfrac{{{c.numerator}}}{{{c.denominator}}} = "
                f"\\dfrac{{{bc.numerator}}}{{{bc.denominator}}}\\).",
                f"Add: \\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} + "
                f"\\dfrac{{{bc.numerator}}}{{{bc.denominator}}} = "
                f"\\dfrac{{{result.numerator}}}{{{result.denominator}}}\\).",
            ]
            ans = str(result)
            hint = "Enter as a fraction (e.g. 5/6) or whole number."
            yt_search = "fractions with order of operations multiply before add arithmetic"
            channels_h = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_h = "I'm learning to evaluate expressions with fractions and PEMDAS (multiply before add). Can you show me how to handle a + b × c with fractions and give me 3 practice problems?"

        elif kind == "lcm_two":
            a = random.randint(2, 12)
            b = random.randint(2, 12)
            while a == b:
                b = random.randint(2, 12)
            result = lcm(a, b)
            q = f"What is the least common multiple (LCM) of \\({a}\\) and \\({b}\\)?"
            steps = [
                f"Multiples of \\({a}\\): \\({', '.join(str(a*i) for i in range(1,8))}…\\)",
                f"Multiples of \\({b}\\): \\({', '.join(str(b*i) for i in range(1,8))}…\\)",
                f"First common value: \\({result}\\).",
            ]
            ans = str(result)
            hint = "Enter a whole number."
            yt_search = "least common multiple LCM how to find arithmetic"
            channels_h = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_h = "I'm learning to find the LCM (least common multiple) of two numbers. Can you explain both the listing-multiples and prime-factorization methods, show 2 examples, and quiz me?"

        else:  # gcd_two
            g = random.randint(3, 9)
            p = random.randint(2, 9)
            q_val = random.randint(2, 7)
            while gcd(p, q_val) != 1:
                q_val = random.randint(2, 7)
            a, b = p * g, q_val * g
            q = f"What is the greatest common divisor (GCD) of \\({a}\\) and \\({b}\\)?"
            steps = [
                f"Factor \\({a} = {g} \\times {p}\\).",
                f"Factor \\({b} = {g} \\times {q_val}\\).",
                f"GCD = \\({g}\\).",
            ]
            ans = str(g)
            hint = "Enter a whole number."
            yt_search = "greatest common divisor GCD how to find arithmetic"
            channels_h = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_h = "I'm learning to find the GCD (greatest common divisor) of two numbers. Can you explain the factor-listing and Euclidean algorithm methods, show 2 examples, and quiz me?"

        return Problem(
            id=self._make_id("fill_blank", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.hard,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like following a recipe with strict steps — each operation has a priority and must happen in the correct order.",
            answer_format_hint=hint,
            youtube_search_query=yt_search,
            youtube_channels=channels_h,
            llm_teach_prompt=llm_prompt_h,
            web_search_query=f"{yt_search} site:khanacademy.org OR site:mathispower4u.com",
        )

    # ── Multiple Choice ──────────────────────────────────────────────────────

    def gen_multiple_choice(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            kind = random.choice(["add", "sub", "mul", "div", "square"])
            if kind == "add":
                a, b = random.randint(5, 60), random.randint(5, 60)
                cv = a + b
                q = f"What is \\({a} + {b}\\)?"
                wrongs = [cv + 1, cv - 1, a * b if a * b != cv else cv + 10]
            elif kind == "sub":
                b = random.randint(3, 30)
                a = random.randint(b + 5, b + 50)
                cv = a - b
                q = f"What is \\({a} - {b}\\)?"
                wrongs = [cv + 1, cv - 1, a + b]
            elif kind == "mul":
                a, b = random.randint(3, 12), random.randint(3, 12)
                cv = a * b
                q = f"What is \\({a} \\times {b}\\)?"
                wrongs = [cv + b, cv - a, (a + 1) * b]
            elif kind == "div":
                b = random.randint(2, 12)
                c = random.randint(2, 12)
                cv = c
                q = f"What is \\({b*c} \\div {b}\\)?"
                wrongs = [c + 1, c - 1, b]
            else:
                a = random.randint(3, 12)
                cv = a * a
                q = f"What is \\({a}^2\\)?"
                wrongs = [a * (a + 1), (a - 1) * (a - 1), a * 2]
            worked = [f"The answer is \\({cv}\\)."]
            yt_search_mc = "basic arithmetic addition subtraction multiplication division quiz"
            channels_mc = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_mc = "I'm practicing basic arithmetic operations. Can you quiz me with 5 multiple-choice questions on addition, subtraction, multiplication, and division?"

        elif difficulty == Difficulty.medium:
            kind = random.choice(["frac_add", "frac_mul", "pct_of"])
            if kind == "frac_add":
                a = Fraction(random.randint(1, 3), random.randint(2, 6))
                b = Fraction(random.randint(1, 3), random.randint(2, 6))
                result = a + b
                q = (
                    f"Which equals \\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} + "
                    f"\\dfrac{{{b.numerator}}}{{{b.denominator}}}\\)?"
                )
                cv_str = str(result)
                choices = [
                    cv_str,
                    str(Fraction(a.numerator + b.numerator, a.denominator + b.denominator)),
                    str(a * b),
                    str(result + Fraction(1, result.denominator)),
                ]
                worked = [f"Find LCD, convert, add numerators → \\({result}\\)."]
                random.shuffle(choices)
                return Problem(
                    id=self._make_id("multiple_choice", difficulty.value),
                    topic_id=self.topic_id,
                    problem_type=ProblemType.multiple_choice,
                    difficulty=difficulty,
                    question=q,
                    choices=choices,
                    correct_index=choices.index(cv_str),
                    correct_answer=cv_str,
                    worked_example=worked,
                    analogy_prompt="Like combining recipe amounts in different units — find the common unit before adding.",
                    answer_format_hint="Select one of the four options.",
                    youtube_search_query="adding fractions different denominators LCD arithmetic step by step",
                    youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
                    llm_teach_prompt="I'm learning to add fractions with different denominators. Can you teach me the LCD method, show 2 examples, and give me 3 practice problems?",
                    web_search_query="adding fractions LCD different denominators site:khanacademy.org",
                )
            elif kind == "frac_mul":
                a = Fraction(random.randint(1, 4), random.randint(2, 6))
                b = Fraction(random.randint(1, 4), random.randint(2, 6))
                result = a * b
                q = (
                    f"Which equals \\(\\dfrac{{{a.numerator}}}{{{a.denominator}}} \\times "
                    f"\\dfrac{{{b.numerator}}}{{{b.denominator}}}\\)?"
                )
                cv_str = str(result)
                choices = [cv_str, str(a + b), str(a / b),
                           str(Fraction(a.numerator * b.numerator, a.denominator + b.denominator))]
                worked = [f"Multiply top × top, bottom × bottom → \\({result}\\)."]
                random.shuffle(choices)
                return Problem(
                    id=self._make_id("multiple_choice", difficulty.value),
                    topic_id=self.topic_id,
                    problem_type=ProblemType.multiple_choice,
                    difficulty=difficulty,
                    question=q,
                    choices=choices,
                    correct_index=choices.index(cv_str),
                    correct_answer=cv_str,
                    worked_example=worked,
                    analogy_prompt="Like scaling a fraction of a fraction — multiply straight across top and bottom.",
                    answer_format_hint="Select one of the four options.",
                    youtube_search_query="multiplying fractions numerator denominator arithmetic",
                    youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
                    llm_teach_prompt="I'm learning to multiply fractions. Can you explain multiply-across (top × top, bottom × bottom), show 2 examples, and give me 3 practice problems?",
                    web_search_query="multiplying fractions arithmetic site:khanacademy.org",
                )
            else:  # pct_of
                pct = random.choice([10, 20, 25, 50])
                base = random.choice([40, 60, 80, 100, 200])
                cv = pct * base // 100
                q = f"What is \\({pct}\\%\\) of \\({base}\\)?"
                wrongs = [cv + 10, cv - 10, pct + base]
                worked = [f"\\({pct}/100 \\times {base} = {cv}\\)."]
                yt_search_mc = "find percent of a number arithmetic percentage examples"
                channels_mc = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
                llm_prompt_mc = "I'm learning to find a percent of a number (like 25% of 80). Can you explain the method, show 2 examples, and give me 3 practice problems?"

        else:  # hard
            a = random.randint(2, 8)
            b = random.randint(2, 6)
            c = random.randint(2, 8)
            d = random.randint(1, 5)
            cv = a + b * c - d
            q = f"Evaluate \\({a} + {b} \\times {c} - {d}\\)."
            wrongs = [a * b + c - d, (a + b) * c - d, a + b * (c - d)]
            worked = [
                f"Multiply first: \\({b} \\times {c} = {b*c}\\).",
                f"\\({a} + {b*c} - {d} = {cv}\\).",
            ]
            yt_search_mc = "PEMDAS order of operations arithmetic examples"
            channels_mc = ["Khan Academy", "Math Antics", "BriTheMathGuy"]
            llm_prompt_mc = "I'm learning PEMDAS (order of operations). Can you explain the priority rules, show 3 examples, and quiz me with 5 questions?"

        correct = str(cv)
        choices = list(dict.fromkeys([correct] + [str(w) for w in wrongs]))[:4]
        while len(choices) < 4:
            choices.append(str(cv + len(choices) * 2))
        random.shuffle(choices)
        if correct not in choices:
            choices[0] = correct

        return Problem(
            id=self._make_id("multiple_choice", difficulty.value),
            topic_id=self.topic_id,
            problem_type=ProblemType.multiple_choice,
            difficulty=difficulty,
            question=q,
            choices=choices,
            correct_index=choices.index(correct),
            correct_answer=correct,
            worked_example=worked,
            analogy_prompt="Like a math quiz — one answer follows the rules exactly; the others are common mistakes.",
            answer_format_hint="Select one of the four options.",
            youtube_search_query=yt_search_mc,
            youtube_channels=channels_mc,
            llm_teach_prompt=llm_prompt_mc,
            web_search_query=f"{yt_search_mc} site:khanacademy.org",
        )

    # ── Step-by-Step ─────────────────────────────────────────────────────────

    def gen_step_by_step(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._sbs_easy()
        if difficulty == Difficulty.medium:
            return self._sbs_medium()
        return self._sbs_hard()

    def _sbs_easy(self) -> Problem:
        """Add two fractions with unlike denominators — 4 steps."""
        pairs = [(1,3,1,4), (1,2,1,3), (2,3,1,4), (1,3,2,5), (3,4,1,6), (1,2,3,8), (2,5,1,4)]
        n1, d1, n2, d2 = random.choice(pairs)
        lcd_val = lcm(d1, d2)
        e1 = n1 * (lcd_val // d1)
        e2 = n2 * (lcd_val // d2)
        total = Fraction(n1, d1) + Fraction(n2, d2)
        ans = str(total)
        mult1, mult2 = lcd_val // d1, lcd_val // d2
        return Problem(
            id=self._make_id("step_by_step", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.easy,
            question=(
                f"Add \\(\\dfrac{{{n1}}}{{{d1}}} + \\dfrac{{{n2}}}{{{d2}}}\\). "
                "Work through each step."
            ),
            steps=[
                f"What is the LCD of {d1} and {d2}?",
                f"Convert \\(\\dfrac{{{n1}}}{{{d1}}}\\) to denominator {lcd_val}. Enter as a/b.",
                f"Convert \\(\\dfrac{{{n2}}}{{{d2}}}\\) to denominator {lcd_val}. Enter as a/b.",
                "Add the two equivalent fractions and simplify.",
            ],
            step_answers=[str(lcd_val), f"{e1}/{lcd_val}", f"{e2}/{lcd_val}", ans],
            correct_answer=ans,
            worked_example=[
                f"LCD of {d1} and {d2} = {lcd_val}.",
                f"\\(\\dfrac{{{n1}}}{{{d1}}} \\times \\dfrac{{{mult1}}}{{{mult1}}} = \\dfrac{{{e1}}}{{{lcd_val}}}\\).",
                f"\\(\\dfrac{{{n2}}}{{{d2}}} \\times \\dfrac{{{mult2}}}{{{mult2}}} = \\dfrac{{{e2}}}{{{lcd_val}}}\\).",
                f"\\(\\dfrac{{{e1}}}{{{lcd_val}}} + \\dfrac{{{e2}}}{{{lcd_val}}} = \\dfrac{{{e1+e2}}}{{{lcd_val}}} = {ans}\\).",
            ],
            analogy_prompt="Like building a bridge span by span — convert each fraction to a common base before combining.",
            answer_format_hint="Enter LCD as whole number; fractions as a/b; final answer simplified.",
            youtube_search_query="adding fractions unlike denominators LCD step by step arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning to add fractions step by step using the LCD method. Can you walk me through an example and give me 3 practice problems?",
            web_search_query="adding fractions LCD step by step arithmetic site:khanacademy.org",
        )

    def _sbs_medium(self) -> Problem:
        """PEMDAS expression — 4 steps: exponent → paren → multiply → add."""
        a = random.randint(2, 8)
        b = random.randint(2, 5)
        c = random.randint(2, 5)
        d = random.randint(1, 6)
        c_sq = c * c
        inside = c_sq - d
        product = b * inside
        result = a + product
        return Problem(
            id=self._make_id("step_by_step", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.medium,
            question=f"Evaluate \\({a} + {b}({c}^2 - {d})\\) step by step using PEMDAS.",
            steps=[
                f"Evaluate the exponent inside the parentheses: \\({c}^2 = ?\\)",
                f"Subtract inside the parentheses: \\({c_sq} - {d} = ?\\)",
                f"Multiply: \\({b} \\times {inside} = ?\\)",
                f"Add: \\({a} + {product} = ?\\)",
            ],
            step_answers=[str(c_sq), str(inside), str(product), str(result)],
            correct_answer=str(result),
            worked_example=[
                f"Exponents first: \\({c}^2 = {c_sq}\\).",
                f"Inside parentheses: \\({c_sq} - {d} = {inside}\\).",
                f"Multiply: \\({b} \\times {inside} = {product}\\).",
                f"Add: \\({a} + {product} = {result}\\).",
            ],
            analogy_prompt="Like peeling an onion — work from the innermost layer outward following PEMDAS.",
            answer_format_hint="Enter a whole number at each step.",
            youtube_search_query="PEMDAS order of operations step by step arithmetic exponents parentheses",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning PEMDAS with exponents inside parentheses. Can you walk me through a step-by-step example and give me 3 problems to practice?",
            web_search_query="PEMDAS order of operations step by step arithmetic site:khanacademy.org",
        )

    def _sbs_hard(self) -> Problem:
        """Unit-rate proportion — 3 steps: rate → scale → verify."""
        options = [
            (4, 6, 10), (3, 9, 7), (5, 15, 8), (6, 18, 5), (4, 12, 9), (2, 8, 6), (5, 20, 12),
        ]
        a, b, c = random.choice(options)
        unit_cost = Fraction(b, a)
        total_cost = Fraction(c * b, a)
        ans = str(total_cost)
        return Problem(
            id=self._make_id("step_by_step", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.hard,
            question=(
                f"If {a} items cost \\${b}, how much do {c} items cost? "
                "Use a unit-rate proportion."
            ),
            steps=[
                f"Find the unit rate: how much does 1 item cost? "
                f"(Hint: \\${b} ÷ {a} items = \\$ per item)",
                f"Scale up: {c} items × unit rate = total cost.",
                f"Verify: multiply your total by \\(\\dfrac{{{a}}}{{{c}}}\\) — "
                f"do you get \\${b}? Enter your total cost again to confirm.",
            ],
            step_answers=[str(unit_cost), ans, ans],
            correct_answer=ans,
            worked_example=[
                f"Unit rate: \\(\\dfrac{{{b}}}{{{a}}} = {unit_cost}\\) per item.",
                f"Scale: \\({unit_cost} \\times {c} = {total_cost}\\).",
                f"Check: \\({total_cost} \\div {c} \\times {a} = {b} \\checkmark\\).",
            ],
            analogy_prompt="Like pricing a bulk order — find the per-unit cost, then multiply by the quantity you need.",
            answer_format_hint="Enter as fraction (e.g. 9/2) or whole number.",
            youtube_search_query="unit rate proportion word problem step by step arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning to solve proportion word problems using unit rate. Can you explain the method, show 2 examples, and give me 3 practice problems?",
            web_search_query="unit rate proportion word problem arithmetic site:khanacademy.org",
        )

    # ── Concept Check ────────────────────────────────────────────────────────

    def gen_concept_check(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._cc_easy()
        if difficulty == Difficulty.medium:
            return self._cc_medium()
        return self._cc_hard()

    def _cc_easy(self) -> Problem:
        return Problem(
            id=self._make_id("concept_check", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.easy,
            question=(
                "True or False: Multiplying two proper fractions always gives "
                "a result smaller than either of the original fractions."
            ),
            choices=["True", "False"],
            correct_index=0,
            correct_answer="True",
            worked_example=[
                "A proper fraction satisfies \\(0 < \\frac{a}{b} < 1\\).",
                "If both fractions are less than 1, their product is less than either factor.",
                "Example: \\(\\frac{1}{2} \\times \\frac{3}{4} = \\frac{3}{8}\\), "
                "which is less than both \\(\\frac{1}{2}\\) and \\(\\frac{3}{4}\\). ✓",
            ],
            analogy_prompt="Like cutting a piece of a piece — taking a fraction of a fraction always gives a smaller slice.",
            answer_format_hint="Select True or False.",
            youtube_search_query="multiplying proper fractions result smaller than original concept arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning about fraction multiplication concepts. Can you explain why multiplying two proper fractions gives a smaller result, and quiz me with 3 concept questions?",
            web_search_query="multiplying fractions concept proper fraction result site:khanacademy.org",
        )

    def _cc_medium(self) -> Problem:
        choices = [
            "Dividing by a fraction means multiplying by its reciprocal, and the reciprocal of 1/2 is 2.",
            "Division and multiplication always give the same answer.",
            "It only works for 1/2, not for other fractions.",
            "Both operations cancel out the denominator.",
        ]
        return Problem(
            id=self._make_id("concept_check", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.medium,
            question="Why does dividing a number by \\(\\frac{1}{2}\\) give the same result as multiplying it by 2?",
            choices=choices,
            correct_index=0,
            correct_answer=choices[0],
            worked_example=[
                "Division by a fraction = multiplication by its reciprocal.",
                "\\(a \\div \\frac{1}{2} = a \\times \\frac{2}{1} = 2a\\).",
                "The reciprocal of \\(\\frac{1}{2}\\) is \\(\\frac{2}{1} = 2\\), so the operations match.",
            ],
            analogy_prompt="Like asking how many halves fit in one whole — dividing by a half means doubling the count.",
            answer_format_hint="Select the best explanation.",
            youtube_search_query="dividing fractions reciprocal concept why keep change flip arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning the concept behind dividing fractions (why keep-change-flip works). Can you explain the mathematical reason and give me 2 conceptual questions?",
            web_search_query="dividing fractions reciprocal concept arithmetic site:khanacademy.org",
        )

    def _cc_hard(self) -> Problem:
        choices = [
            "Since \\(\\frac{1}{3} = 0.333\\ldots\\), multiplying both sides by 3 gives \\(1 = 0.999\\ldots\\)",
            "They are approximately equal but technically different numbers.",
            "It is just a rounding convention used in decimal notation.",
            "The digits keep going so you never actually reach 1.",
        ]
        return Problem(
            id=self._make_id("concept_check", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.hard,
            question="Which of the following best explains why \\(0.999\\ldots = 1\\) exactly?",
            choices=choices,
            correct_index=0,
            correct_answer=choices[0],
            worked_example=[
                "Let \\(x = 0.999\\ldots\\). Then \\(10x = 9.999\\ldots\\).",
                "Subtract: \\(10x - x = 9\\), so \\(9x = 9\\), giving \\(x = 1\\).",
                "Also: \\(\\frac{1}{3} = 0.333\\ldots \\Rightarrow 3 \\times \\frac{1}{3} = 1 = 3 \\times 0.333\\ldots = 0.999\\ldots\\).",
            ],
            analogy_prompt="Like a staircase that keeps getting infinitely closer to a landing — the repeating decimal reaches exactly 1.",
            answer_format_hint="Select the best explanation.",
            youtube_search_query="0.999 repeating equals 1 proof explanation arithmetic",
            youtube_channels=["Khan Academy", "Wrath of Math", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning about why 0.999... = 1 exactly. Can you explain the algebraic proof and the fraction proof (1/3 × 3), and give me a conceptual question to test my understanding?",
            web_search_query="0.999 repeating equals 1 proof site:khanacademy.org OR site:math.stackexchange.com",
        )

    # ── Word Problem ─────────────────────────────────────────────────────────

    def gen_word_problem(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._wp_easy()
        if difficulty == Difficulty.medium:
            return self._wp_medium()
        return self._wp_hard()

    def _wp_easy(self) -> Problem:
        """Pizza scenario: start with a/b, eat c/d of remainder."""
        options = [
            (3, 4, 1, 3),  # 3/4 * 2/3 = 1/2
            (2, 3, 1, 2),  # 2/3 * 1/2 = 1/3
            (4, 5, 1, 4),  # 4/5 * 3/4 = 3/5
            (1, 2, 1, 3),  # 1/2 * 2/3 = 1/3
            (3, 4, 1, 4),  # 3/4 * 3/4 = 9/16
        ]
        n1, d1, e_n, e_d = random.choice(options)
        remaining = Fraction(n1, d1) * Fraction(e_d - e_n, e_d)
        ans = str(remaining)
        eaten = Fraction(n1, d1) * Fraction(e_n, e_d)
        return Problem(
            id=self._make_id("word_problem", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.easy,
            question=(
                f"You have \\(\\dfrac{{{n1}}}{{{d1}}}\\) of a pizza. "
                f"You eat \\(\\dfrac{{{e_n}}}{{{e_d}}}\\) of what remains. "
                "How much pizza is left? Enter as a simplified fraction."
            ),
            correct_answer=ans,
            worked_example=[
                f"Amount remaining before eating: \\(\\dfrac{{{n1}}}{{{d1}}}\\).",
                f"You eat \\(\\dfrac{{{e_n}}}{{{e_d}}} \\times \\dfrac{{{n1}}}{{{d1}}} = {eaten}\\).",
                f"Left over: \\(\\dfrac{{{n1}}}{{{d1}}} - {eaten} = {ans}\\).",
            ],
            analogy_prompt="Like eating part of leftover pizza — what remains after two sequential fractions are removed.",
            answer_format_hint="Enter as a simplified fraction, e.g. 1/2.",
            youtube_search_query="fraction of a fraction word problem pizza arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning fraction word problems where you take a fraction of a remaining amount. Can you explain the approach and give me 3 practice problems?",
            web_search_query="fraction of a fraction word problem arithmetic site:khanacademy.org",
        )

    def _wp_medium(self) -> Problem:
        """Speed / distance / time."""
        options = [(120, 40), (180, 60), (240, 60), (150, 50), (210, 70), (280, 70), (250, 50)]
        d, r = random.choice(options)
        t = d // r
        return Problem(
            id=self._make_id("word_problem", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.medium,
            question=(
                f"A car travels \\({d}\\) miles at a constant speed of \\({r}\\) mph. "
                "How many hours does the trip take?"
            ),
            correct_answer=str(t),
            worked_example=[
                "Use: \\(\\text{time} = \\dfrac{\\text{distance}}{\\text{rate}}\\).",
                f"\\(t = \\dfrac{{{d}}}{{{r}}} = {t}\\) hours.",
            ],
            analogy_prompt="Like a road trip planner — time equals distance divided by speed, just rearrange the formula.",
            answer_format_hint="Enter a whole number.",
            youtube_search_query="distance rate time formula word problem arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning distance = rate × time word problems. Can you explain the formula, show 2 examples (finding time, distance, and rate), and give me 3 practice problems?",
            web_search_query="distance rate time word problem arithmetic site:khanacademy.org",
        )

    def _wp_hard(self) -> Problem:
        """Two-train meeting problem."""
        options = [(65, 75, 420), (50, 70, 360), (60, 80, 420), (45, 55, 300), (40, 60, 200)]
        a, b, D = random.choice(options)
        t = D // (a + b)
        return Problem(
            id=self._make_id("word_problem", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.hard,
            question=(
                f"Two trains are \\({D}\\) miles apart and travel toward each other. "
                f"Train A travels at \\({a}\\) mph and Train B at \\({b}\\) mph. "
                "How many hours until they meet?"
            ),
            correct_answer=str(t),
            worked_example=[
                f"Combined speed: \\({a} + {b} = {a+b}\\) mph.",
                f"Time to close \\({D}\\) miles: \\(t = \\dfrac{{{D}}}{{{a+b}}} = {t}\\) hours.",
            ],
            analogy_prompt="Like two people walking toward each other — they cover the gap at their combined speed.",
            answer_format_hint="Enter a whole number.",
            youtube_search_query="two trains meeting word problem combined speed arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning 'two objects moving toward each other' word problems. Can you explain combined speed, show 2 examples, and give me 3 practice problems?",
            web_search_query="two trains meeting word problem combined speed arithmetic site:khanacademy.org",
        )

    # ── Explain-it-Back ──────────────────────────────────────────────────────

    def gen_explain_it_back(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._eib_easy()
        if difficulty == Difficulty.medium:
            return self._eib_medium()
        return self._eib_hard()

    def _eib_easy(self) -> Problem:
        return Problem(
            id=self._make_id("explain_it_back", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.explain_it_back,
            difficulty=Difficulty.easy,
            question=(
                "In your own words, explain what a fraction represents. "
                "What do the numerator and denominator each tell you?"
            ),
            correct_answer=None,
            rubric=[
                "Describes a fraction as a part of a whole (or division of two quantities).",
                "Explains that the numerator is how many parts are taken.",
                "Explains that the denominator is the total number of equal parts.",
            ],
            answer_format_hint="Write 2–4 sentences in plain English.",
            youtube_search_query="what is a fraction numerator denominator explained arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I need to explain what a fraction is in my own words, covering the numerator and denominator. Can you give me feedback on this explanation: [write your explanation here]?",
            web_search_query="what is a fraction numerator denominator explained site:khanacademy.org",
        )

    def _eib_medium(self) -> Problem:
        return Problem(
            id=self._make_id("explain_it_back", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.explain_it_back,
            difficulty=Difficulty.medium,
            question=(
                "Explain why order of operations (PEMDAS) is necessary. "
                "What would happen without a shared convention?"
            ),
            correct_answer=None,
            rubric=[
                "Notes that without a convention, the same expression could have multiple values.",
                "Identifies that PEMDAS is an agreed-upon convention (not a mathematical law).",
                "Gives a concrete example showing ambiguity (e.g. 2 + 3 × 4).",
            ],
            answer_format_hint="Write 3–5 sentences. Include an example.",
            youtube_search_query="why do we need order of operations PEMDAS explained arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I need to explain why PEMDAS (order of operations) is necessary. Can you give me feedback on this explanation: [write your explanation here]?",
            web_search_query="why order of operations necessary PEMDAS convention site:khanacademy.org",
        )

    def _eib_hard(self) -> Problem:
        return Problem(
            id=self._make_id("explain_it_back", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.explain_it_back,
            difficulty=Difficulty.hard,
            question=(
                "Explain the difference between a ratio and a fraction. "
                "Are they always interchangeable? Give an example where they differ."
            ),
            correct_answer=None,
            rubric=[
                "Notes that a fraction always represents part of a whole (numerator ≤ denominator often implied).",
                "Notes that a ratio compares two separate quantities (e.g. 3 cats to 5 dogs).",
                "Gives a concrete example showing a ratio that is not a part-of-whole fraction.",
            ],
            answer_format_hint="Write 4–6 sentences. Include a concrete example.",
            youtube_search_query="difference between ratio and fraction explained arithmetic",
            youtube_channels=["Khan Academy", "Math Antics", "BriTheMathGuy"],
            llm_teach_prompt="I need to explain the difference between a ratio and a fraction, including an example where they differ. Can you give me feedback on this explanation: [write your explanation here]?",
            web_search_query="difference ratio fraction arithmetic site:khanacademy.org",
        )
