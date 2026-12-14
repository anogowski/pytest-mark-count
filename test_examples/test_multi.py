#############################################
# 	Dual License: BSD-3-Clause AND MPL-2.0	#
# 	Copyright (c) 2024, Adam Nogowski		#
#############################################

"""Provide passing tests with single and multiple markers.

The examples exercise counts for repeated and combined markers.

Steps
-----
1. Define unmarked, singly marked, and multi-marked tests.
"""

import pytest


def test_unmarked_pass():
	"""Provide an unmarked passing test.

	The test contributes to the unmarked collection count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"


def test_unmarked_pass_2():
	"""Provide a second unmarked passing test.

	The test contributes to the unmarked collection count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"


@pytest.mark.it
def test_it_pass():
	"""Provide an integration-marked passing test.

	The test contributes to the ``it`` marker count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"


@pytest.mark.it
def test_it_pass_2():
	"""Provide a second integration-marked passing test.

	The test contributes to the ``it`` marker count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"


@pytest.mark.rt
def test_rt_pass():
	"""Provide a regression-marked passing test.

	The test contributes to the ``rt`` marker count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"


@pytest.mark.rt
def test_rt_pass_2():
	"""Provide a second regression-marked passing test.

	The test contributes to the ``rt`` marker count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"


@pytest.mark.vt
def test_vt_pass():
	"""Provide a verification-marked passing test.

	The test contributes to the ``vt`` marker count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"


@pytest.mark.vt
def test_vt_pass_2():
	"""Provide a second verification-marked passing test.

	The test contributes to the ``vt`` marker count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"


@pytest.mark.it
@pytest.mark.vt
def test_it_vt_pass():
	"""Provide a test marked for integration and verification.

	The test contributes to both selected marker counts.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"
