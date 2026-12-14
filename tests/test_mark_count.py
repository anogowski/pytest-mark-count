"""Test the pytest-mark-count plugin.

Exercise its command-line options and collection reporting in temporary
pytest projects.

Steps
-----
1. Create test projects with representative markers.
2. Run pytest and inspect its output and exit status.
"""

import logging
from pathlib import Path
from typing import Final

from pytest import Pytester, RunResult

ROOT_DIR: Final[Path] = Path(__file__).parent.parent.absolute()
EXAMPLE_DIR: Final[Path] = Path(ROOT_DIR / "test_examples")
EXAMPLE_TOML: Final[str] = "pyproject.toml"
EXAMPLE_SINGLE_TEST: Final[str] = "test_single.py"
EXAMPLE_TOML_PATH: Final[Path] = Path(EXAMPLE_DIR / EXAMPLE_TOML)
EXAMPLE_SINGLE_PATH: Final[Path] = Path(EXAMPLE_DIR / EXAMPLE_SINGLE_TEST)


def test_help_messages(pytester: Pytester):
	"""Check that pytest help describes the marker-counting options.

	Use an isolated pytest invocation to inspect the registered options.

	Steps
	-----
	1. Run pytest with ``--help``.
	2. Check the option names and descriptions.

	Parameters
	----------
	pytester
	    Fixture for creating and running temporary pytest projects.
	"""
	result: RunResult = pytester.runpytest("--help")
	result.stdout.fnmatch_lines([
		"*--mark-count=COUNT_MARKERS*",
		"*Set markers to count (Space Delimited).*",
		"*Reports marked, unmarked, unique, and total tests.*",
	])
	result.stdout.fnmatch_lines([
		"*--mark-count-sep=SEPARATE_MARKERS*",
		"*Separate markers dict into individual metadata keys*",
	])


def test_collect_no_search_markers(pytester: Pytester):
	"""Check collection counts without selected markers.

	Collect a mixture of marked and unmarked tests.

	Steps
	-----
	1. Create a temporary configuration and test module.
	2. Check the reported collection counts.

	Parameters
	----------
	pytester
	    Fixture for creating and running temporary pytest projects.
	"""
	# create a temporary pyproject.toml
	toml_path: Path = pytester.makefile(ext=".toml", pyproject=DEFAULT_TOML_FILE)

	# create a temporary pytest test module
	test_path: Path = pytester.makepyfile(test_single=SINGLE_MARK_FILE)

	# run pytest with the following cmd args
	result: RunResult = pytester.runpytest(
		"--collect-only", "-c", str(toml_path), str(test_path)
	)
	logging.info(f"result.stdout:\n{result.stdout}")
	result.stdout.fnmatch_lines([
		"*collected 4 items*",
		r"*Mark-Count: {total_found_items: 4, marked_found_items: 3, unmarked_found_items: 1, single_marked_found_items: 3, multi_marked_found_items: 0, unique_marked_searched_items: 0, single_marked_searched_items: 0, multi_marked_searched_items: 0}*",
	])

	logging.info(f"EXAMPLE_DIR: {EXAMPLE_DIR}")


def test_collect_search_it_marker(pytester: Pytester):
	"""Collect an example project with the ``it`` marker selected.

	Exercise marker selection during collection of the example module.

	Steps
	-----
	1. Copy the example configuration and test module.
	2. Collect tests with the ``it`` marker requested.

	Parameters
	----------
	pytester
	    Fixture for creating and running temporary pytest projects.
	"""
	# # create a temporary pyproject.toml
	# toml_path: Path = pytester.makefile(ext=".toml", pyproject=DEFAULT_TOML_FILE)
	pytester.copy_example(EXAMPLE_TOML)

	# # create a temporary pytest test module
	# test_path: Path = pytester.makepyfile(test_single=SINGLE_MARK_FILE)
	test_path: Path = pytester.copy_example(EXAMPLE_SINGLE_TEST)

	# run pytest with the following cmd args
	result: RunResult = pytester.runpytest(
		"--collect-only",
		"--mark-count=it",
		str(test_path),
	)

	logging.info(f"result.stdout:\n{result.stdout}")
	# result.stdout.fnmatch_lines(
	#     ['*collected 4 items*', r"*Mark-Count: {total_found_items: 4, marked_found_items: 3, unmarked_found_items: 1, single_marked_found_items: 3, multi_marked_found_items: 0, unique_marked_searched_items: 1, single_marked_searched_items: 1, multi_marked_searched_items: 0, 'it': 1}*"])


