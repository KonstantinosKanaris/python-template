from __future__ import annotations

import logging
import time
from datetime import timedelta

logger = logging.getLogger(__name__)


class Timer:
    """Context manager for counting elapsed time.

    Example:
        >>> from python_template.utils.misc import Timer
        >>> with Timer() as t:
        ...     time.sleep(2)
        >>> logger.info(f"Execution took {t.elapsed}s")
    """

    def __enter__(self) -> Timer:
        """Starts the time counting.

        Returns:
            Timer: An instance of the Timer class.
        """
        self._start = time.time()
        return self

    def __exit__(self, *args: int | str) -> None:
        """Stops the time counting."""
        self._end = time.time()
        self._elapsed = self._end - self._start
        self.elapsed = str(timedelta(seconds=self._elapsed))
