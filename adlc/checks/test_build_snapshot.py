"""Tests for build_snapshot.py. Run: python3 test_build_snapshot.py (or pytest -q)."""
import contextlib
import io
import os
import pathlib
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build_snapshot  # noqa: E402

STORY = "US-901"


def _git(repo, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@t")
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env=env)


def _write(repo, rel, text):
    p = pathlib.Path(repo) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    future = time.time() + 5  # later than any snapshot taken in this test, whatever the clock grain
    os.utime(p, (future, future))


def _repo(files):
    repo = pathlib.Path(tempfile.mkdtemp())
    _git(repo, "init", "-q")
    for rel, text in files.items():
        _write(repo, rel, text)
        past = time.time() - 60
        os.utime(repo / rel, (past, past))
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    return repo


def _run(repo, command, *extra):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = build_snapshot.main([command, "--repo", str(repo), "--story", STORY, *extra])
    return code, out.getvalue()


BASE = {
    "src/loans.ts": "export const due = 14;\n",
    "src/loans.test.ts": "test('due', () => {});\n",
    "package-lock.json": "{}\n",
    "wiki/notes.md": "# Notes\n",
}


def test_matches_folder_globs_at_any_depth_and_with_a_leading_double_star():
    m = build_snapshot.matches
    assert m("src/loans/__fixtures__/book.json", build_snapshot.DEFAULT_GLOBS)
    assert m("packages/web/src/__test-helpers__/render.tsx", build_snapshot.DEFAULT_GLOBS)
    assert m("src/__fixtures__/a.json", ["**/__fixtures__/**"])
    assert m("src/a.test.ts", ["**/*.test.*"])
    assert not m("src/fixtures.ts", build_snapshot.DEFAULT_GLOBS)


def test_test_support_folders_are_test_files_by_default():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "src/__test-helpers__/render.ts", "export const render = 1;\n")
    _write(repo, "src/__fixtures__/book.json", "{}\n")
    _write(repo, "src/loans.test.ts", "test('due', () => { expect(1).toBe(1); });\n")
    code, out = _run(repo, "footprint")
    assert code == 0, out
    assert "VIOLATION" not in out


def test_changed_app_file_is_a_violation():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "src/loans.ts", "export const due = 21;\n")
    code, out = _run(repo, "footprint")
    assert code == 1
    assert "VIOLATION M src/loans.ts" in out


def test_identical_rewrite_of_app_source_is_a_violation():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "src/loans.ts", BASE["src/loans.ts"])
    code, out = _run(repo, "footprint")
    assert code == 1
    assert "VIOLATION rewritten" in out and "src/loans.ts" in out


def test_identical_rewrite_of_a_file_that_is_not_app_source_is_a_note():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "package-lock.json", BASE["package-lock.json"])
    code, out = _run(repo, "footprint")
    assert code == 0, out
    assert "note: rewritten with content unchanged, not app source: package-lock.json" in out
    assert "VIOLATION" not in out


def test_source_globs_name_what_app_source_is():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "package-lock.json", BASE["package-lock.json"])
    _write(repo, "src/loans.ts", BASE["src/loans.ts"])
    code, out = _run(repo, "footprint", "--source-globs", "*.json")
    assert code == 1
    assert "VIOLATION rewritten (edited then reverted?) package-lock.json" in out
    assert "note: rewritten with content unchanged, not app source: src/loans.ts" in out


def test_a_parallel_builders_paths_are_listed_and_not_counted():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "src/returns/desk.ts", "export const desk = 1;\n")
    _write(repo, "src/loans.test.ts", "test('due', () => { expect(2).toBe(2); });\n")
    code, out = _run(repo, "footprint")
    assert code == 1 and "VIOLATION A src/returns/desk.ts" in out
    code, out = _run(repo, "footprint", "--builder-paths", "src/returns/**")
    assert code == 0, out
    assert "builder paths (src/returns/**): 1 path(s)" in out and "A src/returns/desk.ts" in out


def test_builder_paths_do_not_cover_other_app_files():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "src/returns/desk.ts", "export const desk = 1;\n")
    _write(repo, "src/loans.ts", "export const due = 21;\n")
    code, out = _run(repo, "footprint", "--builder-paths", "src/returns/**")
    assert code == 1
    assert "VIOLATION M src/loans.ts" in out and "VIOLATION A src/returns/desk.ts" not in out


def test_code_wiki_stays_exempt():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "wiki/reviews/US-901 review.md", "# Review\n")
    code, out = _run(repo, "footprint")
    assert code == 0 and "exempt (wiki/**): 1 path(s)" in out


def test_diff_includes_untracked_files_and_leaves_out_the_code_wiki():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "src/returns/desk.ts", "export const desk = 1;\n")
    _write(repo, "src/loans.ts", "export const due = 21;\n")
    _write(repo, "wiki/reviews/US-901 review.md", "# Review\n")
    code, out = _run(repo, "diff")
    assert code == 0
    assert "+export const desk = 1;" in out and "+export const due = 21;" in out
    assert "wiki/" not in out
    code, names = _run(repo, "diff", "--name-only")
    assert sorted(names.split("\n")[:-1]) == ["A\tsrc/returns/desk.ts", "M\tsrc/loans.ts"]


def test_diff_of_a_snapshot_taken_without_the_wiki_shows_no_wiki_deletions():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    (repo / "wiki/notes.md").unlink()
    code, out = _run(repo, "diff", "--name-only")
    assert code == 0 and out == ""
    code, out = _run(repo, "diff", "--name-only", "--exempt")
    assert out == "D\twiki/notes.md\n"


def test_diff_from_an_earlier_build():
    repo = _repo(BASE)
    _run(repo, "snapshot")
    _write(repo, "src/loans.ts", "export const due = 21;\n")
    _run(repo, "snapshot")
    _write(repo, "src/loans.test.ts", "test('due', () => { expect(3).toBe(3); });\n")
    _, latest = _run(repo, "diff", "--name-only")
    _, first = _run(repo, "diff", "--name-only", "--build", "1")
    assert latest == "M\tsrc/loans.test.ts\n"
    assert sorted(first.split("\n")[:-1]) == ["M\tsrc/loans.test.ts", "M\tsrc/loans.ts"]


def test_snapshot_leaves_the_branch_index_and_tree_alone():
    repo = _repo(BASE)
    _write(repo, "src/new.ts", "export {};\n")
    before = subprocess.run(["git", "-C", str(repo), "status", "--porcelain"], capture_output=True, text=True).stdout
    code, out = _run(repo, "snapshot")
    after = subprocess.run(["git", "-C", str(repo), "status", "--porcelain"], capture_output=True, text=True).stdout
    assert code == 0 and out.startswith(f"refs/adlc/{STORY}/build-1 ")
    assert before == after == "?? src/new.ts\n"


if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"ok    {name}")
            except AssertionError as e:
                failures += 1
                print(f"FAIL  {name}: {e}")
    sys.exit(1 if failures else 0)
