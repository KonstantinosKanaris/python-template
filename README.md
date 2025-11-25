# python-template

---

<div align="center">
  <img src="./assets/logo.png" alt="Argumentation Mining Benchmarking" width="100%"/>

  <p>
    <a href="https://www.python.org/downloads/">
      <img src="https://img.shields.io/badge/python-3.10-blue.svg" alt="Python 3.10">
    </a>
    <a href="https://www.python.org/downloads/">
      <img src="https://img.shields.io/badge/python-3.11-blue.svg" alt="Python 3.11">
    </a>
    <a href="https://www.python.org/downloads/">
      <img src="https://img.shields.io/badge/python-3.12-blue.svg" alt="Python 3.12">
    </a>
    <a href="https://www.python.org/downloads/">
      <img src="https://img.shields.io/badge/python-3.13-blue.svg" alt="Python 3.13">
    </a>
    <a href="https://github.com/novelcore/python-package-template/actions/workflows/run-cross-platform-tests.yaml">
      <img src="https://github.com/novelcore/python-package-template/actions/workflows/run-cross-platform-tests.yaml/badge.svg" alt="CI Tests">
    </a>
    <img src="https://img.shields.io/badge/codecov-100%25-brightgreen.svg" alt="Code Coverage">
    <a href="https://github.com/psf/black">
      <img src="https://img.shields.io/badge/code%20style-black-000000.svg" alt="Code Style: Black">
    </a>
    <img src="https://img.shields.io/badge/typing-mypy-blue.svg" alt="Type Checking: mypy">
    <img src="https://img.shields.io/badge/tests-pytest-orange.svg" alt="Tests: pytest">
  </p>
</div>

---

## Table of Contents

