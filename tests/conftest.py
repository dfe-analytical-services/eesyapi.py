import os
import sys
from pathlib import Path

# Set EESYAPI_TEST_SOURCE=1 to test checkout sources instead of the installed wheel.
if os.environ.get('EESYAPI_TEST_SOURCE') == '1':
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

