import logging

logger = logging.getLogger(__name__)


class BaseAppException(Exception):
    """Base Exception class for the `python_template` package.

    All project-specific exceptions should inherit this class and define the
    required details, i.e., :attr:`message`, and :attr:`code`.

    The :attr:`message` is passed as input argument when the exception is
    raised, whereas the :attr:`code` is defined during Exception
    initialization.

    Exceptions are linked with the custom logger, so that when an exception is
    caught, its details are logged to the project's main logging central point.

    If the Exception is raised by another Exception, then the :attr:`traceback`
    is passed as input as well. If the Exception is raised for the first time,
    the traceback is `None`.

    The proper use of these classes is to firstly raise an exception when an
    unexpected issue occurs during a project-specific event (e.g., an API call),
    and then catch the exception higher up in your code to log the error details
    and optionally re-raise it to preserve the full error traceback.

    Args:
        message (str): A descriptive message explaining the error.
        traceback (str, optional): The traceback of the underlying exception,
            if available. Defaults to ``None``.

    Attributes:
        code (str): A string identifying the exception type.

    Example:
        >>> import time
        >>> import traceback
        >>> from python_template.utils import exceptions
        >>>
        >>> def example_func() -> None:
        >>>     try:
        ...         time.sleep()
        ...     except Exception:
        ...         raise exceptions.BaseAppException(
        ...             message="error_message",
        ...             traceback=traceback.format_exc()
        ...         ) from None
        >>>
        >>> # Catch the project-specific exception on a higher-level
        >>> try:
        ...     example_func()
        ... except exceptions.BaseAppException as e:
        ...     e.log_error()
        ...     raise # Re-raise last exception with full traceback
    """

    def __init__(
        self,
        message: str,
        traceback: str | None = None,
    ) -> None:
        self.message = message
        self.traceback = traceback
        self.code: str = self.__class__.__name__

    def log_error(self) -> None:
        """
        Logs the error details, i.e. :attr:`code` and :attr:`message`.

        If the exception has been caused by another exception, the exception
        traceback is logged as well.
        """
        if not self.traceback:
            logger.error(self.__str__())
        else:
            logger.error(
                f"\n\n{'=' * 102}\n"
                f"[ERROR] {self.__str__()}\n\n"
                "Raised by the following traceback of errors:\n"
                f"{'=' * 102}\n\n"
                f"{'-' * 41} Start of Traceback {'-' * 41}\n\n"
                f"{self.traceback}\n"
                f"{'-' * 42} End of Traceback {'-' * 42}\n"
            )

    def __str__(self) -> str:
        """Returns the exception details in str format.

        Returns:
            str: The exception message
        """
        return f"{self.message}"


class GETRequestError(BaseAppException):
    """Exception raised for errors occurring during a GET request.

    Args:
        message (str): A descriptive message explaining the error.
        traceback (str, optional): The traceback of the underlying exception,
            if available. Defaults to ``None``.
        status_code (int, optional): The HTTP status code, if available.
            Defaults to ``None``.

    Attributes:
        code (str): A string identifying the exception type.
    """

    def __init__(
        self,
        message: str,
        traceback: str | None = None,
        status_code: int | None = None,
    ) -> None:
        super().__init__(message, traceback)
        self.code: str = self.__class__.__name__
        self.status_code = status_code
