# uv-pyspark

A small Python project for trying out PySpark with dependencies managed by
[uv](https://docs.astral.sh/uv/). It is intended to be used only in Ubuntu on
WSL, through Visual Studio Code's WSL integration. It currently includes a
helper that creates a sample Spark DataFrame and a pytest test that checks it.  
The Java and Python versions are valid as January 2027 for Databricks Runtime 19

## Contents

- [Requirements](#requirements)
- [Set up the environment](#set-up-the-environment)
- [Run the tests](#run-the-tests)
- [Project structure](#project-structure)

## Requirements

- Windows Subsystem for Linux (WSL) with Ubuntu
- Visual Studio Code with the [WSL extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl)
- Python 3.12.3
- Java 21
- uv

The project pins PySpark 4.3.0 in its development dependency group.

## Important: use the VS Code WSL terminal

Open this project in Visual Studio Code connected to Ubuntu WSL. Run **all
commands in this guide** in the VS Code integrated terminal for that Ubuntu WSL
window. Do not run them in Windows PowerShell, Command Prompt, or a local
non-WSL terminal.

## Set up the environment

### 1. Prepare Ubuntu WSL and VS Code

If Ubuntu on WSL is not set up yet, follow Microsoft's
[WSL installation instructions](https://learn.microsoft.com/en-us/windows/wsl/install).
Then open the project in VS Code using the WSL extension and open a new
integrated terminal. Continue with the following steps in that terminal.

### 2. Install system utilities

```bash
sudo apt update
sudo apt install -y zip unzip curl
```

### 3. Install uv and Python

Install uv using the [official instructions](https://docs.astral.sh/uv/getting-started/installation/). For example:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Install and select the project's Python version:

```bash
uv python install 3.12.3
uv python pin 3.12.3
```

### 4. Install Java

Install [SDKMAN!](https://sdkman.io/install/) in the VS Code WSL terminal:

```bash
curl -s "https://get.sdkman.io" | bash
```

Open a new VS Code integrated terminal in the same Ubuntu WSL window, then
install the Java version used for this project:

```bash
sdk install java 21.0.13.1+2-zulu
```

Check that Java is available:

```bash
java --version
```

### 5. Install project dependencies

From the project directory, sync the development dependencies:

```bash
uv sync --group dev
```

## Run the tests

Run the test suite with:

```bash
uv run pytest
#
pytest
```

The current test creates a local Spark DataFrame and checks that it has three
rows and the `name` and `age` columns.

## Project structure

```text
src/
  first_function.py       Sample DataFrame helper
test/
  conftest.py             Shared pytest fixtures
  test_first_function.py  DataFrame tests
pyproject.toml            Project metadata and dependency configuration
uv.lock                   Locked dependency versions
```
