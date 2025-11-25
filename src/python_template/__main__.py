"""This module acts as the entry point for running the `python_template` package
as a script.

Parses user input arguments via a command-line interface (CLI), initializes
the necessary components or configurations, and initiates the main application
logic.

Project-specific objects (such as classes or services) should be initialized
here and passed to the main controller (e.g., the app.brain.Brain class) for
use.

You can run the package as a script by executing the following command from
the directory containing the package:

    python -m python_template --example-arg1 <example-arg1-value>
"""

import argparse
import logging

from python_template.brain import Brain
from python_template.utils import exceptions
from python_template.utils.misc import Timer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
)

logger = logging.getLogger(__name__)


def parse_arguments() -> argparse.Namespace:
    """Parses command-line arguments for the `python_template` package.

    Constructs an argument parser that acts as the parser of the command
    line interface for the `python_template` package, allowing users to
    configure the behavior of the program at runtime.

    Note:
        - For long, descriptive arguments start with `--` and separate words
          with `-` (e.g., `--example-arg`).
        - For single letter arguments start with a single dash (e.g., `-t`).

    Returns:
        argparse.Namespace: The arguments added by the user for program
            execution.
    """
    parser = argparse.ArgumentParser(
        description="Command Line Interface for `python_template`."
    )

    parser.add_argument(
        "--url",
        type=str,
        required=True,
        help="A URL to perform a GET request to.",
    )

    parser.add_argument(
        "--timeout",
        type=int,
        required=False,
        default=5,
        help="How many seconds to wait for the server to send data before "
        "giving up. Default: 5",
    )
    return parser.parse_args()


def main():
    args = parse_arguments()

    try:
        with Timer() as t:
            response = Brain.perform_get_request(
                url=args.url, timeout=args.timeout
            )
        logger.info(f"Time elapsed: {t.elapsed} seconds.")
    except exceptions.GETRequestError as e:
        e.log_error()
        raise  # Re-raise last exception with full traceback
    else:
        logger.info(f"Response:\n{response}")


if __name__ == "__main__":
    main()
