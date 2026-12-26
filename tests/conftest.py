"""Settings for all tests, also in the workers that run them in parallel."""

import sys

sys.dont_write_bytecode = True  # a __pycache__ would be a second level of folders in the skill folder
