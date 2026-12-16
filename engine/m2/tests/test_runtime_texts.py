from engine.m2 import runtime_texts


def _tree(tmp_path):
    texts = tmp_path / "cic" / "texts"
    texts.mkdir(parents=True)
    for name in ("a.txt", "b.xml", "unused.txt", "REGISTRY.yaml"):
        (texts / name).write_text(name, encoding="utf-8")
    world = tmp_path / "records" / "w"
    world.mkdir(parents=True)
    (world / "q.yaml").write_text("locus: cic/texts/a.txt, line 3\nedition: cic/texts/b.xml\nmissing: cic/texts/gone.txt\n", encoding="utf-8")
    return tmp_path


def test_only_cited_existing_files_and_the_registry_are_runtime_files(tmp_path):
    assert runtime_texts.runtime_files(_tree(tmp_path)) == ["REGISTRY.yaml", "a.txt", "b.xml"]


def test_copy_lands_them_under_cic_texts_and_leaves_the_rest(tmp_path):
    repo = _tree(tmp_path / "repo")
    out = tmp_path / "out"
    runtime_texts.copy_runtime_texts(out, repo)
    assert sorted(p.name for p in (out / "cic" / "texts").iterdir()) == ["REGISTRY.yaml", "a.txt", "b.xml"]
    assert (out / "cic" / "texts" / "a.txt").read_text(encoding="utf-8") == "a.txt"
