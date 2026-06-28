from __future__ import annotations
import uuid
from abc import ABC, abstractmethod
from ..models import Problem, Difficulty, ProblemType


class TopicGenerator(ABC):
    topic_id: str

    @abstractmethod
    def gen_multiple_choice(self, difficulty: Difficulty) -> Problem: ...

    @abstractmethod
    def gen_fill_blank(self, difficulty: Difficulty) -> Problem: ...

    @abstractmethod
    def gen_step_by_step(self, difficulty: Difficulty) -> Problem: ...

    @abstractmethod
    def gen_concept_check(self, difficulty: Difficulty) -> Problem: ...

    @abstractmethod
    def gen_word_problem(self, difficulty: Difficulty) -> Problem: ...

    @abstractmethod
    def gen_explain_it_back(self, difficulty: Difficulty) -> Problem: ...

    def generate(self, problem_type: ProblemType, difficulty: Difficulty) -> Problem:
        method_name = f"gen_{problem_type.value}"
        method = getattr(self, method_name)
        return method(difficulty)

    def _make_id(self, problem_type: str, difficulty: str) -> str:
        suffix = uuid.uuid4().hex[:8]
        return f"{self.topic_id}-{problem_type}-{difficulty}-{suffix}"
