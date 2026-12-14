#############################################
# 	Dual License: BSD-3-Clause AND MPL-2.0	#
# 	Copyright (c) 2024, Adam Nogowski		#
#############################################

"""Provide passing tests with at most one marker each.

The examples let pytester exercise marked and unmarked collection counts.

Steps
-----
1. Define unmarked and individually marked tests.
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


@pytest.mark.it
def test_it_pass():
	"""Provide an integration-marked passing test.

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


@pytest.mark.vt
def test_vt_pass():
	"""Provide a verification-marked passing test.

	The test contributes to the ``vt`` marker count.

	Steps
	-----
	1. Pass the test assertion.
	"""
	assert True, "Failed"
