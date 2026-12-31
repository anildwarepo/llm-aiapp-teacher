"""Makes `uv run pytest` check the exercises.py that sits next to each test.

    uv run pytest                   check your answers
    uv run pytest --solutions       check the finished solutions instead
"""

import importlib.util
import os

import pytest

# Tests are always free, offline and the same every time.
os.environ.update(AI_PROVIDER="practice", EMBED_PROVIDER="toy", AI_LOG="off")


def pytest_addoption(parser):
    parser.addoption("--solutions", action="store_true", help="check solutions.py instead of exercises.py")


@pytest.fixture
def my(request):
    """Your code: my.ex1_something is the function from your exercises.py."""
    name = "solutions" if request.config.getoption("--solutions") else "exercises"
    file = request.path.parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"{file.parent.name}_{name}", file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pytest_terminal_summary(terminalreporter):
    left = [r.nodeid.split("::")[-1].removeprefix("test_") for r in terminalreporter.getreports("still to do")]
    if left and len(left) < 10:
        terminalreporter.write_line(f"Still to do: {', '.join(left)}. That's normal! Open exercises.py.")


def pytest_report_teststatus(report, config):
    if report.when == "call" and report.failed and "YourTurn" in str(report.longrepr):
        return "still to do", "T", "TO DO"
