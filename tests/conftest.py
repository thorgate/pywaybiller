import pytest

from tests.http_helpers import RecordingServer


@pytest.fixture
def server():
    s = RecordingServer().start()
    yield s
    s.stop()


@pytest.fixture
def elsewhere():
    """The server a ``Location`` points to. It must never be contacted."""
    s = RecordingServer().start()
    yield s
    s.stop()
