import uuid

from engine.m4.store import Store


def _store(tmp_path):
    return Store(tmp_path / "events.db")


def test_append_assigns_sequential_seq(tmp_path):
    store = _store(tmp_path)
    sid = str(uuid.uuid4())
    seq1 = store.append(session_id=sid, event_uuid=str(uuid.uuid4()), event_type="participant_message", payload={"text": "hi", "client_msg_id": "1"})
    seq2 = store.append(session_id=sid, event_uuid=str(uuid.uuid4()), event_type="participant_message", payload={"text": "again", "client_msg_id": "2"})
    assert (seq1, seq2) == (1, 2)


def test_append_is_idempotent_on_event_uuid(tmp_path):
    store = _store(tmp_path)
    sid = str(uuid.uuid4())
    eid = str(uuid.uuid4())
    seq1 = store.append(session_id=sid, event_uuid=eid, event_type="participant_message", payload={"text": "hi", "client_msg_id": "1"})
    seq2 = store.append(session_id=sid, event_uuid=eid, event_type="participant_message", payload={"text": "hi", "client_msg_id": "1"})
    assert seq1 == seq2 == 1
    assert len(store.read_events(sid)) == 1


def test_read_events_ordered(tmp_path):
    store = _store(tmp_path)
    sid = str(uuid.uuid4())
    for i in range(5):
        store.append(session_id=sid, event_uuid=str(uuid.uuid4()), event_type="participant_message", payload={"text": str(i), "client_msg_id": str(i)})
    events = store.read_events(sid)
    assert [e.seq for e in events] == [1, 2, 3, 4, 5]
    assert [e.payload["text"] for e in events] == ["0", "1", "2", "3", "4"]


def test_sessions_are_independent(tmp_path):
    store = _store(tmp_path)
    a, b = str(uuid.uuid4()), str(uuid.uuid4())
    store.append(session_id=a, event_uuid=str(uuid.uuid4()), event_type="participant_message", payload={"text": "a", "client_msg_id": "1"})
    assert store.read_events(b) == []


def test_gate_degraded_flags_since_returns_each_sessions_flags_in_order(tmp_path):
    from engine.m4.store import Store

    store = Store(tmp_path / "e.db")
    for sid, n, flag in (("a", 1, False), ("b", 1, True), ("a", 2, True), ("a", 3, True)):
        store.append(session_id=sid, event_uuid=f"{sid}{n}", event_type="gate_decision", payload={"degraded": flag})
    store.append(session_id="a", event_uuid="a-other", event_type="turn_selected", payload={"degraded": True})
    assert store.gate_degraded_flags_since("1970-01-01T00:00:00") == {"a": [False, True, True], "b": [True]}
    assert store.gate_degraded_flags_since("2999-01-01T00:00:00") == {}
