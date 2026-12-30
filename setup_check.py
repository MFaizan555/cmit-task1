import sys
import pandas
import pytest

print("Python Environment Setup Check")
print("--------------------------------")

print("Python Version:", sys.version)
print("Pandas Version:", pandas.__version__)
print("Pytest Version:", pytest.__version__)

print("--------------------------------")
print("SETUP CHECK PASSED!")