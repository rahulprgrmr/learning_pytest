# Learning Pytest – Python Testing

A hands-on learning repository documenting my journey of learning **pytest and Python test automation**, starting with the fundamentals and progressing towards advanced testing techniques and CI/CD automation.

The repository contains practical examples, exercises, challenges, and implementations organized into independent Python projects, with each module focusing on specific testing concepts.

## Course Reference

The code and exercises in this repository were created while following the Udemy course:

**[Pytest Course: Python Test Automation & GitHub Actions CI/CD](https://www.udemy.com/course/pytest-course-python/)**

This repository contains my learning implementations and practical exercises based on the concepts covered throughout the course.

## Topics Covered

### 1. Pytest Fundamentals
- Introduction to pytest
- Writing and organizing test functions
- Test discovery and execution
- Running and debugging tests
- Test execution results
- Test-driven development (TDD)
- Behavior-driven development (BDD)
- Writing test classes
- Descriptive assertion failures
- Exception testing
- Given-When-Then structure

### 2. Fixtures
- Introduction to pytest fixtures
- Fixture setup and teardown
- Fixture scopes
- Reusable fixtures using `conftest.py`
- Fixture dependencies
- Temporary directories and files
- Output and log capturing
- Monkeypatching
- Autouse fixtures

### 3. Parameterization
- Parameterizing test functions
- Parameterizing fixtures
- Dynamic test parameterization
- Fixture factories
- Testing multiple input scenarios

### 4. Advanced Mocking and Patching
- Advanced mocking techniques
- Using `pytest-mock`
- Mocking functions and classes
- Mock return values and side effects
- Spying on function calls
- Mock specifications
- Understanding mock drift
- Patching functions and dependencies
- Patching decorators
- Understanding patch targets and import paths

### 5. Markers and Configuration
- Built-in pytest markers
- Custom markers
- Marker-based test execution
- Marker-aware fixtures
- pytest configuration using `pyproject.toml`
- Strict marker validation

### 6. Test Coverage
- Measuring test coverage
- Statement coverage
- Branch coverage
- Generating coverage reports
- Enforcing minimum coverage thresholds

### 7. Property-Based Testing and Test Data Generation
- Hypothesis
- Property-based testing
- Generating test data with Faker
- Testing edge cases and unexpected inputs

### 8. Testing Levels
- Unit testing
- Integration testing
- System testing
- End-to-end testing
- Testing pyramid
- Regression testing
- Acceptance testing
- Organizing tests by testing level

### 9. CI/CD Automation
- Continuous integration fundamentals
- GitHub Actions
- Automated test execution
- Python version matrix testing
- Parallel test execution
- Coverage gates
- Automating quality checks

## Repository Structure

Each numbered directory represents an independent Python learning project.

```text
learning_pytest/
│
├── 001_run_and_debug/
├── 002_hands_on/
├── 003_tdd_bdd/
├── 004_test_class/
├── 005_test_more_itertools/
├── 006_fixtures_intro/
├── 007_fixture_setup_and_teardown/
├── 008_fixture_scope/
├── 009_fixture_reusable_conftest/
├── 010_fixture_challenge/
├── 011_parameterization_intro/
├── 012_parametrization_challenge/
├── 013_advanced_mocking/
├── 014_patching/
├── 015_marker/
├── 016_coverage/
├── 017_hypothesis_and_faker/
├── 018_testing_levels/
└── 019_ci_cd_automation/
```

Each module maintains its own project configuration, dependencies, lock file, source code, tests, and documentation where applicable.

## Technology Stack

- **Language:** Python
- **Testing Framework:** pytest
- **Project and Dependency Management:** uv
- **Test Mocking:** unittest.mock, pytest-mock, monkeypatch
- **Test Data Generation:** Faker
- **Property-Based Testing:** Hypothesis
- **Code Coverage:** pytest-cov
- **Parallel Testing:** pytest-xdist
- **CI/CD:** GitHub Actions

## Getting Started

### Prerequisites

- Python (version requirements may differ between modules)
- [uv](https://docs.astral.sh/uv/)
- Git

### Working with an Individual Module

Navigate to the module you want to explore.

For example:

```bash
cd 006_fixtures_intro
```

Create the virtual environment and synchronize dependencies:

```bash
uv sync
```

Run the test suite:

```bash
uv run pytest
```

Run tests with verbose output:

```bash
uv run pytest -v
```

Run a specific test file:

```bash
uv run pytest tests/test_example.py
```

The exact test paths and available commands depend on the individual module.

## Learning Approach

The repository is organized progressively so that concepts introduced in earlier modules can be applied in subsequent exercises.

The focus is on:

- Understanding why testing techniques are needed.
- Writing maintainable and readable test cases.
- Practicing pytest features through hands-on examples.
- Applying testing techniques to real-world Python code.
- Understanding different testing strategies and their trade-offs.
- Automating test execution and quality checks.

## Notes

This is a personal learning repository maintained for educational purposes. The implementations are intended to document my learning progress and practical understanding of Python testing.

The repository is not intended to be a production-ready testing framework or a complete reference implementation of every pytest feature.

## Acknowledgements

Special thanks to the instructor of the [Pytest Course: Python Test Automation & GitHub Actions CI/CD](https://www.udemy.com/course/pytest-course-python/) for the structured lessons, practical examples, and exercises that guided this learning journey.
