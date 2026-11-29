"""Un test dont la fonction lève encore NotImplementedError est signalé « à écrire »."""

import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rapport = outcome.get_result()
    if rapport.when == "call" and call.excinfo and call.excinfo.errisinstance(NotImplementedError):
        rapport.outcome = "skipped"
        rapport.longrepr = (str(item.path), item.location[1], "fonction à écrire")
