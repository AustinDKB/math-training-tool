from __future__ import annotations
from ..models import Problem, ProblemType, Difficulty
from .base import TopicGenerator
from .p1_arithmetic import P1Generator
from .p2_algebra import P2Generator
from .c1_limits import C1Generator

GENERATORS: dict[str, TopicGenerator] = {
    "P1": P1Generator(),
    "P2": P2Generator(),
    "C1": C1Generator(),
}


def get_problem(topic_id: str, problem_type: ProblemType, difficulty: Difficulty) -> Problem:
    generator = GENERATORS.get(topic_id)
    if generator is None:
        raise ValueError(f"Unknown topic: {topic_id!r}")
    return generator.generate(problem_type, difficulty)