def test_count_it(pytester: Pytester):
	"""Check the count for the selected ``it`` marker.

	Use a temporary module containing marked and unmarked tests.

	Steps
	-----
	1. Create the configuration and test module.
	2. Run pytest and check the reported ``it`` count.

	Parameters
	----------
	pytester
	    Fixture for creating and running temporary pytest projects.
	"""
	# create a temporary pyproject.toml
	pytester.makefile(ext=".toml", pyproject=DEFAULT_TOML_FILE)

	# create a temporary pytest test module
	pytester.makepyfile(test_single=SINGLE_MARK_FILE)

	# run pytest with the following cmd args
	result: RunResult = pytester.runpytest("--mark-count=it")
	result.stdout.fnmatch_lines("*'it': 1*")

	print(result.stdout)
	logging.info(f"result.stdout:\n{result.stdout}")

	# make sure that we get a '0' exit code for the testsuite
	assert result.ret == 0


def test_count_single_it_vt(pytester: Pytester):
	"""Check selection of ``it`` and ``vt`` markers.

	Collect a module whose marked tests each have a single marker.

	Steps
	-----
	1. Create the configuration and single-marker test module.
	2. Run pytest with both markers selected and check its exit status.

	Parameters
	----------
	pytester
	    Fixture for creating and running temporary pytest projects.
	"""
	# create a temporary pyproject.toml
	toml_path: Path = pytester.makefile(ext=".toml", pyproject=DEFAULT_TOML_FILE)
	# create a temporary pytest test module
	pytester.makepyfile(test_single=SINGLE_MARK_FILE)

	# run pytest with the following cmd args
	result: RunResult = pytester.runpytest(
		"-m",
		"it or vt",
		"--mark-count=it vt",
		"-c",
		str(toml_path),
	)

	# make sure that we get a '0' exit code for the testsuite
	assert result.ret == 0


def test_count_multi_it_vt(pytester: Pytester):
	"""Check collection with multiple selected markers.

	Exercise the plugin with a module containing multi-marker tests.

	Steps
	-----
	1. Create the configuration and multi-marker test module.
	2. Collect tests with both markers selected and check the exit status.

	Parameters
	----------
	pytester
	    Fixture for creating and running temporary pytest projects.
	"""
	# create a temporary pyproject.toml
	pytester.makefile(ext=".toml", pyproject=DEFAULT_TOML_FILE)

	# create a temporary pytest test module
	pytester.makepyfile(test_multi=MULTI_MARK_FILE)

	# run pytest with the following cmd args
	result: RunResult = pytester.runpytest(
		"--collect-only",
		"--mark-count=it vt",
		"-v",
	)

	# make sure that we get a '0' exit code for the testsuite
	assert result.ret == 0


# FILES

DEFAULT_TOML_FILE: Final[str] = """
[tool.pytest.ini_options]
markers = [
	"it: Integration Tests",
	"rt: Regression Tests",
	"vt: Verification Tests",]
addopts = "--collect-only"
"""

SINGLE_MARK_FILE: Final[str] = """
import pytest

def test_unmarked_pass():
	assert True, "Failed"

@pytest.mark.it
def test_it_pass():
	assert True, "Failed"

@pytest.mark.rt
def test_rt_pass():
	assert True, "Failed"

@pytest.mark.vt
def test_vt_pass():
	assert True, "Failed"
"""

MULTI_MARK_FILE: Final[str] = """
import pytest

def test_unmarked_pass():
	assert True, "Failed"

def test_unmarked_pass_2():
	assert True, "Failed"

@pytest.mark.it
def test_it_pass():
	assert True, "Failed"

@pytest.mark.it
def test_it_pass_2():
	assert True, "Failed"

@pytest.mark.rt
def test_rt_pass():
	assert True, "Failed"

@pytest.mark.rt
def test_rt_pass_2():
	assert True, "Failed"

@pytest.mark.vt
def test_vt_pass():
	assert True, "Failed"

@pytest.mark.vt
def test_vt_pass_2():
	assert True, "Failed"

@pytest.mark.it
@pytest.mark.vt
def test_it_vt_pass():
	assert True, "Failed"

@pytest.mark.it
@pytest.mark.rt
def test_it_rt_pass():
	assert True, "Failed"
"""
