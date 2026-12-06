"""DevProject's tests: the manifest, against the real record store and gate.

DevProject has no code: its projects and its board are kit screens, and a
project's board and table of secrets on its page are the kit's.
What a list of projects does on a machine (`cm devproject init`, `update`,
`clone`, `secrets`) is Cloudmorrow's, and tested there.
"""

import pytest

from cloudmorrow.quill.testing import Harness


@pytest.fixture()
def q():
    with Harness(".") as harness:
        yield harness


def test_a_project_has_its_repository_and_where_its_secrets_are_kept(q):
    q.seed("project", {"name": "myapp", "devproject.repo": "git@github.com:me/myapp.git", "devproject.vault": "myapp"})
    (project,) = q.list("project", **{"devproject.vault": "myapp"})
    assert project["devproject.repo"] == "git@github.com:me/myapp.git"


def test_there_is_one_list_and_one_board_and_nobody_is_asked_about_a_vault():
    import tomllib
    from pathlib import Path

    manifest = tomllib.loads(Path("quill.toml").read_text(encoding="utf-8"))
    screens = {screen["id"]: screen for screen in manifest["screens"]}
    assert list(screens) == ["projects", "board"]
    # Bound, so each project has secrets of its own; not among the fields its page asks for.
    assert screens["projects"]["vault"] == "devproject.vault"
    assert "devproject.vault" not in screens["projects"]["fields"]
    # The page is the name, the repository and what it is about; status and dates are its settings.
    assert screens["projects"]["fields"] == ["name", "devproject.repo", "description"]
    # The board is every project's tasks, each saying which project it is on.
    assert "group" not in screens["board"] and screens["board"]["subtitle"] == "project"


def test_each_project_has_tasks_of_its_own(q):
    mine = q.seed("project", name="myapp")
    other = q.seed("project", name="other")
    q.seed("devproject.card", project=mine.id, title="Ship the login", lane="doing")
    q.seed("devproject.card", project=other.id, title="Not this one")
    cards = q.list("devproject.card", project=mine.id)
    assert [(c["title"], c["lane"]) for c in cards] == [("Ship the login", "doing")]


def test_tasks_go_with_their_project(q):
    mine = q.seed("project", name="myapp")
    q.seed("devproject.card", project=mine.id, title="Ship the login")
    q.delete("project", mine.id)
    assert q.list("devproject.card") == []
