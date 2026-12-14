"""Provide a Linux verification-test collection example.

The test carries both verification and platform markers.

Steps
-----
1. Define a test marked ``vt`` and ``linux``.
"""

import pytest


class Test_Linux:
	"""Group Linux verification-test examples.

	The class contains a test with verification and Linux markers.

	Steps
	-----
	1. Expose the marked test for collection.
	"""

	@pytest.mark.vt
	@pytest.mark.linux
	def test_v_linux(self) -> None:
		"""Provide a Linux verification-test example.

		The empty test demonstrates counting two markers.

		Steps
		-----
		1. Complete without raising an exception.
		"""
		pass
