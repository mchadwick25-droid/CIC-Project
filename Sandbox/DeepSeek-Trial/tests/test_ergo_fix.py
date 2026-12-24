import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))

import ergo_fix  # noqa: E402
from engine.provider.bedrock_converse import ConverseMessage, ConverseTextBlock, ConverseUsage  # noqa: E402

HARD = ("Our understanding of the relationship between ecclesiastical authority and individual conscience, "
        "considered within the institutional circumstances of persecution and doctrinal disputation, "
        "necessarily incorporated considerable theological sophistication regarding obligations [[syr.source.a]].")
EASY = ("We met in homes. We sang at dawn. We read the letters aloud. We shared bread with the poor. "
        "We kept the fast on Wednesday and Friday. We prayed for those who hurt us [[syr.source.a]].")


class FakeStream:
    def __init__(self, text):
        self._text = text

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    @property
    def text_stream(self):
        yield self._text

    def get_final_message(self):
        return ConverseMessage(model="ergo", content=[ConverseTextBlock(self._text)], stop_reason="end_turn",
                               usage=ConverseUsage(10, 5, 0, 100))


class FakeClient:
    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = []
        self.messages = self

    def stream(self, **kwargs):
        self.calls.append(kwargs)
        return FakeStream(self.replies.pop(0))


def run(replies):
    client, log = FakeClient(replies), []
    kwargs = {"model": "ergo", "max_tokens": 8192, "messages": [{"role": "user", "content": "q"}],
              "system": [{"type": "text", "text": "shape", "cache_control": {"type": "ephemeral"}}]}
    with ergo_fix.RedraftStream(client, kwargs, log, lambda m, u: 0.01) as stream:
        text = "".join(stream.text_stream)
        final = stream.get_final_message()
    return client, log, text, final


def test_note_is_one_more_block_after_the_cached_ones():
    system = ergo_fix.with_note([{"type": "text", "text": "a", "cache_control": {"type": "ephemeral"}}])
    assert system[0]["cache_control"] == {"type": "ephemeral"}
    assert system[-1] == {"type": "text", "text": ergo_fix.ERGO_NOTE}


def test_grade_ignores_record_tags():
    assert ergo_fix.grade("We met in homes [[syr.source.a]].")["words"] == ergo_fix.grade("We met in homes.")["words"]


def test_a_passing_draft_is_sent_as_it_is():
    client, log, text, final = run([EASY])
    assert text == EASY and len(client.calls) == 1
    assert client.calls[0]["system"][-1]["text"] == ergo_fix.ERGO_NOTE
    assert [e["draft"] for e in log] == [1] and log[0]["grade"]["passed"]


def test_a_failing_draft_is_redrafted_once_with_the_draft_and_request():
    client, log, text, final = run([HARD, EASY])
    assert text == EASY and len(client.calls) == 2
    second = client.calls[1]["messages"]
    assert second[-2] == {"role": "assistant", "content": HARD}
    assert second[-1] == {"role": "user", "content": ergo_fix.REWRITE_REQUEST}
    assert [e["draft"] for e in log] == [1, 2] and not log[0]["grade"]["passed"]
    assert final.usage.input_tokens == 20 and final.usage.cache_read_input_tokens == 200


def test_an_empty_redraft_keeps_the_first_draft():
    client, log, text, final = run([HARD, ""])
    assert text == HARD and len(client.calls) == 2


def test_an_empty_first_draft_is_not_redrafted():
    client, log, text, final = run([""])
    assert text == "" and len(client.calls) == 1


def test_the_note_only_arm_sends_the_true_limits_note_and_never_redrafts():
    client, log = FakeClient([HARD]), []
    kwargs = {"model": "ergo", "max_tokens": 8192, "messages": [{"role": "user", "content": "q"}],
              "system": [{"type": "text", "text": "shape", "cache_control": {"type": "ephemeral"}}]}
    with ergo_fix.RedraftStream(client, kwargs, log, lambda m, u: 0.01, note_text=ergo_fix.ERGO_NOTE_TRUE_LIMITS, redraft=False) as stream:
        text = "".join(stream.text_stream)
    assert text == HARD and len(client.calls) == 1
    assert client.calls[0]["system"][-1]["text"] == ergo_fix.ERGO_NOTE_TRUE_LIMITS
    assert "A limit you state must be true" in ergo_fix.ERGO_NOTE_TRUE_LIMITS
    assert [e["draft"] for e in log] == [1] and not log[0]["grade"]["passed"]


def test_an_empty_draft_is_drawn_again_with_the_larger_budget():
    client, log = FakeClient(["", EASY]), []
    kwargs = {"model": "ergo", "max_tokens": 8192, "messages": [{"role": "user", "content": "q"}], "system": "s"}
    with ergo_fix.RedraftStream(client, kwargs, log, lambda m, u: 0.01, note_text=ergo_fix.DELIVERY_NOTE, redraft=False,
                                empty_retry_max_tokens=ergo_fix.EMPTY_RETRY_MAX_TOKENS) as stream:
        text = "".join(stream.text_stream)
    assert text == EASY and len(client.calls) == 2
    assert client.calls[1]["max_tokens"] == ergo_fix.EMPTY_RETRY_MAX_TOKENS
    assert "Every paragraph you write carries" in client.calls[0]["system"][-1]["text"]


def test_a_drawn_draft_is_not_drawn_again():
    client, log = FakeClient([HARD]), []
    kwargs = {"model": "ergo", "max_tokens": 8192, "messages": [{"role": "user", "content": "q"}], "system": "s"}
    with ergo_fix.RedraftStream(client, kwargs, log, lambda m, u: 0.01, redraft=False, empty_retry_max_tokens=16384) as stream:
        text = "".join(stream.text_stream)
    assert text == HARD and len(client.calls) == 1


def test_the_dense_note_extends_the_delivery_note():
    assert ergo_fix.DENSE_NOTE.startswith(ergo_fix.DELIVERY_NOTE)
    assert "150 to 220 words" in ergo_fix.DENSE_NOTE


def test_the_limits_note_models_no_limit_phrases_and_keeps_tagging():
    note = ergo_fix.LIMITS_NOTE
    for phrase in ("we did not write that down", "no letter of ours tells it", "Say a limit"):
        assert phrase not in note
    assert "not a silence of our writings" in note
    assert "[[...]] tag" in note
    assert note.startswith(ergo_fix.ERGO_NOTE.split("\n\n")[0])
