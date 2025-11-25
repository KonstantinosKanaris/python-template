import time

from python_template.utils.misc import Timer


def test_timer() -> None:
    """Test that the :class:`Timer` correctly calculates and
    formats the elapsed time."""
    with Timer() as t:
        time.sleep(2)
    assert isinstance(t.elapsed, str)
