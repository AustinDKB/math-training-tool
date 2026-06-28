from __future__ import annotations
import random
from fractions import Fraction
from ..models import Problem, ProblemType, Difficulty
from .base import TopicGenerator


class P2Generator(TopicGenerator):
    topic_id = "P2"

    def gen_fill_blank(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._fill_blank_easy()
        if difficulty == Difficulty.medium:
            return self._fill_blank_medium()
        return self._fill_blank_hard()

    # ── Easy (6 variants) ────────────────────────────────────────────────────

    def _fill_blank_easy(self) -> Problem:
        kind = random.choice([
            "solve_linear", "eval_linear", "eval_quad",
            "slope", "y_intercept", "proportion",
        ])

        if kind == "solve_linear":
            a = random.randint(1, 8)
            x = random.randint(-10, 10)
            b = random.randint(-12, 12)
            c = a * x + b
            if b >= 0:
                q = f"Solve for \\(x\\): \\({a}x + {b} = {c}\\)."
            else:
                q = f"Solve for \\(x\\): \\({a}x - {abs(b)} = {c}\\)."
            steps = [
                f"Subtract \\({b}\\) from both sides: \\({a}x = {c - b}\\).",
                f"Divide by \\({a}\\): \\(x = {x}\\).",
            ]
            ans = str(x)
            hint = "Enter the value of x."
            label = "x"

        elif kind == "eval_linear":
            m = random.randint(-5, 5)
            while m == 0:
                m = random.randint(-5, 5)
            b = random.randint(-8, 8)
            xv = random.randint(-5, 5)
            result = m * xv + b
            m_str = f"{m}" if m != 1 else ""
            if m == -1:
                m_str = "-"
            if b >= 0:
                q = f"If \\(x = {xv}\\), what is \\({m}x + {b}\\)?"
            else:
                q = f"If \\(x = {xv}\\), what is \\({m}x - {abs(b)}\\)?"
            steps = [
                f"Substitute \\(x = {xv}\\): \\({m}({xv}) + ({b})\\).",
                f"\\(= {m*xv} + {b} = {result}\\).",
            ]
            ans = str(result)
            hint = "Enter a whole number."
            label = ""

        elif kind == "eval_quad":
            a = random.randint(1, 3)
            b = random.randint(-4, 4)
            c = random.randint(-5, 5)
            xv = random.randint(-3, 3)
            result = a * xv**2 + b * xv + c
            b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            c_str = f"+ {c}" if c >= 0 else f"- {abs(c)}"
            q = f"If \\(x = {xv}\\), evaluate \\({a}x^2 {b_str}x {c_str}\\)."
            steps = [
                f"Substitute: \\({a}({xv})^2 + ({b})({xv}) + ({c})\\).",
                f"\\(= {a*xv**2} + ({b*xv}) + {c} = {result}\\).",
            ]
            ans = str(result)
            hint = "Enter a whole number."
            label = ""

        elif kind == "slope":
            m = random.randint(-6, 6)
            while m == 0:
                m = random.randint(-6, 6)
            b = random.randint(-8, 8)
            b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = f"What is the slope of \\(y = {m}x {b_str}\\)?"
            steps = [
                "In slope-intercept form \\(y = mx + b\\), the slope is \\(m\\).",
                f"Here \\(m = {m}\\).",
            ]
            ans = str(m)
            hint = "Enter a whole number (may be negative)."
            label = "m"

        elif kind == "y_intercept":
            m = random.randint(-5, 5)
            while m == 0:
                m = random.randint(-5, 5)
            b = random.randint(-10, 10)
            b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = f"What is the \\(y\\)-intercept of \\(y = {m}x {b_str}\\)?"
            steps = [
                "The \\(y\\)-intercept is the value of \\(y\\) when \\(x = 0\\).",
                f"Substitute \\(x = 0\\): \\(y = {m}(0) {b_str} = {b}\\).",
            ]
            ans = str(b)
            hint = "Enter a whole number."
            label = "b"

        else:  # proportion: a/b = x/c → x = a*c/b
            a3, b3 = random.randint(2, 6), random.randint(2, 6)
            c3 = random.randint(2, 8)
            x3 = a3 * c3 // b3 if a3 * c3 % b3 == 0 else None
            if x3 is None or x3 <= 0:
                a3, b3, c3, x3 = 3, 6, 8, 4  # 3/6 = x/8 → x=4
            q = f"Solve for \\(x\\): \\(\\dfrac{{{a3}}}{{{b3}}} = \\dfrac{{x}}{{{c3}}}\\)."
            steps = [
                f"Cross-multiply: \\({a3} \\times {c3} = {b3} \\times x\\).",
                f"\\({a3 * c3} = {b3}x\\).",
                f"\\(x = \\dfrac{{{a3 * c3}}}{{{b3}}} = {x3}\\).",
            ]
            ans = str(x3)
            hint = "Enter a whole number."
            label = "x"

        return Problem(
            id=self._make_id("fill_blank", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.easy,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like isolating an ingredient in a recipe — undo each step in reverse to find the unknown.",
            answer_format_hint=hint,
            answer_label=label,
            youtube_search_query="solving linear equations algebra one step two step beginner",
            youtube_channels=["Khan Academy", "Eddie Woo", "Mario's Math Tutoring"],
            llm_teach_prompt="I'm just learning algebra. Can you teach me how to solve basic linear equations and evaluate expressions, step by step, then give me 3 practice problems?",
            web_search_query="solving linear equations algebra basics examples site:khanacademy.org",
        )

    # ── Medium (5 variants) ──────────────────────────────────────────────────

    def _fill_blank_medium(self) -> Problem:
        kind = random.choice([
            "linear_both_sides", "distributive",
            "frac_linear", "nested_dist", "word_perimeter",
        ])

        if kind == "linear_both_sides":
            a = random.randint(2, 8)
            c = random.randint(1, a - 1)
            x = random.randint(-8, 8)
            b = random.randint(-10, 10)
            d = (a - c) * x + b
            if b >= 0 and d >= 0:
                q = f"Solve for \\(x\\): \\({a}x + {b} = {c}x + {d}\\)."
            elif b < 0 and d >= 0:
                q = f"Solve for \\(x\\): \\({a}x - {abs(b)} = {c}x + {d}\\)."
            elif b >= 0 and d < 0:
                q = f"Solve for \\(x\\): \\({a}x + {b} = {c}x - {abs(d)}\\)."
            else:
                q = f"Solve for \\(x\\): \\({a}x - {abs(b)} = {c}x - {abs(d)}\\)."
            steps = [
                f"Subtract \\({c}x\\) from both sides: \\({a-c}x + {b} = {d}\\).",
                f"Subtract \\({b}\\): \\({a-c}x = {d - b}\\).",
                f"Divide by \\({a-c}\\): \\(x = {x}\\).",
            ]
            ans = str(x)
            hint = "Enter the value of x."
            label = "x"

        elif kind == "distributive":
            a = random.randint(2, 6)
            b = random.randint(-6, 6)
            while b == 0:
                b = random.randint(-6, 6)
            x = random.randint(-5, 5)
            c = a * (x + b)
            b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = f"Solve for \\(x\\): \\({a}(x {b_str}) = {c}\\)."
            steps = [
                f"Distribute: \\({a}x + {a*b} = {c}\\).",
                f"Subtract \\({a*b}\\): \\({a}x = {c - a*b}\\).",
                f"Divide by \\({a}\\): \\(x = {x}\\).",
            ]
            ans = str(x)
            hint = "Enter the value of x."
            label = "x"

        elif kind == "frac_linear":
            # x/a + b = c  → x = a(c - b)
            a = random.randint(2, 6)
            b = random.randint(-5, 5)
            x = random.randint(-8, 8)
            c = Fraction(x, a) + b
            if c.denominator == 1:
                c_str = str(c.numerator)
            else:
                c_str = f"\\dfrac{{{c.numerator}}}{{{c.denominator}}}"
            b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = f"Solve for \\(x\\): \\(\\dfrac{{x}}{{{a}}} {b_str} = {c_str}\\)."
            steps = [
                f"Subtract \\({b}\\) from both sides: \\(\\dfrac{{x}}{{{a}}} = {c - b}\\).",
                f"Multiply both sides by \\({a}\\): \\(x = {x}\\).",
            ]
            ans = str(x)
            hint = "Enter the value of x."
            label = "x"

        elif kind == "nested_dist":
            a = random.randint(2, 4)
            b = random.randint(1, 4)
            c = random.randint(-4, 4)
            while c == 0:
                c = random.randint(-4, 4)
            x = random.randint(-4, 4)
            rhs = a * (b * x + c)
            c_s = f"+ {c}" if c >= 0 else f"- {abs(c)}"
            bx_s = f"{b}x" if b > 1 else "x"
            q = f"Solve for \\(x\\): \\({a}({bx_s} {c_s}) = {rhs}\\)."
            steps = [
                f"Distribute: \\({a*b}x + {a*c} = {rhs}\\).",
                f"Subtract \\({a*c}\\): \\({a*b}x = {rhs - a*c}\\).",
                f"Divide by \\({a*b}\\): \\(x = {x}\\).",
            ]
            ans = str(x)
            hint = "Enter the value of x."
            label = "x"

        else:  # word_perimeter
            # Rectangle: length = width + d, perimeter = P → find width
            d = random.randint(2, 8)
            w = random.randint(3, 12)
            l = w + d
            P = 2 * (w + l)
            q = (
                f"A rectangle has perimeter \\({P}\\). "
                f"The length is \\({d}\\) more than the width. "
                f"What is the width?"
            )
            steps = [
                f"Let width = \\(w\\). Then length = \\(w + {d}\\).",
                f"Perimeter: \\(2(w + w + {d}) = {P}\\).",
                f"\\(2(2w + {d}) = {P}\\) → \\(4w + {2*d} = {P}\\).",
                f"\\(4w = {P - 2*d}\\) → \\(w = {w}\\).",
            ]
            ans = str(w)
            hint = "Enter a whole number."
            label = "w"

        return Problem(
            id=self._make_id("fill_blank", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.medium,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like unwrapping a nested gift — apply the distributive property to clear each layer.",
            answer_format_hint=hint,
            answer_label=label,
            youtube_search_query="solving linear equations distributive property variables both sides algebra",
            youtube_channels=["Khan Academy", "Eddie Woo", "Mario's Math Tutoring", "Wrath of Math"],
            llm_teach_prompt="I'm learning to solve multi-step linear equations, including ones with the distributive property and variables on both sides. Can you walk me through the steps and give me 3 practice problems of increasing difficulty?",
            web_search_query="multi-step linear equations distributive property algebra examples",
        )

    # ── Hard (5 variants) ────────────────────────────────────────────────────

    def _fill_blank_hard(self) -> Problem:
        kind = random.choice([
            "factor_quadratic", "complete_square_vertex",
            "num_real_solutions", "expand_constant", "system_substitution",
        ])

        if kind == "factor_quadratic":
            p = random.randint(-7, 7)
            q_val = random.randint(-7, 7)
            while p == 0 or q_val == 0 or p == q_val:
                p, q_val = random.randint(-7, 7), random.randint(-7, 7)
            b = p + q_val
            c = p * q_val
            b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            c_s = f"+ {c}" if c >= 0 else f"- {abs(c)}"
            q = f"Factor: \\(x^2 {b_s}x {c_s}\\). Enter the factored form."
            r1, r2 = -p, -q_val
            def _fstr(n: int) -> str:
                return f"(x+{n})" if n >= 0 else f"(x{n})"
            ans = _fstr(p) + _fstr(q_val)
            steps = [
                f"Find two numbers that multiply to \\({c}\\) and add to \\({b}\\): \\({p}\\) and \\({q_val}\\).",
                f"Factor: \\((x + {p})(x + {q_val})\\).",
                f"Roots are \\(x = {r1}\\) or \\(x = {r2}\\).",
            ]
            hint = "Enter factored form, e.g. (x-3)(x+2) — order doesn't matter."
            yt_search = "factoring quadratics find two numbers multiply add algebra"
            channels = ["blackpenredpen", "Mario's Math Tutoring", "BriTheMathGuy"]
            llm_prompt = "I'm learning to factor quadratics like x²+bx+c. Can you teach me how to find two numbers that multiply to c and add to b, work through 2 examples, then give me 3 practice problems?"
            web_search = "factoring quadratics examples algebra find two numbers site:khanacademy.org"
            prereqs: list[str] = []

        elif kind == "complete_square_vertex":
            # y = x² + bx + c, find x-coordinate of vertex = -b/2
            b = random.choice([-8, -6, -4, -2, 2, 4, 6, 8, 10])
            c = random.randint(-10, 10)
            vertex_x = -b // 2
            b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            c_s = f"+ {c}" if c >= 0 else f"- {abs(c)}"
            q = f"Find the \\(x\\)-coordinate of the vertex of \\(y = x^2 {b_s}x {c_s}\\)."
            steps = [
                "For \\(y = ax^2 + bx + c\\), vertex x-coordinate is \\(x = -b/(2a)\\).",
                f"Here \\(a = 1\\), \\(b = {b}\\): \\(x = -({b})/(2 \\cdot 1) = {vertex_x}\\).",
            ]
            ans = str(vertex_x)
            hint = "Enter the x-coordinate of the vertex."
            yt_search = "vertex of parabola formula x equals negative b over 2a algebra"
            channels = ["Khan Academy", "Professor Leonard", "Mario's Math Tutoring"]
            llm_prompt = "I'm learning how to find the vertex of a parabola y=ax²+bx+c. Can you teach me the vertex formula x=-b/(2a), explain why it works, and give me 3 practice problems?"
            web_search = "vertex parabola formula algebra examples x coordinate"
            prereqs = []

        elif kind == "num_real_solutions":
            # Generate quadratic with controlled discriminant
            template = random.choice(["two_sols", "one_sol", "no_sols"])
            if template == "two_sols":
                p = random.randint(-5, 5)
                q_val = random.randint(-5, 5)
                while p == 0 or q_val == 0 or p == q_val:
                    p, q_val = random.randint(-5, 5), random.randint(-5, 5)
                b = p + q_val
                c = p * q_val
                count = 2
            elif template == "one_sol":
                b = random.choice([-8, -6, -4, 4, 6, 8])
                c = (b * b) // 4  # perfect square: x² + bx + b²/4 = (x + b/2)²
                count = 1
            else:
                # no real solutions: discriminant b² - 4c < 0
                b = random.randint(-3, 3)
                c = b * b // 4 + random.randint(1, 5)  # ensure disc < 0
                disc = b * b - 4 * c
                while disc >= 0:
                    c += 1
                    disc = b * b - 4 * c
                count = 0
            b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            c_s = f"+ {c}" if c >= 0 else f"- {abs(c)}"
            disc = b * b - 4 * c
            q = f"How many real solutions does \\(x^2 {b_s}x {c_s} = 0\\) have?"
            steps = [
                f"Discriminant: \\(\\Delta = b^2 - 4ac = ({b})^2 - 4(1)({c}) = {b*b} - {4*c} = {disc}\\).",
                f"\\(\\Delta {'> 0' if disc > 0 else '= 0' if disc == 0 else '< 0'}\\) → "
                f"{'2 real solutions' if disc > 0 else '1 real solution' if disc == 0 else 'no real solutions'}.",
            ]
            ans = str(count)
            hint = "Enter 0, 1, or 2."
            yt_search = "discriminant b squared minus 4ac quadratic equation real solutions algebra"
            channels = ["Khan Academy", "Organic Chemistry Tutor", "BriTheMathGuy"]
            llm_prompt = "I'm learning about the discriminant b²-4ac for quadratic equations. Can you explain what each case (positive, zero, negative) means for the number of solutions, and give me 3 practice problems?"
            web_search = "discriminant quadratic formula real solutions examples algebra"
            prereqs = ["factoring_quadratics"]

        elif kind == "expand_constant":
            # Expand (x+a)(x+b), ask for the constant term
            a = random.randint(-8, 8)
            b = random.randint(-8, 8)
            while a == 0 or b == 0:
                a, b = random.randint(-8, 8), random.randint(-8, 8)
            constant = a * b
            a_s = f"+ {a}" if a >= 0 else f"- {abs(a)}"
            b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = f"Expand \\((x {a_s})(x {b_s})\\). What is the constant term?"
            steps = [
                f"FOIL: \\(x^2 + {a}x + {b}x + {a} \\times {b}\\).",
                f"\\(= x^2 + {a+b}x + {constant}\\).",
                f"Constant term: \\({constant}\\).",
            ]
            ans = str(constant)
            hint = "Enter the constant term (a whole number)."
            yt_search = "FOIL method multiplying binomials algebra explained"
            channels = ["Khan Academy", "Mario's Math Tutoring", "Wrath of Math"]
            llm_prompt = "I'm learning to multiply binomials using FOIL (First, Outer, Inner, Last). Can you explain each step, show 2 examples, and give me 3 practice problems?"
            web_search = "FOIL method multiplying binomials algebra examples"
            prereqs = []

        else:  # system_substitution
            # Solve simple 2×2: y = ax + b, y = cx + d
            a = random.randint(-4, 4)
            c = random.randint(-4, 4)
            while a == c:
                c = random.randint(-4, 4)
            x_sol = random.randint(-4, 4)
            b = random.randint(-6, 6)
            d = (a - c) * x_sol + b
            y_sol = a * x_sol + b
            b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            d_s = f"+ {d}" if d >= 0 else f"- {abs(d)}"
            q = (
                f"Solve the system: \\(y = {a}x {b_s}\\) and \\(y = {c}x {d_s}\\). "
                f"What is \\(x\\)?"
            )
            steps = [
                f"Set equal: \\({a}x {b_s} = {c}x {d_s}\\).",
                f"\\({a-c}x = {d - b}\\).",
                f"\\(x = {x_sol}\\).",
            ]
            ans = str(x_sol)
            hint = "Enter the value of x."
            yt_search = "solving systems of equations substitution method algebra"
            channels = ["Khan Academy", "Organic Chemistry Tutor", "Wrath of Math"]
            llm_prompt = "I'm learning to solve systems of two linear equations using substitution. Can you walk me through the steps and give me 2 practice problems?"
            web_search = "systems of equations substitution method algebra examples"
            prereqs = ["linear_equations"]

        return Problem(
            id=self._make_id("fill_blank", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.hard,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like finding where two roads intersect — set up the equation and solve for the crossing point.",
            answer_format_hint=hint,
            youtube_search_query=yt_search,
            youtube_channels=channels,
            llm_teach_prompt=llm_prompt,
            web_search_query=web_search,
            prereq_techniques=prereqs,
        )

    # ── Multiple Choice ──────────────────────────────────────────────────────

    def gen_multiple_choice(self, difficulty: Difficulty) -> Problem:
        kind = random.choice(["solve_linear", "slope", "eval_expr"])

        if kind == "solve_linear" or difficulty == Difficulty.hard:
            a = random.randint(2, 7)
            x = random.randint(-8, 8)
            b = random.randint(-10, 10)
            c = a * x + b
            b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = f"Solve for \\(x\\): \\({a}x {b_str} = {c}\\)."
            correct = str(x)
            choices = [correct, str(x + 1), str(x - 1), str((c - b) * a)]
            worked = [
                f"Subtract \\({b}\\): \\({a}x = {c-b}\\).",
                f"Divide by \\({a}\\): \\(x = {x}\\).",
            ]

        elif kind == "slope":
            m = random.randint(-6, 6)
            while m == 0:
                m = random.randint(-6, 6)
            b = random.randint(-8, 8)
            b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = f"What is the slope of \\(y = {m}x {b_str}\\)?"
            correct = str(m)
            choices = [correct, str(b), str(m + 1), str(-m)]
            worked = [f"In \\(y = mx + b\\), slope = \\(m = {m}\\)."]

        else:  # eval_expr
            m = random.randint(2, 5)
            b = random.randint(-6, 6)
            xv = random.randint(-4, 4)
            result = m * xv + b
            b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = f"If \\(x = {xv}\\), what is \\({m}x {b_str}\\)?"
            correct = str(result)
            choices = [correct, str(result + 1), str(result - m), str(m + xv + b)]
            worked = [f"\\({m}({xv}) + ({b}) = {m*xv} + {b} = {result}\\)."]

        random.shuffle(choices)
        choices = list(dict.fromkeys(choices))[:4]
        while len(choices) < 4:
            choices.append(str(int(correct) + len(choices)))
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
            analogy_prompt="Like a balance scale — whatever you do to one side, you must do to the other.",
            answer_format_hint="Select the correct value.",
            youtube_search_query="solving linear equations algebra step by step isolate variable",
            youtube_channels=["Khan Academy", "Eddie Woo", "Mario's Math Tutoring"],
            llm_teach_prompt="I'm practicing algebra basics: solving equations and identifying slope. Can you quiz me with 3 multiple-choice style questions and explain any I get wrong?",
            web_search_query="linear equations algebra examples slope intercept form site:khanacademy.org",
        )

    # ── Step-by-Step ─────────────────────────────────────────────────────────

    def gen_step_by_step(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._sbs_easy()
        if difficulty == Difficulty.medium:
            return self._sbs_medium()
        return self._sbs_hard()

    def _sbs_easy(self) -> Problem:
        """Two-step linear: ax + b = c — 2 steps."""
        a = random.randint(2, 8)
        x = random.randint(-6, 6)
        b = random.randint(-8, 8)
        c = a * x + b
        b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
        return Problem(
            id=self._make_id("step_by_step", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.easy,
            question=f"Solve step by step: \\({a}x {b_s} = {c}\\).",
            steps=[
                f"Subtract \\({b}\\) from both sides. What is \\({c} - ({b})\\)?",
                f"You have \\({a}x = {c - b}\\). Divide both sides by \\({a}\\). What is \\(x\\)?",
            ],
            step_answers=[str(c - b), str(x)],
            correct_answer=str(x),
            worked_example=[
                f"Subtract \\({b}\\): \\({a}x = {c} - ({b}) = {c-b}\\).",
                f"Divide by \\({a}\\): \\(x = {c-b} \\div {a} = {x}\\).",
            ],
            analogy_prompt="Like unpacking a box — undo the addition first, then undo the multiplication.",
            answer_format_hint="Enter a whole number at each step.",
            youtube_search_query="two step linear equations algebra subtract then divide step by step",
            youtube_channels=["Khan Academy", "Eddie Woo", "Mario's Math Tutoring"],
            llm_teach_prompt="I'm learning to solve two-step linear equations. Can you walk me through the standard approach — subtract first, then divide — and give me 3 practice problems?",
            web_search_query="solving two step linear equations algebra examples",
        )

    def _sbs_medium(self) -> Problem:
        """Elimination — 4 steps: multiply → add equations → solve x → solve y."""
        # ax + by = c1, dx + ey = c2 with integer solutions
        x_sol = random.randint(-4, 4)
        y_sol = random.randint(-4, 4)
        a, b = random.randint(1, 4), random.randint(1, 4)
        d, e = random.randint(1, 4), random.randint(1, 4)
        while a * e == b * d:  # avoid dependent system
            d, e = random.randint(1, 4), random.randint(1, 4)
        c1 = a * x_sol + b * y_sol
        c2 = d * x_sol + e * y_sol
        # Eliminate y: multiply eq1 by e, eq2 by b
        # (a*e)x + (b*e)y = c1*e
        # (d*b)x + (e*b)y = c2*b  ← subtract
        ae, db = a * e, d * b
        new_coef = ae - db
        new_rhs = c1 * e - c2 * b
        return Problem(
            id=self._make_id("step_by_step", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.medium,
            question=(
                f"Solve by elimination:\n"
                f"Eq 1: \\({a}x + {b}y = {c1}\\)\n"
                f"Eq 2: \\({d}x + {e}y = {c2}\\)"
            ),
            steps=[
                f"Multiply Eq 1 by \\({e}\\) → \\({a*e}x + {b*e}y = {c1*e}\\). "
                f"Multiply Eq 2 by \\({b}\\) → \\({d*b}x + {e*b}y = {c2*b}\\). "
                f"Now subtract Eq 2 from Eq 1. Enter the \\(x\\)-coefficient of the result.",
                f"The \\(y\\) terms cancel. Enter the right-hand side of the resulting equation "
                f"(Eq 1's RHS minus Eq 2's RHS after scaling).",
                f"You now have \\({new_coef}x = {new_rhs}\\). Enter the value of \\(x\\).",
                f"Substitute \\(x = {x_sol}\\) into Eq 1: \\({a}({x_sol}) + {b}y = {c1}\\). Enter the value of \\(y\\).",
            ],
            step_answers=[str(new_coef), str(new_rhs), str(x_sol), str(y_sol)],
            correct_answer=str(y_sol),
            worked_example=[
                f"Eq 1 × {e}: \\({a*e}x + {b*e}y = {c1*e}\\).",
                f"Eq 2 × {b}: \\({d*b}x + {e*b}y = {c2*b}\\).",
                f"Subtract: \\({new_coef}x = {new_rhs}\\) → \\(x = {x_sol}\\).",
                f"Substitute: \\({a}({x_sol}) + {b}y = {c1}\\) → \\(y = {y_sol}\\).",
            ],
            analogy_prompt="Like a relay race — eliminate one variable per round until only one remains.",
            answer_format_hint="Enter a whole number at each step.",
            youtube_search_query="solving systems of equations elimination method algebra step by step",
            youtube_channels=["Professor Leonard", "Organic Chemistry Tutor", "Wrath of Math"],
            llm_teach_prompt="I'm learning the elimination method for systems of equations. Can you walk me through multiplying equations to match coefficients, then subtracting, and give me 2 practice problems?",
            web_search_query="systems of equations elimination method algebra examples step by step",
            prereq_techniques=["linear_equations"],
        )

    def _sbs_hard(self) -> Problem:
        """AC method for ax²+bx+c — 5 hardcoded cases, 4 steps."""
        # (A, B, C, split_lo, split_hi, ac_val, root_neg, root_frac)
        cases = [
            (2, 7, 3, 1, 6, 6, "-3", "-1/2"),
            (2, 9, 4, 1, 8, 8, "-4", "-1/2"),
            (3, 7, 2, 1, 6, 6, "-2", "-1/3"),
            (2, 5, 2, 1, 4, 4, "-2", "-1/2"),
            (3, 8, 4, 2, 6, 12, "-2", "-2/3"),
        ]
        A, B, C, split_lo, split_hi, ac_val, r_neg, r_frac = random.choice(cases)
        # roots ordered: smaller float first
        r_vals = sorted([Fraction(r_neg), Fraction(r_frac)])
        ans = f"{r_vals[0]},{r_vals[1]}"
        return Problem(
            id=self._make_id("step_by_step", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.hard,
            question=f"Factor \\({A}x^2 + {B}x + {C}\\) using the AC method, then find the roots.",
            steps=[
                f"Step 1 — Compute \\(ac\\): \\({A} \\times {C} = ?\\)",
                f"Step 2 — Find two integers that multiply to \\({ac_val}\\) and add to \\({B}\\). "
                f"Enter them as a comma-separated pair (smaller first).",
                f"Step 3 — What is the larger (closer to 0) root? Enter as a fraction or integer.",
                f"Step 4 — Enter both roots as: smaller,larger (e.g. -3,-1/2).",
            ],
            step_answers=[
                str(ac_val),
                f"{split_lo},{split_hi}",
                str(r_vals[1]),
                ans,
            ],
            correct_answer=ans,
            worked_example=[
                f"\\(ac = {A} \\times {C} = {ac_val}\\).",
                f"Two numbers multiplying to \\({ac_val}\\) and adding to \\({B}\\): "
                f"\\({split_lo}\\) and \\({split_hi}\\).",
                f"Rewrite \\({B}x = {split_lo}x + {split_hi}x\\), factor by grouping.",
                f"Roots: \\(x = {r_vals[0]}\\) and \\(x = {r_vals[1]}\\).",
            ],
            analogy_prompt="Like reverse-engineering a product — the AC method recovers the factors that built the quadratic.",
            answer_format_hint="Final step: enter roots as smaller,larger (e.g. -3,-1/2).",
            youtube_search_query="AC method factoring quadratics when leading coefficient not 1 algebra",
            youtube_channels=["blackpenredpen", "Mario's Math Tutoring", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning the AC method for factoring quadratics like ax²+bx+c where a≠1. Can you teach me each step, work through an example, then give me 2 practice problems?",
            web_search_query="AC method factoring quadratics algebra examples leading coefficient",
            prereq_techniques=["factoring_quadratics"],
        )

    # ── Concept Check ────────────────────────────────────────────────────────

    def gen_concept_check(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._cc_easy()
        if difficulty == Difficulty.medium:
            return self._cc_medium()
        return self._cc_hard()

    def _cc_easy(self) -> Problem:
        choices = ["True", "False"]
        return Problem(
            id=self._make_id("concept_check", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.easy,
            question=(
                "True or False: The equation \\(x^2 = 9\\) has exactly one solution."
            ),
            choices=choices,
            correct_index=1,
            correct_answer="False",
            worked_example=[
                "\\(x^2 = 9\\) means \\(x = \\pm 3\\).",
                "There are two solutions: \\(x = 3\\) and \\(x = -3\\).",
                "A common mistake is only writing the positive root.",
            ],
            analogy_prompt="Like a number line — squaring erases the sign, giving two solutions with equal absolute value.",
            answer_format_hint="Select True or False.",
            youtube_search_query="solving x squared equals number both positive negative roots algebra",
            youtube_channels=["Khan Academy", "Eddie Woo", "BriTheMathGuy"],
            llm_teach_prompt="I'm learning that x²=9 has two solutions, not one. Can you explain why, show me how to always check both ±√, and quiz me with 2 quick questions?",
            web_search_query="quadratic equation two solutions plus minus algebra examples",
        )

    def _cc_medium(self) -> Problem:
        choices = [
            "The direction of the inequality flips.",
            "Both sides increase by the same amount.",
            "The variable moves to the other side.",
            "The inequality becomes an equation.",
        ]
        return Problem(
            id=self._make_id("concept_check", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.medium,
            question=(
                "When you multiply or divide both sides of an inequality by a "
                "negative number, what must you do?"
            ),
            choices=choices,
            correct_index=0,
            correct_answer=choices[0],
            worked_example=[
                "Example: \\(-2x < 6\\). Divide by \\(-2\\).",
                "Incorrect: \\(x < -3\\).",
                "Correct: flip the sign → \\(x > -3\\).",
                "Multiplying/dividing by a negative reverses the order of the number line.",
            ],
            analogy_prompt="Like a one-way street that flips direction when crossing the median — dividing by negative reverses order.",
            answer_format_hint="Select the correct rule.",
            youtube_search_query="inequalities flip sign multiply divide negative number algebra rule",
            youtube_channels=["Khan Academy", "Eddie Woo", "Wrath of Math"],
            llm_teach_prompt="I'm learning about inequalities. Can you explain why the sign flips when multiplying or dividing by a negative number, give me 2 examples, and quiz me?",
            web_search_query="inequalities flip sign negative number algebra rule explained examples",
        )

    def _cc_hard(self) -> Problem:
        choices = [
            "They may have 0, 1, or infinitely many solutions.",
            "They always have exactly one solution.",
            "They always have no solution.",
            "They always have exactly two solutions.",
        ]
        return Problem(
            id=self._make_id("concept_check", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.hard,
            question=(
                "A system of two linear equations in two variables — "
                "which statement best describes the possible solution sets?"
            ),
            choices=choices,
            correct_index=0,
            correct_answer=choices[0],
            worked_example=[
                "Parallel lines → no solution (inconsistent system).",
                "Intersecting lines → exactly one solution.",
                "Same line (coincident) → infinitely many solutions.",
                "Geometrically, you're asking where two lines meet.",
            ],
            analogy_prompt="Like roads that are parallel, crossing, or identical — two lines can have no, one, or infinite meeting points.",
            answer_format_hint="Select the most complete description.",
            youtube_search_query="systems of linear equations no solution one solution infinite solutions algebra",
            youtube_channels=["Khan Academy", "Professor Leonard", "Wrath of Math"],
            llm_teach_prompt="I'm learning about the three possible outcomes for a system of two linear equations (no solution, one solution, infinitely many). Can you explain geometrically what each means and give me examples of all three?",
            web_search_query="system of linear equations types of solutions no one infinite algebra",
        )

    # ── Word Problem ─────────────────────────────────────────────────────────

    def gen_word_problem(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._wp_easy()
        if difficulty == Difficulty.medium:
            return self._wp_medium()
        return self._wp_hard()

    def _wp_easy(self) -> Problem:
        """Age word problem: Maria is x years old; in y years she'll be z."""
        options = [(5, 16), (3, 12), (4, 18), (6, 24), (2, 10)]
        years, future_age = random.choice(options)
        current = future_age - years
        return Problem(
            id=self._make_id("word_problem", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.easy,
            question=(
                f"Maria will be \\({future_age}\\) years old in \\({years}\\) years. "
                "How old is she now?"
            ),
            correct_answer=str(current),
            worked_example=[
                f"Let \\(x\\) = Maria's current age.",
                f"Equation: \\(x + {years} = {future_age}\\).",
                f"Solve: \\(x = {future_age} - {years} = {current}\\).",
            ],
            analogy_prompt="Like a timeline — if you know the future and how much time passes, subtract to find the present.",
            answer_format_hint="Enter a whole number.",
            youtube_search_query="algebra word problems age problems setting up equations",
            youtube_channels=["Khan Academy", "Mario's Math Tutoring", "Eddie Woo"],
            llm_teach_prompt="I'm learning to set up and solve algebra word problems about ages. Can you show me how to translate words into an equation, solve an example, and give me 2 practice problems?",
            web_search_query="algebra age word problems examples setting up equations",
        )

    def _wp_medium(self) -> Problem:
        """Mixture problem: two solutions mixed to hit a target concentration."""
        options = [(30, 70, 50, 10, 5), (20, 60, 40, 10, 5), (25, 75, 50, 8, 4), (10, 50, 30, 12, 6)]
        pct_lo, pct_hi, pct_mix, total, x = random.choice(options)
        # x liters of pct_hi, (total-x) liters of pct_lo mixed to get pct_mix
        y = total - x
        return Problem(
            id=self._make_id("word_problem", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.medium,
            question=(
                f"You need \\({total}\\) L of a \\({pct_mix}\\%\\) acid solution. "
                f"You have a \\({pct_lo}\\%\\) solution and a \\({pct_hi}\\%\\) solution. "
                f"How many liters of the \\({pct_hi}\\%\\) solution do you need?"
            ),
            correct_answer=str(x),
            worked_example=[
                f"Let \\(x\\) = liters of {pct_hi}% solution.",
                f"Then \\({total} - x\\) liters of {pct_lo}% solution.",
                f"Equation: \\({pct_hi}x + {pct_lo}({total}-x) = {pct_mix} \\cdot {total}\\).",
                f"\\({pct_hi}x + {pct_lo*total} - {pct_lo}x = {pct_mix*total}\\).",
                f"\\({pct_hi-pct_lo}x = {pct_mix*total - pct_lo*total}\\) → \\(x = {x}\\).",
            ],
            analogy_prompt="Like blending paint — mix two concentrations to reach a target percentage.",
            answer_format_hint="Enter a whole number (liters).",
            youtube_search_query="mixture problems algebra percent concentration two solutions equation",
            youtube_channels=["Khan Academy", "Organic Chemistry Tutor", "Mario's Math Tutoring"],
            llm_teach_prompt="I'm learning mixture problems in algebra — blending two solutions to hit a target concentration. Can you show me how to set up the equation and solve an example, then give me 2 practice problems?",
            web_search_query="mixture word problems algebra concentration percent examples",
            prereq_techniques=["linear_equations"],
        )

    def _wp_hard(self) -> Problem:
        """Markup/discount profit problem."""
        options = [(40, 15, 19), (25, 20, 0), (50, 20, 20), (30, 10, 17), (40, 25, 5)]
        cost, markup_pct, discount_pct, = random.choice(options)
        marked = cost * (100 + markup_pct) // 100
        selling = marked * (100 - discount_pct) // 100
        profit = selling - cost
        return Problem(
            id=self._make_id("word_problem", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.hard,
            question=(
                f"A store buys an item for \\${cost}. "
                f"It marks it up by \\({markup_pct}\\%\\), "
                f"then later discounts it by \\({discount_pct}\\%\\). "
                "What is the profit (or loss) per item in dollars?"
            ),
            correct_answer=str(profit),
            worked_example=[
                f"Marked price: \\({cost} \\times (1 + {markup_pct}/100) = {marked}\\).",
                f"Selling price: \\({marked} \\times (1 - {discount_pct}/100) = {selling}\\).",
                f"Profit: \\({selling} - {cost} = {profit}\\).",
            ],
            analogy_prompt="Like applying a coupon to a marked-up price — markup first, then discount.",
            answer_format_hint="Enter a whole number (may be 0 or negative for a loss).",
            youtube_search_query="markup discount profit loss percent word problems algebra",
            youtube_channels=["Khan Academy", "Organic Chemistry Tutor", "Eddie Woo"],
            llm_teach_prompt="I'm learning markup, discount, and profit problems in algebra. Can you explain how to calculate each in sequence (markup then discount), work through an example, and give me 2 practice problems?",
            web_search_query="markup discount profit algebra word problems examples percent",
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
                "Explain, in your own words, the steps to solve a two-step linear equation "
                "such as \\(3x + 5 = 14\\)."
            ),
            correct_answer=None,
            rubric=[
                "Mentions isolating the variable as the goal.",
                "Describes subtracting (or adding) a constant from both sides first.",
                "Describes dividing (or multiplying) both sides by the coefficient of x.",
            ],
            answer_format_hint="Write 2–4 sentences.",
            youtube_search_query="solving two step linear equations algebra explained for beginners",
            youtube_channels=["Khan Academy", "Eddie Woo", "Mario's Math Tutoring"],
            llm_teach_prompt="I'm going to explain how to solve a two-step linear equation like 3x+5=14. Can you listen to my explanation and tell me if I've covered: (1) what goal is, (2) subtracting first, (3) dividing last?",
            web_search_query="solving two step linear equations algebra steps explained",
        )

    def _eib_medium(self) -> Problem:
        return Problem(
            id=self._make_id("explain_it_back", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.explain_it_back,
            difficulty=Difficulty.medium,
            question=(
                "Explain how the substitution method works for solving a system of two "
                "linear equations. When would you prefer it over elimination?"
            ),
            correct_answer=None,
            rubric=[
                "Describes solving one equation for one variable.",
                "Describes substituting that expression into the other equation.",
                "Mentions a scenario where substitution is preferred (e.g., one equation already solved for a variable).",
            ],
            answer_format_hint="Write 3–5 sentences. Include when you'd use it.",
            youtube_search_query="substitution method systems of equations algebra when to use",
            youtube_channels=["Khan Academy", "Professor Leonard", "Wrath of Math"],
            llm_teach_prompt="I'm going to explain the substitution method for systems of equations. Can you listen and check that I've covered: (1) solving one equation for a variable, (2) substituting into the other, (3) when to prefer it over elimination?",
            web_search_query="substitution method systems equations algebra when to use examples",
        )

    def _eib_hard(self) -> Problem:
        return Problem(
            id=self._make_id("explain_it_back", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.explain_it_back,
            difficulty=Difficulty.hard,
            question=(
                "Explain the logic behind factoring a quadratic. "
                "Why does setting each factor to zero give the roots?"
            ),
            correct_answer=None,
            rubric=[
                "States the Zero Product Property: if \\(AB = 0\\) then \\(A = 0\\) or \\(B = 0\\).",
                "Connects factoring to finding values where the quadratic equals zero.",
                "Gives a concrete example (e.g. \\((x-2)(x+3) = 0\\) gives \\(x=2\\) or \\(x=-3\\)).",
            ],
            answer_format_hint="Write 4–6 sentences. Name the key property.",
            youtube_search_query="zero product property factoring quadratic roots explained algebra",
            youtube_channels=["blackpenredpen", "Khan Academy", "BriTheMathGuy"],
            llm_teach_prompt="I'm going to explain why factoring a quadratic and setting each factor to zero gives the roots. Can you check my explanation covers: (1) Zero Product Property, (2) connection to roots, (3) a concrete example?",
            web_search_query="zero product property factoring quadratics roots algebra explained",
            prereq_techniques=["factoring_quadratics"],
        )
