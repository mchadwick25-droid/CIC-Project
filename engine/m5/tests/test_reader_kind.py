"""The reader's tool schema names the kind of question asked."""
from types import SimpleNamespace

from engine.m5 import live_calls
from engine.m5.routing import QUESTION_KINDS, assemble_directive

KIND_LINES = (
    "who", "what_is", "what_did", "what_happened", "what_means", "why", "how", "did_it_happen", "other",
)


def test_the_reader_schema_requires_kind_and_lists_every_value():
    schema = live_calls._READER_TOOL["input_schema"]
    assert "kind" in schema["required"]
    assert schema["properties"]["kind"] == {"type": "string", "enum": list(KIND_LINES)}
    assert tuple(QUESTION_KINDS) == KIND_LINES


def test_the_reader_prompt_gives_one_line_of_guidance_per_value():
    section = live_calls.READER_SYSTEM_PROMPT.split("- kind:")[1].split("- clarity:")[0]
    for kind in KIND_LINES:
        assert f"{kind} (" in section


class _Client:
    def __init__(self, kind):
        self.kind = kind
        self.messages = SimpleNamespace(create=self._create)

    def _create(self, **kwargs):
        assert kwargs["tools"][0]["input_schema"]["properties"]["kind"]["enum"]
        value = {
            "asks": [{"order": 1, "text": "who was he"}], "register": "informational", "kind": self.kind,
            "clarity": "clear", "ambiguity_options": [], "out_of_scope": {"class": "none"}, "modern_terms": [],
        }
        block = SimpleNamespace(type="tool_use", name="submit_reader_output", input=value)
        return SimpleNamespace(content=[block], usage=None)


def test_a_fake_reader_returns_each_kind_and_it_reaches_the_directive():
    for kind in KIND_LINES:
        outcome = live_calls.call_reader(_Client(kind), "model", message="Who was he?")
        assert outcome.value["kind"] == kind
        assert assemble_directive(outcome.value).kind == kind


PRESENT_DAY_CLASSES = ("present_church", "modern_scholarship", "voice_historicity")


def test_the_reader_schema_lists_the_present_day_classes():
    enum = live_calls._READER_TOOL["input_schema"]["properties"]["out_of_scope"]["properties"]["class"]["enum"]
    assert enum == ["none", "system_nature", "later_age", "other_tradition", *PRESENT_DAY_CLASSES]


def test_the_reader_prompt_names_each_present_day_class_and_tells_historicity_from_system_nature():
    prompt = live_calls.READER_SYSTEM_PROMPT
    for cls in PRESENT_DAY_CLASSES:
        assert f'"{cls}"' in prompt
    assert "did you exist" in prompt and "what would a historian say about you" in prompt
    assert "are you an AI" in prompt and "how were you built" in prompt


def test_the_reader_returns_an_in_window_translation_for_present_day_questions_only():
    schema = live_calls._READER_TOOL["input_schema"]
    assert schema["properties"]["in_window_question"] == {"type": "string"}
    assert "in_window_question" not in schema["required"]
    section = live_calls.READER_SYSTEM_PROMPT.split("- in_window_question:")[1].split("- modern_terms:")[0]
    for cls in PRESENT_DAY_CLASSES:
        assert f'"{cls}"' in section
    assert "leave it out for every other class" in section
    _, tool = live_calls.reader_with_sub_questions("C1.S1 example")
    assert "in_window_question" in tool["input_schema"]["properties"]
