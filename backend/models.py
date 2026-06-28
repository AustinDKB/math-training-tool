from __future__ import annotations
from enum import Enum
from pydantic import BaseModel, model_validator


class ProblemType(str, Enum):
    multiple_choice = "multiple_choice"
    fill_blank = "fill_blank"
    step_by_step = "step_by_step"
    concept_check = "concept_check"
    word_problem = "word_problem"
    explain_it_back = "explain_it_back"
    reverse = "reverse"


class Difficulty(str, Enum):
    easy = "easy"
    medium = "medium"
    hard = "hard"


class VisualConfig(BaseModel):
    renderer: str  # 'desmos' | 'threejs'
    equations: list[str] | None = None
    bounds: dict | None = None
    vectors: list[list[float]] | None = None
    labels: list[str] | None = None


class Problem(BaseModel):
    id: str
    topic_id: str
    problem_type: ProblemType
    difficulty: Difficulty
    question: str
    choices: list[str] | None = None
    correct_index: int | None = None
    correct_answer: str | None = None  # None only for EIB
    steps: list[str] | None = None
    step_answers: list[str] | None = None
    rubric: list[str] | None = None
    visual: VisualConfig | None = None
    worked_example: list[str] = []
    analogy_prompt: str = ""
    answer_format_hint: str = ""
    answer_label: str = ""  # e.g. "x" → renders "x = [input]" beside the answer box
    youtube_search_query: str = ""
    llm_teach_prompt: str = ""
    cheat_sheet_items: list[str] = []
    youtube_channels: list[str] = []
    web_search_query: str = ""
    prereq_techniques: list[str] = []

    @model_validator(mode="after")
    def validate_eib(self) -> "Problem":
        if self.problem_type == ProblemType.explain_it_back:
            assert self.correct_answer is None, "EIB must not set correct_answer"
            assert self.rubric, "EIB must set rubric[]"
        return self


class AnswerRequest(BaseModel):
    problem_id: str
    user_id: int = 1
    answer: str
    quality: int | None = None  # 0-5; if None, auto-computed from correctness
    time_taken_ms: int | None = None
    local_date: str | None = None  # YYYY-MM-DD from client timezone


class AnswerResponse(BaseModel):
    correct: bool
    correct_answer: str | None
    worked_example: list[str]
    quality: int
    new_interval: int
    new_ease_factor: float
    next_review: str


class GradeExplanationRequest(BaseModel):
    problem_id: str
    user_id: int = 1
    explanation: str
    time_taken_ms: int | None = None


class BugReportRequest(BaseModel):
    problem_id: str
    topic_id: str
    problem_type: str
    difficulty: str
    question_json: str
    user_answer: str | None = None
    correct_answer: str | None = None
    user_note: str | None = None
