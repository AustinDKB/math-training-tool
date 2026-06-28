from __future__ import annotations
import random
from fractions import Fraction
from ..models import Problem, ProblemType, Difficulty
from .base import TopicGenerator


class C1Generator(TopicGenerator):
    topic_id = "C1"

    def gen_fill_blank(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._fill_blank_easy()
        if difficulty == Difficulty.medium:
            return self._fill_blank_medium()
        return self._fill_blank_hard()

    # ── Easy (5 variants — direct substitution only) ─────────────────────────

    def _fill_blank_easy(self) -> Problem:
        kind = random.choice([
            "linear_sub", "quadratic_sub", "cubic_sub",
            "constant", "rational_no_hole", "table_one_sided",
        ])

        if kind == "linear_sub":
            a = random.randint(-5, 6)
            b = random.randint(1, 6)
            c = random.randint(-8, 8)
            result = b * a + c
            c_s = f"+ {c}" if c >= 0 else f"- {abs(c)}"
            q = f"Evaluate \\(\\lim_{{x \\to {a}}} ({b}x {c_s})\\)."
            steps = [
                "Polynomial is continuous everywhere — substitute directly.",
                f"\\({b}({a}) {c_s} = {b*a} + ({c}) = {result}\\).",
            ]
            ans = str(result)

        elif kind == "quadratic_sub":
            a = random.randint(-4, 4)
            p = random.randint(1, 4)
            q_coef = random.randint(-5, 5)
            r = random.randint(-5, 5)
            result = p * a**2 + q_coef * a + r
            q_s = f"+ {q_coef}" if q_coef >= 0 else f"- {abs(q_coef)}"
            r_s = f"+ {r}" if r >= 0 else f"- {abs(r)}"
            q = f"Evaluate \\(\\lim_{{x \\to {a}}} ({p}x^2 {q_s}x {r_s})\\)."
            steps = [
                "Polynomials are continuous — substitute directly.",
                f"\\({p}({a})^2 + {q_coef}({a}) + {r} = {p*a**2} + {q_coef*a} + {r} = {result}\\).",
            ]
            ans = str(result)

        elif kind == "cubic_sub":
            a = random.randint(-3, 3)
            result = a ** 3
            q = f"Evaluate \\(\\lim_{{x \\to {a}}} x^3\\)."
            steps = [
                "Substitute directly: \\(x^3\\) is continuous.",
                f"\\(({a})^3 = {result}\\).",
            ]
            ans = str(result)

        elif kind == "constant":
            k = random.randint(-10, 10)
            a = random.randint(-5, 5)
            q = f"Evaluate \\(\\lim_{{x \\to {a}}} {k}\\)."
            steps = [
                "The limit of a constant is the constant itself.",
                f"\\(\\lim_{{x \\to {a}}} {k} = {k}\\).",
            ]
            ans = str(k)

        elif kind == "rational_no_hole":
            # (ax + b)/(cx + d) where cx_val + d ≠ 0
            a = random.randint(1, 4)
            b = random.randint(-5, 5)
            c = random.randint(1, 3)
            x_val = random.randint(-3, 3)
            d = random.randint(-5, 5)
            while c * x_val + d == 0:
                x_val = random.randint(-3, 3)
            numer = a * x_val + b
            denom = c * x_val + d
            result = Fraction(numer, denom)
            d_s = f"+ {d}" if d >= 0 else f"- {abs(d)}"
            b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            q = (
                f"Evaluate \\(\\lim_{{x \\to {x_val}}} "
                f"\\dfrac{{{a}x {b_s}}}{{{c}x {d_s}}}\\)."
            )
            steps = [
                f"The denominator at \\(x = {x_val}\\) is \\({c}({x_val}) + {d} = {denom} \\neq 0\\).",
                "Substitute directly.",
                f"\\(\\dfrac{{{a}({x_val}) {b_s}}}{{{c}({x_val}) {d_s}}} = \\dfrac{{{numer}}}{{{denom}}}\\).",
            ]
            ans = str(result)

        else:  # table_one_sided
            cases = [
                (2, 5, [("1.9", "4.8"), ("1.99", "4.98"), ("2.001", "5.001"), ("2.01", "5.02")]),
                (3, 7, [("2.9", "6.8"), ("2.99", "6.98"), ("3.001", "7.001"), ("3.01", "7.02")]),
                (1, 3, [("0.9", "2.8"), ("0.99", "2.98"), ("1.001", "3.001"), ("1.01", "3.02")]),
                (4, 6, [("3.9", "5.8"), ("3.99", "5.98"), ("4.001", "6.001"), ("4.01", "6.02")]),
            ]
            t_a, limit_val, rows = random.choice(cases)
            q = (
                f"A table of values shows \\(f(x)\\) near \\(x = {t_a}\\):\n\n"
                f"\\(x\\): \\({rows[0][0]},\\; {rows[1][0]},\\; {rows[2][0]},\\; {rows[3][0]}\\)\n\n"
                f"\\(f(x)\\): \\({rows[0][1]},\\; {rows[1][1]},\\; {rows[2][1]},\\; {rows[3][1]}\\)\n\n"
                f"Estimate \\(\\lim_{{x \\to {t_a}}} f(x)\\)."
            )
            steps = [
                f"From the left (\\(x < {t_a}\\)): \\(f(x)\\) approaches \\({limit_val}\\).",
                f"From the right (\\(x > {t_a}\\)): \\(f(x)\\) approaches \\({limit_val}\\).",
                f"Both sides agree: \\(\\lim_{{x \\to {t_a}}} f(x) = {limit_val}\\).",
            ]
            ans = str(limit_val)

        return Problem(
            id=self._make_id("fill_blank", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.easy,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like evaluating a machine at a specific input — plug in directly when the function is continuous.",
            answer_format_hint="Enter a number (whole number or fraction like 3/4).",
            youtube_search_query="evaluating limits by direct substitution calculus",
            youtube_channels=["Professor Leonard", "PatrickJMT", "Dr. Trefor Bazett"],
            llm_teach_prompt="I'm learning to evaluate limits in calculus. Can you teach me when direct substitution works to find a limit, why it works for continuous functions, and give me 3 practice problems from easy to harder?",
            web_search_query="limits direct substitution calculus examples site:khanacademy.org OR site:mathispower4u.com",
        )

    # ── Medium (5 variants — 0/0 forms requiring algebra) ───────────────────

    def _fill_blank_medium(self) -> Problem:
        kind = random.choice([
            "diff_squares", "quadratic_cancel", "rationalize",
            "cubic_diff", "linear_cancel",
        ])

        if kind == "diff_squares":
            # lim_{x→a} (x²-a²)/(x-a) = 2a
            a = random.randint(1, 6)
            a2 = a * a
            q = f"Evaluate \\(\\lim_{{x \\to {a}}} \\dfrac{{x^2 - {a2}}}{{x - {a}}}\\)."
            result = 2 * a
            steps = [
                f"Direct substitution gives \\(0/0\\) — indeterminate.",
                f"Factor numerator: \\(x^2 - {a2} = (x - {a})(x + {a})\\).",
                f"Cancel \\((x-{a})\\): limit becomes \\(\\lim_{{x \\to {a}}} (x + {a}) = {a} + {a} = {result}\\).",
            ]
            ans = str(result)
            hint = "Enter a whole number."
            prereqs = ["factoring_quadratics"]

        elif kind == "quadratic_cancel":
            # lim_{x→r} (x² + bx + c)/(x - r) where r is a root
            # (x-r)(x-s)/(x-r) = x - s, evaluated at x=r gives r - s
            r = random.randint(-5, 5)
            s = random.randint(-5, 5)
            while s == r:
                s = random.randint(-5, 5)
            b = -(r + s)
            c = r * s
            b_s = f"+ {b}" if b >= 0 else f"- {abs(b)}"
            c_s = f"+ {c}" if c >= 0 else f"- {abs(c)}"
            r_s = f"- {abs(r)}" if r >= 0 else f"+ {abs(r)}"
            q = (
                f"Evaluate \\(\\lim_{{x \\to {r}}} "
                f"\\dfrac{{x^2 {b_s}x {c_s}}}{{x {r_s}}}\\)."
            )
            result = r - s
            steps = [
                f"Factor numerator: \\((x - {r})(x - {s})\\).",
                f"Cancel \\((x - {r})\\): limit is \\(\\lim_{{x \\to {r}}} (x - {s}) = {r} - {s} = {result}\\).",
            ]
            ans = str(result)
            hint = "Enter a whole number."
            prereqs = ["factoring_quadratics"]

        elif kind == "rationalize":
            # lim_{x→0} (√(x + a²) - a)/x = 1/(2a)
            a = random.randint(1, 5)
            a2 = a * a
            q = (
                f"Evaluate \\(\\lim_{{x \\to 0}} "
                f"\\dfrac{{\\sqrt{{x + {a2}}} - {a}}}{{x}}\\)."
            )
            result = Fraction(1, 2 * a)
            steps = [
                "Direct substitution gives \\(0/0\\).",
                f"Multiply by conjugate \\(\\dfrac{{\\sqrt{{x+{a2}}}+{a}}}{{\\sqrt{{x+{a2}}}+{a}}}\\).",
                f"Numerator: \\((x + {a2}) - {a2} = x\\).",
                f"Cancel \\(x\\): \\(\\dfrac{{1}}{{\\sqrt{{x+{a2}}}+{a}}}\\).",
                f"Substitute \\(x=0\\): \\(\\dfrac{{1}}{{{a}+{a}}} = \\dfrac{{1}}{{{2*a}}}\\).",
            ]
            ans = str(result)
            hint = "Enter as a fraction (e.g. 1/6)."
            prereqs = []

        elif kind == "cubic_diff":
            # lim_{x→a} (x³-a³)/(x²-a²) = 3a/2
            a = random.randint(1, 4)
            a2, a3 = a * a, a * a * a
            result = Fraction(3 * a, 2)
            q = f"Evaluate \\(\\lim_{{x \\to {a}}} \\dfrac{{x^3 - {a3}}}{{x^2 - {a2}}}\\)."
            steps = [
                f"Factor numerator: \\((x-{a})(x^2+{a}x+{a2})\\).",
                f"Factor denominator: \\((x-{a})(x+{a})\\).",
                f"Cancel \\((x-{a})\\): \\(\\dfrac{{x^2+{a}x+{a2}}}{{x+{a}}}\\).",
                f"Substitute \\(x={a}\\): \\(\\dfrac{{{a2}+{a2}+{a2}}}{{{2*a}}} = \\dfrac{{{3*a2}}}{{{2*a}}} = \\dfrac{{{result.numerator}}}{{{result.denominator}}}\\).",
            ]
            ans = str(result)
            hint = "Enter as a fraction (e.g. 3/2) or whole number."
            prereqs = ["factoring_quadratics"]

        else:  # linear_cancel
            # lim_{x→a} (x² - (a+b)x + ab)/(x - a) = a - b = a - b
            # numerator = (x-a)(x-b), result = a - b
            a = random.randint(1, 5)
            b = random.randint(-4, 4)
            while b == a:
                b = random.randint(-4, 4)
            sum_ab = a + b
            prod_ab = a * b
            b_s = f"- {sum_ab}" if sum_ab >= 0 else f"+ {abs(sum_ab)}"
            p_s = f"+ {prod_ab}" if prod_ab >= 0 else f"- {abs(prod_ab)}"
            result = a - b
            q = (
                f"Evaluate \\(\\lim_{{x \\to {a}}} "
                f"\\dfrac{{x^2 {b_s}x {p_s}}}{{x - {a}}}\\)."
            )
            steps = [
                f"Factor numerator: \\((x - {a})(x - {b})\\).",
                f"Cancel \\((x-{a})\\): limit is \\(\\lim_{{x \\to {a}}} (x - {b}) = {a} - {b} = {result}\\).",
            ]
            ans = str(result)
            hint = "Enter a whole number."
            prereqs = ["factoring_quadratics"]

        return Problem(
            id=self._make_id("fill_blank", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.medium,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like simplifying before substituting — cancel the common factor to reveal the true limit.",
            answer_format_hint=hint,
            youtube_search_query="limits 0/0 indeterminate form factoring cancel calculus",
            youtube_channels=["blackpenredpen", "PatrickJMT", "Higher Mathematics", "Dr. Trefor Bazett"],
            llm_teach_prompt="I'm learning about limits that give 0/0 when you substitute directly. Can you teach me how to resolve these indeterminate forms using factoring, canceling, and conjugate multiplication? Give me 3 practice problems.",
            web_search_query="limits 0/0 indeterminate form factoring calculus examples",
            prereq_techniques=prereqs,
        )

    # ── Hard (5 variants) ────────────────────────────────────────────────────

    def _fill_blank_hard(self) -> Problem:
        kind = random.choice([
            "sin_over_x", "tan_over_x", "one_minus_cos",
            "infinity_ratio", "infinity_zero",
        ])

        if kind == "sin_over_x":
            k = random.randint(2, 7)
            q = f"Evaluate \\(\\lim_{{x \\to 0}} \\dfrac{{\\sin({k}x)}}{{x}}\\)."
            result = k
            steps = [
                "Direct substitution gives \\(0/0\\).",
                f"Multiply and divide by \\({k}\\): "
                f"\\(\\dfrac{{\\sin({k}x)}}{{x}} = {k} \\cdot \\dfrac{{\\sin({k}x)}}{{{k}x}}\\).",
                f"As \\(x \\to 0\\), \\({k}x \\to 0\\), so \\(\\dfrac{{\\sin({k}x)}}{{{k}x}} \\to 1\\).",
                f"Limit = \\({k} \\cdot 1 = {result}\\).",
            ]
            ans = str(result)
            hint = "Enter a whole number."
            yt_search = "standard trig limits sin x over x equals 1 calculus proof"
            channels = ["blackpenredpen", "Professor Leonard", "PatrickJMT"]
            llm_prompt = "I'm learning the standard trigonometric limit: lim(x→0) sin(x)/x = 1. Can you explain why this is true intuitively and algebraically, show me how to use it when k appears (like sin(kx)/x), and give me 3 practice problems?"
            web_search = "standard trig limits sin x over x calculus examples site:khanacademy.org OR site:math.stackexchange.com"
            prereqs: list[str] = []

        elif kind == "tan_over_x":
            k = random.randint(2, 6)
            q = f"Evaluate \\(\\lim_{{x \\to 0}} \\dfrac{{\\tan({k}x)}}{{x}}\\)."
            result = k
            steps = [
                f"Write \\(\\tan({k}x) = \\dfrac{{\\sin({k}x)}}{{\\cos({k}x)}}\\).",
                f"\\(\\dfrac{{\\tan({k}x)}}{{x}} = {k} \\cdot \\dfrac{{\\sin({k}x)}}{{{k}x}} \\cdot \\dfrac{{1}}{{\\cos({k}x)}}\\).",
                f"As \\(x \\to 0\\): \\(\\sin({k}x)/({k}x) \\to 1\\) and \\(\\cos({k}x) \\to 1\\).",
                f"Limit = \\({k} \\cdot 1 \\cdot 1 = {result}\\).",
            ]
            ans = str(result)
            hint = "Enter a whole number."
            yt_search = "limit of tan x over x as x approaches 0 calculus"
            channels = ["blackpenredpen", "Professor Leonard", "PatrickJMT"]
            llm_prompt = "I'm learning trig limits involving tan(x)/x as x→0. Can you teach me how to reduce tan(kx)/x to the standard sin(x)/x form, and give me 3 practice problems?"
            web_search = "limit tan x over x calculus standard trig limit examples"
            prereqs = []

        elif kind == "one_minus_cos":
            k = random.randint(2, 5)
            q = f"Evaluate \\(\\lim_{{x \\to 0}} \\dfrac{{1 - \\cos({k}x)}}{{x}}\\)."
            result = 0
            steps = [
                "Use the standard limit \\(\\lim_{{x \\to 0}} (1 - \\cos x)/x = 0\\).",
                f"Rewrite: \\({k} \\cdot \\dfrac{{1-\\cos({k}x)}}{{{k}x}}\\). As \\(x \\to 0\\), \\({k}x \\to 0\\).",
                f"\\(\\lim_{{u \\to 0}} (1-\\cos u)/u = 0\\), so limit = \\({k} \\cdot 0 = 0\\).",
            ]
            ans = "0"
            hint = "Enter a whole number."
            yt_search = "limit 1 minus cos x over x equals 0 calculus standard limit"
            channels = ["blackpenredpen", "Professor Leonard", "PatrickJMT"]
            llm_prompt = "I'm learning the standard trig limit: lim(x→0) (1-cos x)/x = 0. Can you explain why this equals 0, how to apply it when k appears, and give me 3 practice problems?"
            web_search = "limit (1-cos x)/x as x approaches 0 standard trig limit calculus"
            prereqs = []

        elif kind == "infinity_ratio":
            # lim_{x→∞} (ax² + bx)/(cx² + d) = a/c
            a = random.randint(1, 5)
            c = random.randint(1, 5)
            while a == c:
                c = random.randint(1, 5)
            b = random.randint(-4, 4)
            d = random.randint(1, 8)
            result = Fraction(a, c)
            b_s = f"+ {b}x" if b >= 0 else f"- {abs(b)}x"
            q = (
                f"Evaluate \\(\\lim_{{x \\to \\infty}} "
                f"\\dfrac{{{a}x^2 {b_s}}}{{{c}x^2 + {d}}}\\)."
            )
            steps = [
                "Divide numerator and denominator by \\(x^2\\).",
                f"\\(\\dfrac{{{a} + {b}/x}}{{{c} + {d}/x^2}}\\).",
                f"As \\(x \\to \\infty\\), \\({b}/x \\to 0\\) and \\({d}/x^2 \\to 0\\).",
                f"Limit = \\(\\dfrac{{{a}}}{{{c}}}\\).",
            ]
            ans = str(result)
            hint = "Enter as a fraction (e.g. 3/5) or whole number if it simplifies."
            yt_search = "limits at infinity leading coefficient dominant term calculus rational function"
            channels = ["Professor Leonard", "Organic Chemistry Tutor", "Higher Mathematics"]
            llm_prompt = "I'm learning to evaluate limits as x approaches infinity for rational functions. Can you teach me the dominant-term technique (divide by highest power), when the limit is 0 vs finite vs infinite, and give me 3 practice problems?"
            web_search = "limits at infinity rational functions calculus examples dominant term"
            prereqs = []

        else:  # infinity_zero
            n = random.randint(1, 3)
            k = random.randint(1, 8)
            q = f"Evaluate \\(\\lim_{{x \\to \\infty}} \\dfrac{{{k}}}{{x^{{{n}}}}}\\)."
            steps = [
                f"As \\(x \\to \\infty\\), \\(x^{{{n}}} \\to \\infty\\).",
                f"So \\({k}/x^{{{n}}} \\to 0\\).",
            ]
            ans = "0"
            hint = "Enter a whole number."
            yt_search = "limits at infinity calculus constant over polynomial approaches zero"
            channels = ["Professor Leonard", "Organic Chemistry Tutor", "Dr. Trefor Bazett"]
            llm_prompt = "I'm learning limits as x→∞. Can you teach me why constant/polynomial → 0, how to think about it intuitively, and give me examples of limits that equal 0, a finite number, and infinity?"
            web_search = "limits at infinity examples calculus site:khanacademy.org OR site:mathispower4u.com"
            prereqs = []

        return Problem(
            id=self._make_id("fill_blank", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.fill_blank,
            difficulty=Difficulty.hard,
            question=q,
            correct_answer=ans,
            worked_example=steps,
            analogy_prompt="Like using a known conversion rate — standard limit identities like sin(x)/x → 1 are your tools.",
            answer_format_hint=hint,
            youtube_search_query=yt_search,
            youtube_channels=channels,
            llm_teach_prompt=llm_prompt,
            web_search_query=web_search,
            prereq_techniques=prereqs,
        )

    # ── Multiple Choice ──────────────────────────────────────────────────────

    def gen_multiple_choice(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            kind = random.choice(["linear", "quadratic", "constant"])
            if kind == "linear":
                a = random.randint(-4, 5)
                b = random.randint(1, 5)
                c = random.randint(-6, 6)
                result = b * a + c
                c_s = f"+ {c}" if c >= 0 else f"- {abs(c)}"
                q = f"What is \\(\\lim_{{x \\to {a}}} ({b}x {c_s})\\)?"
                correct = str(result)
                choices = [correct, str(result + 1), str(result - 1), str(b * a)]
            elif kind == "quadratic":
                a = random.randint(-3, 3)
                result = a * a - 2 * a + 1  # (a-1)²
                q = f"What is \\(\\lim_{{x \\to {a}}} (x^2 - 2x + 1)\\)?"
                correct = str(result)
                choices = [correct, str(result + 2), str(a * a), str(result - 1)]
            else:
                k = random.randint(-8, 8)
                a = random.randint(-4, 4)
                q = f"What is \\(\\lim_{{x \\to {a}}} {k}\\)?"
                correct = str(k)
                choices = [correct, str(k + 1), str(a), str(0)]
            worked = [f"Substitute directly: \\({correct}\\)."]
            mc_yt = "evaluating limits by direct substitution calculus"
            mc_channels = ["Professor Leonard", "PatrickJMT", "Dr. Trefor Bazett"]
            mc_llm = "I'm learning to evaluate limits using direct substitution. Can you teach me when this works and why, and give me 3 practice problems?"
            mc_web = "limits direct substitution calculus examples"
            mc_prereqs: list[str] = []

        elif difficulty == Difficulty.medium:
            a = random.randint(1, 5)
            a2 = a * a
            result = 2 * a
            q = f"What is \\(\\lim_{{x \\to {a}}} \\dfrac{{x^2 - {a2}}}{{x - {a}}}\\)?"
            correct = str(result)
            choices = [correct, str(a), str(a2), str(result + 1)]
            worked = [
                f"Factor: \\((x-{a})(x+{a})/(x-{a}) = x+{a}\\).",
                f"Substitute \\(x={a}\\): \\({result}\\).",
            ]
            mc_yt = "limits 0/0 indeterminate form factoring cancel calculus"
            mc_channels = ["blackpenredpen", "PatrickJMT", "Higher Mathematics"]
            mc_llm = "I'm learning about limits that give 0/0 when substituting. Can you teach me how to factor and cancel to find the real limit? Give me 3 practice problems."
            mc_web = "limits by factoring 0/0 indeterminate calculus examples"
            mc_prereqs = ["factoring_quadratics"]

        else:  # hard
            k = random.randint(2, 5)
            q = f"What is \\(\\lim_{{x \\to 0}} \\dfrac{{\\sin({k}x)}}{{x}}\\)?"
            correct = str(k)
            choices = [correct, str(k - 1), str(0), str(1)]
            worked = [f"Use \\(\\sin(kx)/x = k \\cdot \\sin(kx)/(kx) \\to k\\). Answer: \\({k}\\)."]
            mc_yt = "standard trig limits sin x over x equals 1 calculus"
            mc_channels = ["blackpenredpen", "Professor Leonard", "PatrickJMT"]
            mc_llm = "I'm learning the standard trig limit lim(sin x)/x = 1 as x→0. Can you explain why it's true and how to apply it? Give me 3 practice problems."
            mc_web = "standard trig limits sin x over x calculus examples"
            mc_prereqs = []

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
            analogy_prompt="Like estimating where a road is heading — the limit is the destination trend, not necessarily where you are.",
            answer_format_hint="Select the value of the limit.",
            youtube_search_query=mc_yt,
            youtube_channels=mc_channels,
            llm_teach_prompt=mc_llm,
            web_search_query=mc_web,
            prereq_techniques=mc_prereqs,
        )

    # ── Step-by-Step ─────────────────────────────────────────────────────────

    def gen_step_by_step(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._sbs_easy()
        if difficulty == Difficulty.medium:
            return self._sbs_medium()
        return self._sbs_hard()

    def _sbs_easy(self) -> Problem:
        """lim_{x→a} (x²-a²)/(x-a) via difference-of-squares factoring — 4 steps."""
        a = random.randint(1, 6)
        a2 = a * a
        result = 2 * a
        return Problem(
            id=self._make_id("step_by_step", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.easy,
            question=(
                f"Evaluate \\(\\lim_{{x \\to {a}}} \\dfrac{{x^2 - {a2}}}{{x - {a}}}\\) step by step."
            ),
            steps=[
                f"Substitute \\(x = {a}\\) into the numerator \\(x^2 - {a2}\\). What value do you get?",
                f"Substitute \\(x = {a}\\) into the denominator \\(x - {a}\\). What value do you get?",
                f"Factor: \\(x^2 - {a2} = (x - {a})(x + {a})\\). After cancelling \\((x - {a})\\), "
                f"the constant \\(a\\) in the remaining factor \\((x + {{a}})\\) is? (Enter just the number.)",
                f"Substitute \\(x = {a}\\) into \\((x + {a})\\). What is the limit?",
            ],
            step_answers=["0", "0", str(a), str(result)],
            correct_answer=str(result),
            worked_example=[
                f"Direct sub: \\(({a}^2 - {a2})/({a}-{a}) = 0/0\\) — indeterminate.",
                f"Factor: \\(x^2 - {a2} = (x-{a})(x+{a})\\).",
                f"Cancel \\((x-{a})\\): limit = \\(\\lim_{{x \\to {a}}} (x+{a})\\).",
                f"Substitute: \\({a} + {a} = {result}\\).",
            ],
            analogy_prompt="Like removing a wall to see the room beyond — cancel the common factor to reveal the limit.",
            answer_format_hint="Enter a whole number at each step.",
            youtube_search_query="limits by factoring difference of squares cancel calculus step by step",
            youtube_channels=["blackpenredpen", "PatrickJMT", "Higher Mathematics"],
            llm_teach_prompt="I'm learning to evaluate limits by factoring out a common term. Can you walk me through solving (x²-a²)/(x-a) step by step, then give me 2 more similar problems?",
            web_search_query="limits factoring difference of squares calculus worked example",
            prereq_techniques=["factoring_quadratics"],
        )

    def _sbs_medium(self) -> Problem:
        """lim_{x→∞} (ax²+bx)/(cx²+d) — leading coefficient ratio, 3 steps."""
        a = random.randint(1, 5)
        c = random.randint(1, 5)
        while a == c:
            c = random.randint(1, 5)
        b = random.randint(-4, 4)
        d = random.randint(1, 8)
        result = Fraction(a, c)
        b_s = f"+ {b}x" if b >= 0 else f"- {abs(b)}x"
        return Problem(
            id=self._make_id("step_by_step", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.medium,
            question=(
                f"Evaluate \\(\\lim_{{x \\to \\infty}} "
                f"\\dfrac{{{a}x^2 {b_s}}}{{{c}x^2 + {d}}}\\) step by step."
            ),
            steps=[
                f"What is the leading coefficient of the numerator \\({a}x^2 {b_s}\\)? (Enter a whole number.)",
                "Divide numerator and denominator by \\(x^2\\). "
                "What does the expression become as \\(x \\to \\infty\\)? "
                "Enter the leading coefficient of the numerator.",
                "Enter the limit as a simplified fraction or whole number.",
            ],
            step_answers=[str(a), str(a), str(result)],
            correct_answer=str(result),
            worked_example=[
                "Both numerator and denominator have degree 2.",
                f"Divide by \\(x^2\\): \\(\\dfrac{{{a}+{b}/x}}{{{c}+{d}/x^2}} \\to \\dfrac{{{a}}}{{{c}}}\\) as \\(x\\to\\infty\\).",
                f"Limit = \\(\\dfrac{{{a}}}{{{c}}} = {result}\\).",
            ],
            analogy_prompt="Like ignoring fine print that vanishes at scale — lower-order terms shrink to zero as x → ∞.",
            answer_format_hint="Step 3: enter as fraction (e.g. 3/5) or whole number.",
            youtube_search_query="limits at infinity rational functions divide by highest power calculus",
            youtube_channels=["Professor Leonard", "Organic Chemistry Tutor", "Higher Mathematics"],
            llm_teach_prompt="I'm learning limits at infinity for rational functions. Can you teach me the step-by-step divide-by-highest-power technique and give me 3 practice problems?",
            web_search_query="limits at infinity rational functions dominant term calculus examples",
        )

    def _sbs_hard(self) -> Problem:
        """L'Hôpital on (x³-k³)/(x²-k²), hardcoded k=2 → 3, k=3 → 9/2."""
        k, result_str = random.choice([(2, "3"), (3, "9/2"), (4, "6"), (5, "15/2")])
        k2 = k * k
        k3 = k * k * k
        result = Fraction(3 * k, 2)
        return Problem(
            id=self._make_id("step_by_step", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.step_by_step,
            difficulty=Difficulty.hard,
            question=(
                f"Evaluate \\(\\lim_{{x \\to {k}}} \\dfrac{{x^3 - {k3}}}{{x^2 - {k2}}}\\) "
                "using L'Hôpital's rule (or factoring)."
            ),
            steps=[
                "Confirm the indeterminate form: what does direct substitution give? Enter 0/0.",
                "Apply L'Hôpital's rule: differentiate numerator and denominator separately. "
                "What is the derivative of the numerator \\(x^3 - k^3\\)?",
                "What is the derivative of the denominator \\(x^2 - k^2\\)?",
                f"Substitute \\(x = {k}\\) into \\(3x^2 / (2x)\\). What is the limit?",
            ],
            step_answers=["0/0", "3x^2", "2x", result_str],
            correct_answer=result_str,
            worked_example=[
                f"Direct sub: \\(({k3}-{k3})/({k2}-{k2}) = 0/0\\).",
                f"L'Hôpital: \\(d/dx(x^3-{k3}) = 3x^2\\), \\(d/dx(x^2-{k2}) = 2x\\).",
                f"New limit: \\(\\lim_{{x\\to{k}}} 3x^2/(2x) = 3x/2\\).",
                f"Substitute: \\(3({k})/2 = {result}\\).",
            ],
            analogy_prompt="Like checking a patient's rate of improvement — L'Hôpital looks at rates of change when both sides hit zero.",
            answer_format_hint="Steps 2–3: enter derivative expressions. Step 4: fraction or integer.",
            youtube_search_query="L'Hopital's rule 0/0 indeterminate form calculus worked examples",
            youtube_channels=["Professor Leonard", "3Blue1Brown", "Dr. Trefor Bazett", "blackpenredpen"],
            llm_teach_prompt="I'm learning L'Hôpital's Rule for evaluating 0/0 and ∞/∞ limits. Can you teach me the rule, the conditions required to apply it, and give me 3 practice problems from easy to hard?",
            web_search_query="L'Hopital's rule calculus examples conditions 0/0 indeterminate form",
        )

    # ── Concept Check ────────────────────────────────────────────────────────

    def gen_concept_check(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._cc_easy()
        if difficulty == Difficulty.medium:
            return self._cc_medium()
        return self._cc_hard()

    def _cc_easy(self) -> Problem:
        choices = [
            "The value the function approaches as \\(x\\) gets close to \\(a\\).",
            "The value of the function at \\(x = a\\).",
            "The slope of the function at \\(x = a\\).",
            "The area under the function near \\(x = a\\).",
        ]
        return Problem(
            id=self._make_id("concept_check", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.easy,
            question="What does \\(\\lim_{x \\to a} f(x) = L\\) mean?",
            choices=choices,
            correct_index=0,
            correct_answer=choices[0],
            worked_example=[
                "A limit describes the behavior of \\(f(x)\\) as \\(x\\) approaches \\(a\\) — not necessarily the value at \\(a\\).",
                "The function doesn't even need to be defined at \\(x = a\\) for the limit to exist.",
                "Example: \\(\\lim_{x\\to 2}(x^2-4)/(x-2) = 4\\), yet the function is undefined at \\(x=2\\).",
            ],
            analogy_prompt="Like predicting a car's destination from its path — the limit is where it's heading, even if blocked there.",
            answer_format_hint="Select the best description.",
            youtube_search_query="what is a limit calculus intuition introduction",
            youtube_channels=["3Blue1Brown", "Professor Leonard", "Khan Academy"],
            llm_teach_prompt="I'm just starting limits in calculus. Can you explain intuitively what a limit means, what lim f(x) as x→a represents, and how it differs from just plugging in x=a? Use an example with a hole in the graph.",
            web_search_query="what is a limit calculus definition intuition explained",
        )

    def _cc_medium(self) -> Problem:
        choices = [
            "Both the left-hand and right-hand limits exist and are equal.",
            "The function is defined at \\(x = a\\).",
            "The function is continuous at \\(x = a\\).",
            "The left-hand limit is larger than the right-hand limit.",
        ]
        return Problem(
            id=self._make_id("concept_check", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.medium,
            question=(
                "For a two-sided limit \\(\\lim_{x \\to a} f(x)\\) to exist, "
                "which condition is required?"
            ),
            choices=choices,
            correct_index=0,
            correct_answer=choices[0],
            worked_example=[
                "The two-sided limit exists when \\(\\lim_{x\\to a^-} f(x) = \\lim_{x\\to a^+} f(x)\\).",
                "The function need not be defined at \\(a\\), and need not be continuous.",
                "If the one-sided limits differ, the two-sided limit does not exist (DNE).",
            ],
            analogy_prompt="Like two hikers approaching camp from opposite sides — the limit exists only when both converge to the same point.",
            answer_format_hint="Select the correct necessary condition.",
            youtube_search_query="one sided limits left right limit calculus when limit does not exist",
            youtube_channels=["PatrickJMT", "Khan Academy", "Dr. Trefor Bazett"],
            llm_teach_prompt="I'm learning about one-sided limits and when two-sided limits exist. Can you explain the condition for a two-sided limit to exist, give an example where it doesn't exist (DNE), and quiz me with 2 practice problems?",
            web_search_query="two-sided limits one-sided limits calculus condition DNE examples",
        )

    def _cc_hard(self) -> Problem:
        choices = [
            "The function must be continuous on an interval containing \\(a\\), except possibly at \\(a\\).",
            "The function must be differentiable at \\(a\\).",
            "The limit must equal zero.",
            "The indeterminate form must be \\(0/0\\) (not \\(\\infty/\\infty\\)).",
        ]
        return Problem(
            id=self._make_id("concept_check", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.concept_check,
            difficulty=Difficulty.hard,
            question=(
                "Which condition is required to apply L'Hôpital's rule to "
                "\\(\\lim_{x \\to a} f(x)/g(x)\\)?"
            ),
            choices=choices,
            correct_index=0,
            correct_answer=choices[0],
            worked_example=[
                "L'Hôpital requires an indeterminate form (\\(0/0\\) or \\(\\pm\\infty/\\infty\\)).",
                "Both \\(f\\) and \\(g\\) must be differentiable near \\(a\\) (except possibly at \\(a\\)).",
                "\\(g'(x) \\neq 0\\) near \\(a\\).",
                "The rule applies to \\(0/0\\) AND \\(\\infty/\\infty\\) forms.",
            ],
            analogy_prompt="Like a ladder needing the right angle — L'Hôpital requires differentiability near the point to apply.",
            answer_format_hint="Select the correct precondition.",
            youtube_search_query="L'Hopital's rule conditions when to apply calculus indeterminate forms",
            youtube_channels=["Professor Leonard", "blackpenredpen", "Dr. Trefor Bazett"],
            llm_teach_prompt="I'm learning when L'Hôpital's Rule applies. Can you explain the required conditions (indeterminate form, differentiability), show me cases where it does and doesn't apply, and give me 2 conceptual questions?",
            web_search_query="L'Hopital's rule conditions requirements calculus when to use",
        )

    # ── Word Problem ─────────────────────────────────────────────────────────

    def gen_word_problem(self, difficulty: Difficulty) -> Problem:
        if difficulty == Difficulty.easy:
            return self._wp_easy()
        if difficulty == Difficulty.medium:
            return self._wp_medium()
        return self._wp_hard()

    def _wp_easy(self) -> Problem:
        """Average velocity → instantaneous velocity: s(t)=at²+bt, find s'(1)=2a+b."""
        a = random.randint(1, 5)
        b = random.randint(-4, 6)
        inst = 2 * a + b
        b_s = f"+ {b}t" if b >= 0 else f"- {abs(b)}t"
        return Problem(
            id=self._make_id("word_problem", "easy"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.easy,
            question=(
                f"A ball's position is \\(s(t) = {a}t^2 {b_s}\\) meters. "
                f"Use a limit to find the instantaneous velocity at \\(t = 1\\)."
            ),
            correct_answer=str(inst),
            worked_example=[
                "Instantaneous velocity = \\(\\lim_{h\\to 0} [s(1+h) - s(1)]/h\\).",
                f"\\(s(1) = {a}(1)^2 {b_s.replace('t','(1)')} = {a+b}\\).",
                f"\\(s(1+h) = {a}(1+h)^2 {b_s.replace('t','(1+h)')}\\).",
                f"Expand, subtract \\(s(1)\\), divide by \\(h\\), let \\(h\\to 0\\): \\({inst}\\) m/s.",
            ],
            analogy_prompt="Like measuring speed at a single instant — the limit of average velocity over a shrinking interval.",
            answer_format_hint="Enter a whole number (m/s).",
            youtube_search_query="instantaneous velocity limit definition calculus rate of change",
            youtube_channels=["Professor Leonard", "Khan Academy", "PatrickJMT"],
            llm_teach_prompt="I'm learning how limits connect to instantaneous velocity. Can you show me how lim[s(t+h)-s(t)]/h as h→0 gives instantaneous velocity, work through a quadratic example, and give me 1 practice problem?",
            web_search_query="instantaneous velocity limit definition calculus example",
        )

    def _wp_medium(self) -> Problem:
        """Concentration C(t)=k/(t+1), lim_{t→∞}=0."""
        k = random.randint(2, 12)
        return Problem(
            id=self._make_id("word_problem", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.medium,
            question=(
                f"A drug's concentration (mg/L) in the bloodstream is "
                f"\\(C(t) = \\dfrac{{{k}}}{{t + 1}}\\), where \\(t\\) is hours after dose. "
                "What concentration does the body approach as \\(t \\to \\infty\\)?"
            ),
            correct_answer="0",
            worked_example=[
                f"As \\(t \\to \\infty\\), the denominator \\(t + 1 \\to \\infty\\).",
                f"So \\(C(t) = {k}/(t+1) \\to 0\\).",
                "The concentration approaches 0 mg/L — the drug is fully eliminated.",
            ],
            analogy_prompt="Like a slowly draining pool — the concentration approaches zero as time grows without bound.",
            answer_format_hint="Enter 0.",
            youtube_search_query="limits at infinity real world application calculus drug concentration",
            youtube_channels=["Professor Leonard", "Organic Chemistry Tutor", "Khan Academy"],
            llm_teach_prompt="I'm learning limits at infinity in real-world context. Can you explain why k/(t+1)→0 as t→∞ intuitively and mathematically, and give me 2 similar applied problems?",
            web_search_query="limits at infinity applications calculus examples",
        )

    def _wp_hard(self) -> Problem:
        """Population P(t)=at/(t+b), carrying capacity = a."""
        a = random.choice([200, 500, 800, 1000, 1500])
        b = random.randint(2, 20)
        return Problem(
            id=self._make_id("word_problem", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.word_problem,
            difficulty=Difficulty.hard,
            question=(
                f"A population model is \\(P(t) = \\dfrac{{{a}t}}{{t + {b}}}\\), "
                f"where \\(t\\) is years. "
                "What is the carrying capacity (limiting population as \\(t \\to \\infty\\))?"
            ),
            correct_answer=str(a),
            worked_example=[
                f"Divide numerator and denominator by \\(t\\): \\(P(t) = \\dfrac{{{a}}}{{1 + {b}/t}}\\).",
                f"As \\(t \\to \\infty\\), \\({b}/t \\to 0\\).",
                f"\\(P \\to \\dfrac{{{a}}}{{1 + 0}} = {a}\\).",
            ],
            analogy_prompt="Like a species finding its ecological ceiling — the population limit is the carrying capacity.",
            answer_format_hint="Enter a whole number.",
            youtube_search_query="carrying capacity population limit calculus at infinity logistic model",
            youtube_channels=["Professor Leonard", "Organic Chemistry Tutor", "Dr. Trefor Bazett"],
            llm_teach_prompt="I'm learning about limits at infinity in population models. Can you explain what a carrying capacity means in terms of a limit, solve a logistic-style problem, and give me 1 practice problem?",
            web_search_query="population carrying capacity limit at infinity calculus example",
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
                "Explain the difference between the limit of \\(f(x)\\) as \\(x \\to a\\) "
                "and the value \\(f(a)\\). Can they differ? Give an example."
            ),
            correct_answer=None,
            rubric=[
                "Distinguishes the limit (behavior approaching \\(a\\)) from \\(f(a)\\) (value at \\(a\\)).",
                "Notes that the limit can exist even if \\(f(a)\\) is undefined.",
                "Provides a concrete example (e.g. a removable hole).",
            ],
            answer_format_hint="Write 3–5 sentences. Include an example.",
            youtube_search_query="limits vs function value continuity calculus explained",
            youtube_channels=["3Blue1Brown", "Professor Leonard", "Khan Academy"],
            llm_teach_prompt="I want to explain the difference between lim f(x) as x→a and the actual value f(a). Can you confirm whether my explanation is correct? I'll write it, then you give feedback.",
            web_search_query="limit vs function value at a point calculus difference explained",
        )

    def _eib_medium(self) -> Problem:
        return Problem(
            id=self._make_id("explain_it_back", "medium"),
            topic_id=self.topic_id,
            problem_type=ProblemType.explain_it_back,
            difficulty=Difficulty.medium,
            question=(
                "When you encounter \\(0/0\\) after direct substitution, "
                "what does that tell you? What are your options?"
            ),
            correct_answer=None,
            rubric=[
                "Identifies \\(0/0\\) as an indeterminate form — not a final answer.",
                "Mentions at least one technique: factoring/cancelling, conjugate multiplication, or L'Hôpital's rule.",
                "Notes that the limit may still exist and be a finite number.",
            ],
            answer_format_hint="Write 3–5 sentences. Name at least one technique.",
            youtube_search_query="indeterminate form 0/0 limit techniques factoring L'Hopital calculus",
            youtube_channels=["blackpenredpen", "Professor Leonard", "PatrickJMT"],
            llm_teach_prompt="I'm writing an explanation of what 0/0 means when evaluating a limit and what to do about it. Can you listen to my explanation and tell me if I've covered: (1) why 0/0 is indeterminate, (2) factoring, (3) L'Hôpital?",
            web_search_query="indeterminate forms 0/0 calculus techniques explained",
        )

    def _eib_hard(self) -> Problem:
        return Problem(
            id=self._make_id("explain_it_back", "hard"),
            topic_id=self.topic_id,
            problem_type=ProblemType.explain_it_back,
            difficulty=Difficulty.hard,
            question=(
                "Explain the Squeeze Theorem. "
                "Describe when you would use it and give a sketch of how the proof works."
            ),
            correct_answer=None,
            rubric=[
                "States the theorem: if \\(g(x) \\le f(x) \\le h(x)\\) near \\(a\\) and "
                "both \\(g\\) and \\(h\\) have limit \\(L\\), then \\(f\\) does too.",
                "Identifies a canonical use case (e.g. \\(x \\sin(1/x)\\) or \\(\\sin(x)/x\\)).",
                "Describes the intuition: \\(f\\) is 'squeezed' to \\(L\\) by its bounds.",
            ],
            answer_format_hint="Write 4–6 sentences. State the theorem precisely.",
            youtube_search_query="squeeze theorem calculus proof example sin x over x",
            youtube_channels=["3Blue1Brown", "Professor Leonard", "Dr. Trefor Bazett"],
            llm_teach_prompt="I'm learning the Squeeze Theorem. Can you state it precisely, explain the intuition with a diagram in words, show me how it proves lim(sin x)/x=1, and ask me to restate it in my own words?",
            web_search_query="squeeze theorem calculus proof example sin x over x site:math.stackexchange.com OR site:khanacademy.org",
        )
