from unittest.mock import MagicMock, patch

import pytest
import requests

from python_template.brain import Brain
from python_template.utils import exceptions


@pytest.fixture
def mock_requests_get():
    """Mocks the :meth:`requests.get` method."""
    with patch("requests.get") as mock_get:
        yield mock_get


def test_perform_get_request_success(mock_requests_get: MagicMock) -> None:
    """Tests the :func:`perform_get_request` in the case of a successful
    response."""
    # Configure the mock response for a successful request
    mock_response: MagicMock = MagicMock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"greatSuccess": True, "error": None}

    mock_requests_get.return_value = mock_response

    url = "http://example.com/api/data"
    response = Brain.perform_get_request(url=url)

    assert isinstance(response, dict)
    assert response.get("greatSuccess") is True
    assert response.get("error") is None
    mock_requests_get.assert_called_once_with(url, timeout=5)
    mock_response.raise_for_status.assert_called_once()
    mock_response.json.assert_called_once()


def test_perform_get_request_http_error(mock_requests_get: MagicMock) -> None:
    """Tests that :func:`perform_get_request` raises `GETRequestError`
    for HTTP errors (4xx/5xx). The error message is also being verified."""
    url = "http://non-existing-url.com/api"

    # Configure the mock response for a failed due to 500 HTTP error request
    mock_response: MagicMock = MagicMock()
    mock_response.status_code = 500

    mock_response.raise_for_status.side_effect = requests.HTTPError(
        f"{mock_response.status_code} Server Error: Internal Server Error "
        f"for url: {url}",
        response=mock_response,
    )

    mock_requests_get.return_value = mock_response

    with pytest.raises(
        expected_exception=exceptions.GETRequestError,
        match=f"HTTP error {mock_response.status_code} from `{url}`",
    ):
        _ = Brain.perform_get_request(url=url)


def test_perform_get_request_exception_error(
    mock_requests_get: MagicMock,
) -> None:
    """Tests that :func:`perform_get_request` raises `GETRequestError`
    for ambiguous exceptions while handling the request.
    The error message is also being verified."""
    url = "http://non-existing-url.com/api"
    mock_requests_get.side_effect = requests.exceptions.RequestException()

    with pytest.raises(
        expected_exception=exceptions.GETRequestError,
        match=f"Failed to perform GET request to `{url}`",
    ):
        _ = Brain.perform_get_request(url=url)
