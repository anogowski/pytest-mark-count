"""Provide a Windows verification-test collection example.

The test carries both verification and platform markers.

Steps
-----
1. Define a test marked ``vt`` and ``windows``.
"""

import pytest


class Test_Windows:
	"""Group Windows verification-test examples.

	The class contains a test with verification and Windows markers.

	Steps
	-----
	1. Expose the marked test for collection.
	"""

	@pytest.mark.vt
	@pytest.mark.windows
	def test_v_windows(self) -> None:
		"""Provide a Windows verification-test example.

		The empty test demonstrates counting two markers.

		Steps
		-----
		1. Complete without raising an exception.
		"""
		pass