- [Overview](#overview)
  - [Project Structure](#project-structure)
  - [Technology Stack - Coding Style](#technology-stack---coding-style)
- [Bootstrap A New Project](#bootstrap-a-new-project)
- [Development](#development)
- [Execute](#execute)
- [Additional Notes](#additional-notes)
  - [Testing](#testing)
  - [Automated Cross-Environment Testing](#automated-cross---environment-testing)
  - [Documentation](#documentation)
- [GitHub Actions](#github-actions)
- [Improvement Ideas & Next Steps](#improvement-ideas-&-next-steps)

## <a name="overview"></a> Overview 🔍
This Python project template is designed to streamline the development of machine learning tasks.
It provides a robust and organized foundation, allowing team members to **bootstrap new projects quickly** 
and efficiently.

Its core purpose is to:

✔️ **Ensure consistency**: By offering a standardized structure and best practices, it helps maintain uniformity across 
diverse ML projects, making collaboration smoother and codebases more predictable. <br>

✔️ **Enhance team collaboration**: A consistent project layout means team members can easily navigate, understand, and 
contribute to any project, significantly reducing onboarding time and friction. <br>

✔️ **Enhance code quality**: Integrated linters and formatters help maintain a consistent code style and identify 
potential issues early, contributing to cleaner, more maintainable codebases. <br>

✔️ **Simplify the learning curve**: No need to learn everything at once.

### <a name="project-structure"></a> Project Structure 🌲
This template adopts the `src layout` for its top-level directory structure. In this widely adopted Python project 
convention, all actual Python source code resides within a dedicated `src/` subdirectory, rather than directly at the 
project root. This design principle offers several significant advantages:

- **Goodbye “Import Hell”** <br>
Python’s import rules always scan your current working directory first. If your development copy (`/home/user/project/`) 
has the same package name as the one you pip-installed, Python might grab the wrong one—and silent bugs follow. Placing 
real code under `src/` forces you to install the package (e.g., `pip install -e .`). Now your imports always point to the 
installed, version-controlled build, not some random file you edited five minutes ago.

- **Packaging Discipline, Built In** <br>
When everything importable hides in `src/`, your wheels/dist files only include what truly belongs in the package. Stray 
notebooks or one-off scripts won’t bloat your PyPI upload. Future you—and anyone pip-installing your tool—will thank you.

- **Cleaner Installs, Cleaner Uninstalls** <br>
Because non-package stuff (configs, Dockerfile, docs) sits **outside** `src/`, a plain `pip uninstall my_package` wipes 
only the importable code. Your repo remains intact, and virtual environments stay slim.

- **Scales Like Lego** <br>
As the project grows, you can slot new sub-packages (`api/`, `models/`, `data/`) inside `src/` without touching the outer 
scaffolding. CI scripts, docs, and configs all stay put—no merge-conflict soup.

```
python-template
├── .coveragerc                                   # The configuration file of unittest library
├── .env_template                                 # A template file for storing environment variables
├── .flake8                                       # Configuration file for the flake8 linter
├── .github                                       # GitHub-specific configuration files
│   ├── ISSUE_TEMPLATE                            # GitHub issue templates
│   │   └── ml_issue_template.md                  # Template for ML-related tasks
│   └── workflows                                 # GitHub Actions workflow definitions
│       └── run-cross-platform-tests.yaml         # CI workflow for cross-platform testing
├── .gitignore                                    # Contains patterns for the files/folders that should not be pushed on github
├── assets                                        # Directory for project assets (images, logos, etc.)
│   └── ....
├── CONTRIBUTING.md                               # Guidelines for contributing to the project
├── Makefile                                      # Contains shell commands that are executed by: make <command_name>
├── README.md
├── colours.mk                                    # A Makefile fragment that contains color codes for terminal output styling
├── docs                                          # The repository's documentation
│   └── ....
├── mypy.ini                                      # Configuration file for the MyPy static type checker
├── pyproject.toml                                # Configuration file used by packaging tools
├── scripts                                       # Helper scripts for development and automation
│   └── ....
├── src                                           # The source code directory
│   └── python_template                           # The python_template Python package
│       ├── __init__.py
│       ├── __main__.py                           # The entry point for running the package as a script
│       ├── brain.py
│       └── utils
│           ├── __init__.py
│           ├── misc.py                           # Miscellaneous functions/classes that don’t fit elsewhere
│           └── exceptions.py                     # Custom project-specific exceptions
├── tests                                         # The test code directory
│   └── ...
└── tox.ini                                       # Configuration file for the `tox` automation tool
```


### <a name="technology-stack---coding-style"></a> Technology stack - Coding style 💻 
- Written in [Python 3.12](https://www.python.org/downloads/release/python-3120/) and following the [PEP8](https://pep8.org/) conventions.
- Supports Python versions 3.10 and above.

* ### [PyCharm IDE](https://www.jetbrains.com/pycharm/) - Optional but Highly Recommended 🔥🔥🔥 

  - Although optional, it is **strongly recommended** to use [PyCharm](https://www.jetbrains.com/pycharm/) as your 
    preferred IDE. It offers powerful features that significantly enhance Python development workflows. Its deep understanding
    of Python code, robust debugging capabilities, intelligent code completion, and seamless integration with linters, 
    formatters, and testing frameworks (like `black`, `isort`, `mypy`, `flake8`, and `pytest`) make it an invaluable tool. 
    It simplifies virtual environment management, facilitates navigation within the `src` layout, and provides built-in 
    support for `pyproject.toml` configurations.
  - Check out the full list of [PyCharm features](https://www.jetbrains.com/pycharm/)

The quality and consistency of the code is ensured by using:

* ### [black](https://pypi.org/project/black/) Auto-formater
  - An _**Auto-formater**_ is a program that refactors your code to conform with PEP 8 automatically.

* ### [isort](https://pycqa.github.io/isort/) Import Sorter
  - An _**Import Sorter**_ is a program that automatically sorts and categorizes your Python imports alphabetically and 
  by type. This ensures consistency and cleanliness in your import statements, reducing merge conflicts and improving code readability.

* ### [mypy](https://mypy.readthedocs.io/en/stable/) Type Checker
  - A _**Type Checker**_ is responsible for checking that the type of each variable is correct. Python has dynamic types, 
  but having annotations in your functions is helpful and can help you avoid mistakes.
  - [Typing in 3.12](https://docs.python.org/3.12/library/typing.html)    

* ### [flake8](https://pypi.org/project/flake8/) Linter
  - A _**Linter**_ is a program that analyzes code and flags errors. Such errors are mainly about mistyped variable names,
  forgetting closing a bracket, incorrect tabbing, calling a function with the wrong number of arguments etc.

* ### [pytest](https://docs.pytest.org/en/stable/announce/release-3.1.2.html) Testing Framework
  - A _**Testing Framework**_ is required to test that your code behaves as expected and will not break.

* ### [tox](https://tox.wiki/en/4.28.0/) Test Automation Tool
  - Aims to automate and standardize testing in Python. It is part of a larger vision of easing the packaging, testing 
    and release process of Python software.

* ### [sphnix](https://www.sphinx-doc.org/en/master/index.html) Documentation tool
  - _**Sphinx**_ is a powerful documentation generator that builds comprehensive project documentation directly from your 
  codebase's docstrings.
  - It offers the [sphinx-quickstart](https://www.sphinx-doc.org/en/master/tutorial/getting-started.html#creating-the-documentation-layout), 
  utility to rapidly set up a documentation project with template files that work out-of-the-box. 
  files that will work out of the box.
  - The files in the `docs` folder are the output of running `sphinx-quickstart docs`. It typically generates four files:
    * `conf.py`: A Python file that contains the configuration for the Sphinx project.
    * `index.rst`: A text file that functions as the home page of your documentation.
    * `Makefile`: A Makefile that can be used to generate the documentation.
    * `make.bat`: A BAT script that can be executed to generate the documentation on Windows.
  - Every user that has access to the codebase can now build the documentation locally using the provided `Makefile`. 
  Alternatively, you can build the documentation as part of your build process and then host the HTML pages on an (internal) 
  webserver. There is also a [Sphinx confluence plug-in](https://pypi.org/project/sphinx-confluence/) option as a storage format.

## <a name="bootstrap-a-new-project"></a> Bootstrap A New Project 🏁

This repository is cloned only for bootstrapping new projects. 

>❌ Do not commit and push anything to this repository unless it is a contribution to the template.
> 
>✅ Change the origins any time you clone it! (Details follow).
> 
>✅ Follow the instructions below carefully, or contact kanaris@novelcore.eu for any clarification regarding the setup.

### 1. Clone the python-template repository in your laptop
* On your laptop:
  - Go to the directory that you want to store your code. 
  - Clone the template repository into a **new directory with the same name as your project** (e.g., `my-ml-project`).
  ```bash
  $ git clone https://github.com/novelcore/python-package-template.git my-ml-project
  ```
  - Enter into the project's directory:
  ```bash
  $ cd my-ml-project
  ```

### 2. Change the package's name
At this stage, you have cloned the `python-template` in a directory that has the name of your project (i.e., `my-ml-project`).

Before initializing git and making your first commit, customize the template to match your project:

- Rename the `src/python_template` package using [PEP8 Naming Conventions](https://peps.python.org/pep-0008/#package-and-module-names)
  to your preferred package name (e.g., `src/my_crazy_app`).
- Update all import statements throughout the codebase to reflect the new package name. This can be done in PyCharm with two clicks!
- Update the project details (such as name, version, description, author, etc.) in the `pyproject.toml` file accordingly.

### 3. Initialize your new repository
Now that you've customized the template with your project's name, you can initialize git and create your first commit.

* ⚠️ The cloned repository still contains the git history from the `python-template`, which is not relevant to your new project.
  - Remove the template's git history:
  ```bash
  $ rm -rf .git
  ```

  - Initialize a new git repository:
  ```bash
  $ git init
  ```

  - Add the origin of your newly created repository:
  ```bash
  $ git remote add origin https://github.com/novelcore/my-ml-project.git
  ```

  - Verify the origin is set correctly:
  ```bash
  $ git remote -v
  ```

  - Make your initial commit:
  ```bash
  $ git add .
  $ git commit -m "Initial commit from python-template"
  ```

  - Push to the newly created repository:
  ```bash
  $ git push -u origin main
  ```

🎉 You're all set! You've created a new project that includes all the code from the `python-template` project. Any changes 
you make from now on will be added to the new repository.

## <a name="development"></a> Development 🐍
Now that you have bootstrapped your project, you can begin the development process.

### 1. Set up the environment

#### 1a. Create your .env file
* The `.env` file contains sensitive information related to the company's security and **must** be stored in a safe 
  environment. **Examples**: Credentials for logging into a database, API keys, etc. <br>
* The `.env` contains also information that is dependent on the terminal the code is being executed. 
  **Example**: path to an installed library, e.g., instant client for connection with a database. <br>
* An `.env_template` file is included in the repository for reference and example purposes. <br>

🚫 The `.env` file **must never** be committed to Git. Ensure it is listed in your `.gitignore` file. <br>
🚫 The contents of the `.env` file **must never** be hardcoded into the source code. <br>

* Create your .env_file by executing in terminal:
  ```bash
  $ cp .env_template .env
  ```
* Open the file in your editor and edit the variables by giving the correct values.

#### 1b. Create your environment
Python >=3.10 is required.

- Create and activate the virtual environment:
```bash
$ python3.12 -m venv .venv
$ source .venv/bin/activate  # On Windows: .venv/Scripts/activate
```

### 2. Dependencies
This project uses `pyproject.toml` to define its dependencies and build configuration, which are then managed and 
installed using `pip`.

Useful Resources: <br>
👉 [How to Manage Python Projects With pyproject.toml](https://realpython.com/python-pyproject-toml/)

#### 2a. Install existing dependencies
To install the package in **editable mode** (look at the note below), use:
```bash
$ python -m pip install --upgrade pip
$ pip install -e ".[dev]"
```
This command installs the project along with optional development dependencies (e.g., for testing, formatting, 
and linting).

If you only want to install the minimal dependencies needed to run the code without development tools, use:
```bash
$ pip install -e .
```

>**💡 Note:** <br>
>As you may have noticed, the command used to install the project included the `-e` flag to instruct pip to install the package 
>as an **editable install**. <br>
> 
>An **editable install** means that if you edit the source code of the package, then you won’t need to reinstall the package 
>to see those changes when you run the program. If you want to install an established project and don’t foresee any changes, 
>then you can omit the `-e` flag.

#### 2b. Add new dependencies
- **For Runtime (Required to Run the Code)** <br>
  Open your `pyproject.toml` and locate the `[project]` section. Add your dependency under `dependencies`. Then re-run:
  ```bash
  $ pip install -e .
  ```
  This will install any new runtime dependencies.
- **For Development (e.g., Testing, Linting)** <br>
  Open your `pyproject.toml` and locate the `[project.optional-dependencies]` section. Add your dependency under `dev`.
  Then, reinstall with the extra development dependencies:
  ```bash
  $ pip install -e ".[dev]"
  ```

#### 3. Add your code

- Begin implementing your logic in `src/<your_package_name>/brain.py`.
  - `brain.py` is not mandatory. You can create new modules, functions, classes, or data structures as needed.

- Expand the functionality of the `utils` sub-package:
  - Add more utilities in `src/utils`, either by creating new modules, or adding extra functionality into the existing
    `src/<your_package_name>/utils/misc.py` module.

- Start the execution of your code by running the `src/<your_package_name>/__main__.py` module.
  - This is the recommended place to handle script execution logic and define any required command-line arguments.

- Scale the project by adding more sub-packages
  - Create additional sub-packages (for big and complex projects) inside `src/` (e.g., `src/benchmarking`) to organize 
    related functionality and keep your codebase modular and maintainable.

#### 4. Edit README.md

- Update the README file to match your project requirements.

#### 5. Check the code quality
Before committing any changes, make sure everything works as expected. To do this, run the following `make` commands:

|      Command      |                          Description                          | 
|:-----------------:|:-------------------------------------------------------------:| 
| ```make pretty``` |            Run all code formatters (black, isort)             |
|  ```make lint```  | Run all code linters (check-black, check-isort, flake8, mypy) | 

Refer to the `Makefile` for a full list of available commands. You can also run the commands directly without using `make`. 
For example, instead of running:
```bash
$ make black
```
you can run:
```bash
$ black --line-length <max-line-length> <the-src-directory>
```
You should continue making code corrections until you receive a success message when running the above commands. 
Below are examples of what the output should look like for the respective `make` commands.

```bash
$ make pretty
Running isort
isort --profile black --line-length 80 src/
Running black
black --line-length 80 src/
All done! ✨ 🍰 ✨
6 files left unchanged.
```

```bash
$ make lint
Checking black
black --line-length 80 --check src/
All done! ✨ 🍰 ✨
6 files would be left unchanged.
Running flake8
/Users/galileo/Documents/projects/nc-projects/python-template
flake8 --max-line-length 80 --ignore W503,E203,E402 src/
Running mypy
mypy --config-file ./mypy.ini src/
Success: no issues found in 6 source files
```

You can remove unnecessary files and directories generated during linting, formatting, or testing (such as 
`__pycache__`, `.coverage`, etc.) by executing:
```bash
$ make full-clean
```

## <a name="execute"></a> Execute 🚀
Below are the possible ways to execute the program:

*Through Pycharm*
> - Open your project’s root directory (e.g., `my-ml-project`) in PyCharm.
> - Go to **Run > Edit Configurations…**, add a new **Python** configuration, and set the script path to point to the 
> `__main__.py` module. Add any required input CLI parameters there. 
> - Set the **Working directory** to your project’s root directory.
> - Make sure the Python interpreter is set to the virtual environment you created following the development setup instructions.
> - To avoid PyCharm warnings about unresolved imports, mark the `src` folder as a **Sources Root** directory:
>   - Right-click the `src` directory in the project tree view
>   - Choose **Mark Directory As > Sources Root** 
> - If you still see import warnings after this, try restarting PyCharm.
> - Use PyCharm’s run and debug buttons to execute your code. You can also use shortcuts like `Fn + F8`, `F7`, and `F9` to 
> step through your code during debugging.
> 
>![Pycharm Configuration Example](docs/source/_static/pycharm.png)

*Through Command Line*
> Go to your project's root directory and execute:
> ```bash
> $ python -m <package-name-under-the-src-directory> --url <valid-url> --timeout 5
> ```
> Or you can use the defined CLI entry point named `cli` in the [project.scripts] section of the `pyproject.toml`:
> ```bash
> $ cli --url <valid-url> --timeout 5
>```


*See below the output of a successful run*
```commandline
> python -m python_template --url "http://localhost:8082/api/Topic/121?verbose=false" --timeout 5
> 2025-07-20 19:25:50,007:  INFO      Time elapsed: 0:00:00.352559 seconds.
> 2025-07-20 19:25:50,007:  INFO      Response:
> {'greatSuccess': True, 'payload': {'attributeName': 'Topic', 'childrenMap': {}, 'dataType': 'Topic', 'map': {'Id': '121', 'Title': 'Woke Agenda: Κοινωνική Δικαιοσύνη ή Ιδεολογική Επιβολή;', 'Summary': 'Η woke agenda έχει αναδειχθεί ως ένα από τα πιο αμφιλεγόμενα ζητήματα της σύγχρονης κοινωνίας. Οι υποστηρικτές της θεωρούν ότι προάγει την κοινωνική δικαιοσύνη, την ισότητα και την ευαισθητοποίηση απέναντι σε διαχρονικές διακρίσεις και ανισότητες. Αντίθετα, οι επικριτές της υποστηρίζουν ότι μπορεί να οδηγήσει σε υπερβολικό περιορισμό της ελευθερίας του λόγου, κοινωνικό διχασμό και ακτιβισμό που βασίζεται σε εξαναγκασμό παρά σε διάλογο. Η συζήτηση γύρω από το αν η woke agenda αποτελεί αναγκαία εξέλιξη ή υπερβολική παρέμβαση συνεχίζεται, με έντονες απόψεις και από τις δύο πλευρές.', 'CreationDate': '2023-03-27T00:00:27.000000+00', 'ExpirationDate': '2023-09-27T00:00:27.000000+00', 'ViewCount': '103', 'FeedbackCount': '31', 'FeedbackCountIncludingUnclustered': '55', 'ClusterCount': '3', 'Url': 'https://ec.europa.eu/info/law/better-regulation/doris-api/publications', 'Status': 'Inactive', 'AuthorInternalID': '33', 'AuthorExternalID': '313202768481354314', 'AuthorName': 'Debate House', 'AuthorAvatarUrl': 'https://zitadel.kubecore.novelcore.org/assets/v1/255183064395677931/users/313202768481354314/avatar?v=a011ca05edadf27f1b8b9ca999013c46', 'ProsCount': '3', 'ConsCount': '20', 'NeutralCount': '8', 'Source': 'Εuropa', 'HasPolicyRecommendation': 'True'}, 'ontologyReference': None, 'semanticDescription': None, 'value': None, 'values': None}, 'error': None, 'version': 1}
```

## <a name="additional-notes"></a> Additional Notes 🔖

### <a name="testing"></a> Testing 🐞
The goal of testing is to ensure your code behaves correctly and to eliminate cases that could cause it to break.

We use the `pytest` library for writing and running unit tests. It provides a clean syntax, powerful fixtures, and 
helpful output for debugging.

Tests are located in the project’s root directory, at the same level as `src/`. They should be written to run on 
mock data, avoiding interactions with real external systems such as APIs or databases.

> ℹ️ The `.coveragerc` file specifies which files and lines should be excluded from code coverage reporting (e.g., 
> configuration files, type stubs, or explicitly skipped lines).

To run the tests, use the following command:
```bash
$ make unittest
```
Or run `pytest` directly, with:
```bash
$ pytest --cov-report term-missing --cov=src/  --cov-config=.coveragerc tests/
```

> *Here is a sample output of the previous command*
>```commandline
> # test using the pytest package with the coverage plugin
> # the coverage configuration file is the .coveragerc
> pytest --cov-report term-missing --cov=src/  --cov-config=.coveragerc tests/
> ======================================================== test session starts =========================================================
> platform darwin -- Python 3.12.11, pytest-8.4.1, pluggy-1.6.0
> rootdir: /Users/galileo/Documents/projects/nc-projects/python-template
> configfile: pyproject.toml
> plugins: cov-6.2.1
> collected 4 items                                                                                                                    
> 
> tests/test_brain.py ...                                                                                                        [ 75%]
> tests/test_utils_misc.py .                                                                                                      [100%]
> 
> =========================================================== tests coverage ===========================================================
> _________________________________________ coverage: platform darwin, python 3.12.11-final-0 __________________________________________
> 
> Name                               Stmts   Miss    Cover   Missing
> ------------------------------------------------------------------
> src/python_template/brain.py          15      0  100.00%
> src/python_template/utils/misc.py      12      0  100.00%
> ------------------------------------------------------------------
> TOTAL                                 27      0  100.00%
> Required test coverage of 100.0% reached. Total coverage: 100.00%
> ========================================================= 4 passed in 2.37s ==========================================================
>```
>
> The total coverage is this case is 100%. (Note that most of the python files have been omitted)

> *Here is an output that corresponds to incomplete testing*
> ```commandline
> # test using the pytest package with the coverage plugin
> # the coverage configuration file is the .coveragerc
> pytest --cov-report term-missing --cov=src/  --cov-config=.coveragerc tests/
> ======================================================== test session starts =========================================================
> platform darwin -- Python 3.12.11, pytest-8.4.1, pluggy-1.6.0
> rootdir: /Users/galileo/Documents/projects/nc-projects/python-template
> configfile: pyproject.toml
> plugins: cov-6.2.1
> collected 3 items                                                                                                                    
> 
> tests/test_brain.py ..                                                                                                         [ 66%]
> tests/test_utils_misc.py .
> ERROR: Coverage failure: total of 96.30 is less than fail-under=100.00
>                                                                                                                                [100%]
> 
> =========================================================== tests coverage ===========================================================
> _________________________________________ coverage: platform darwin, python 3.12.11-final-0 __________________________________________
> 
> Name                               Stmts   Miss   Cover   Missing
> -----------------------------------------------------------------
> src/python_template/brain.py          15      1  93.33%   65
> src/python_template/utils/misc.py      12      0 100.00%
> -----------------------------------------------------------------
> TOTAL                                 27      1  96.30%
> FAIL Required test coverage of 100.0% not reached. Total coverage: 96.30%
> ========================================================= 3 passed in 2.35s ==========================================================
> ```
>
> The total coverage in this case is **96.30%**, but there are still some missing lines.
> For example, line 65 in the `brain.py` module is not covered by the current test cases.
> You should enhance your tests to ensure that these uncovered lines are executed as well.

### <a name="automated-cross---environment-testing"></a> Automated Cross-Environment Testing 🤖

[tox](https://tox.wiki/en/4.28.0/) is a generic virtual environment management and test command line tool you can use for:
- checking your package builds and installs correctly under different environments (such as different Python 
  implementations, versions or installation dependencies),
- running your tests in each of the environments with the test tool of choice
- acting as a frontend to continuous integration servers, greatly reducing boilerplate and merging CI and shell-based 
  testing.

`tox` needs a configuration file where you define what tools you need to run and how to provision a test environment for 
these. Refer to the `tox.ini` file for configuration details. Adjust it (if needed) to suit your needs.

Then run: 
```bash 
$ tox
``` 
in your terminal to begin your cross-environment tests.

> *Below is a successful cross-environment testing output*
> ```commandline
> lint: OK (0.59=setup[0.03]+cmd[0.08,0.14,0.16,0.19] seconds)
> type: OK (0.24=setup[0.00]+cmd[0.24] seconds)
> py310: OK (4.62=setup[2.25]+cmd[2.37] seconds)
> py311: OK (4.26=setup[1.75]+cmd[2.52] seconds)
> py312: OK (4.50=setup[1.74]+cmd[2.77] seconds)
> py313: OK (4.33=setup[1.71]+cmd[2.62] seconds)
> congratulations :) (18.63 seconds)
> ```
> So the testing Python package will run correctly on Python 3.10 through 3.13. 
> If a specific version is incompatible, update the `requires-python` field in `pyproject.toml` and also revise the 
> `classifiers` section accordingly.


### <a name="documentation"></a> Documentation 🐞
Automatic documentation is supported in this project and is generated using the `Sphinx` library. It renders the 
docstrings defined in your Python files into structured HTML documentation.

Docstrings are the commented descriptions placed at the beginning of a file, or directly after a class or function 
definition. This project uses **Google Style** docstrings for consistency and readability.

Refer to the following resources to ensure consistency with the **Google Style** guidelines:

👉 [Example Google Style Python Docstrings](https://www.sphinx-doc.org/en/master/usage/extensions/example_google.html) <br>
👉 [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html). Look at the `3.8 Comments and Docstrings` section.

Whenever you add a new function or class, make sure to include the appropriate docstring. After that, generate the 
updated documentation by running the following command from the project’s root directory:

```bash
$ make generate-docs
```
> *Below is a successful output of the above command*
> ```commandline
> # remove all .rst files except from the index
> find docs/source/ -name "*.rst" | grep -v index.rst | xargs rm
> # generate the api docs
> sphinx-apidoc -f -o docs/source/ src/
> cd docs/ && make clean && make html
> Removing everything under 'build'...
> Running Sphinx v8.2.3
> loading translations [en]... done
> Converting `source_suffix = '.rst'` to `source_suffix = {'.rst': 'restructuredtext'}`.
> [autosummary] generating autosummary for: index.rst, modules.rst, python_template.rst, python_template.utils.rst
> building [mo]: targets for 0 po files that are out of date
> writing output... 
> building [html]: targets for 4 source files that are out of date
> updating environment: [new config] 4 added, 0 changed, 0 removed
> reading sources... [100%] python_template.utils
> looking for now-outdated files... none found
> pickling environment... done
> checking consistency... done
> preparing documents... done
> copying assets... 
> copying static files... 
> Writing evaluated template result to /Users/galileo/Documents/projects/nc-projects/python-template/docs/build/html/_static/basic.css
> Writing evaluated template result to /Users/galileo/Documents/projects/nc-projects/python-template/docs/build/html/_static/language_data.js
> Writing evaluated template result to /Users/galileo/Documents/projects/nc-projects/python-template/docs/build/html/_static/documentation_options.js
> Writing evaluated template result to /Users/galileo/Documents/projects/nc-projects/python-template/docs/build/html/_static/js/versions.js
> copying static files: done
> copying extra files... 
> copying extra files: done
> copying assets: done
> writing output... [100%] python_template.utils
> generating indices... genindex py-modindex done
> highlighting module code... [100%] python_template.utils.exceptions
> writing additional pages... search done
> dumping search index in English (code: en)... done
> dumping object inventory... done
> build succeeded.
> 
> The HTML pages are in build/html.
> ```

To open the documentation, execute:
```bash
$ make open-docs
```
or navigate to `docs/build/html` through your filesystem and open the `index.html` file in browser.

## <a name="github-actions"></a> GitHub Actions 🔄

- `run-cross-platform-tests.yaml`: Runs compatibility tests across multiple Python versions and operating systems on 
  every `git push` or pull request to the `main` branch.

## <a name="improvement-ideas-&-next-steps"></a> Improvement Ideas & Next Steps ✨

- Use `ruff` as a general formatter and linter. It is much faster and aims to be a drop-in replacement for multiple 
  tools such as `flake8`, `isort`, and `black`.

- Add the `interrogate` Python package. It is used to check whether every public module, class, function, and method in 
  your package has a docstring. This helps ensure consistent documentation coverage.

- Boostrap a new project without carrying the full commit history coming from the `python-package-template` repository.

- Use [uv](https://github.com/astral-sh/uv) as a Python package and project management tool. 

- Add a `CHANGELOG.md` file to track changes to the project.

- Add pre-commit hooks and maybe pre-push hooks to enforce code quality and consistency.

- Add `run-generate-documentation.yaml` github action: Automatically builds and validates the project's documentation 
using `Sphinx` on every `git push` or pull request to the `main` branch.