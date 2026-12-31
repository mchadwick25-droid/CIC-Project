from engine.m4 import admission_faults, grants


def test_a_faulting_provider_still_grants_the_free_allowance_and_is_counted(caplog):
    admission_faults.reset()

    def broken(_completed):
        raise RuntimeError("meter down")

    with caplog.at_level("ERROR", logger="cic.deeper"):
        assert grants.resolve(broken, completed=0, free_cap=4) == grants.free_grant(4)
    assert admission_faults.MARKER in caplog.text
    assert admission_faults.count_since(3600) == 1


def test_only_faults_inside_the_window_count():
    admission_faults.reset()
    admission_faults.record("a", now=1000.0)
    admission_faults.record("b", now=5000.0)
    assert admission_faults.count_since(3600, now=5100.0) == 1
    assert admission_faults.count_since(7200, now=5100.0) == 2
    admission_faults.reset()
