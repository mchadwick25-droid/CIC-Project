from dataclasses import asdict, dataclass, field


@dataclass(frozen=True)
class Neighbour:
    passage_id: str
    text: str


@dataclass(frozen=True)
class Hit:
    """One found passage. `text`, `before` and `after` are always source text; `found_by` names the searches that found it."""
    rank: int
    score: float
    passage_id: str
    file: str
    line_start: int
    line_end: int
    division: str
    division_title: str
    language: str
    author: str
    work: str
    date: str
    entries: tuple[str, ...]
    role: str
    citation: str
    text: str
    before: Neighbour | None = None
    after: Neighbour | None = None
    found_by: tuple[str, ...] = ()
    found_through_machine_translation: bool = False


@dataclass(frozen=True)
class SearchResult:
    query: str
    language: str
    hits: tuple[Hit, ...]
    confidence: str
    top_score: float | None
    leads: tuple[str, ...]
    milliseconds: float

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class BuildReport:
    added: list[str] = field(default_factory=list)
    changed: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)
    unchanged: int = 0
    rows_refreshed: list[str] = field(default_factory=list)
    passages: int = 0
    seconds: float = 0.0
