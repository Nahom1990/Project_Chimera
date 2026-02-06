import pytest

def pytest_configure(config):
    config.addinivalue_line(
        "markers", "red_phase: mark test as expected to fail during TDD red phase"
    )
