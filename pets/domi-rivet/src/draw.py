"""Run from a trusted checkout to render this hero's SVG poses."""
from pathlib import Path
import sys

if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
    from studio import main
    main(__file__)
