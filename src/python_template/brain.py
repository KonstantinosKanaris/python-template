import logging
import traceback
from typing import Any, Dict

import requests

from python_template.utils import exceptions

logger = logging.getLogger(__name__)


class Brain:
    """The central controller for the `python_template` package.

    This class orchestrates the primary logic and flow of the application. It
    acts as the main coordinator, delegating tasks to various subcomponents
    and services within the package.

    The responsibilities of the class often include:

    - Initializing and configuring application-wide resources.
    - Managing the main execution loop or sequence of operations.
    - Handling high-level control flow and decision-making.
    - Coordinating interactions between different modules (e.g., data
      processing, API calls).

    Example:
        >>> from python_template.brain import Brain
        >>> response = Brain.perform_get_request(url="url", timeout=5)
        >>> print(response)
    """

    # TODO: Adjust the class attributes and methods, and update the class
    #       docstring based on your project-specific logic and flow.

    @classmethod
    def perform_get_request(cls, url: str, timeout: int = 5) -> Dict[str, Any]:
        """Sends a GET request to the specified URL.

        If the request is successful, it returns the parsed JSON content.

        Args:
            url (str): The URL to perform a GET request to.
            timeout (int, optional): How many seconds to wait for the server
                to send data before giving up. Default: 5.

        Returns:
            Dict[str, Any]: The parsed JSON response from the API.

        Raises:
            python_template.utils.exceptions.GETRequestError: If the request
                fails due to an HTTP error (e.g., 4xx, 5xx) or a network issue
                (e.g., connection timeout).
        """
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()  # Raises HTTPError for 4xx/5xx
            return response.json()
        except requests.HTTPError as e:
            raise exceptions.GETRequestError(
                message=f"HTTP error {e.response.status_code} from `{url}`",
                traceback=traceback.format_exc(),
                status_code=e.response.status_code if e.response else None,
            ) from None
        except requests.RequestException:
            raise exceptions.GETRequestError(
                message=f"Failed to perform GET request to `{url}`",
                traceback=traceback.format_exc(),
                status_code=None,
            ) from None
