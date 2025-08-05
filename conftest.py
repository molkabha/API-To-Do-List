import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        if rep.failed:
            # Exemple d’ajout d’info au rapport en cas d’échec
            if hasattr(item, 'funcargs'):
                db_response = item.funcargs.get('response', None)
                if db_response:
                    extra = getattr(rep, 'extra', [])
                    extra.append(pytest_html.extras.text(str(db_response), 'Response Data'))
                    rep.extra = extra
