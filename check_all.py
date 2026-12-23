"""Check the main study, the two optional extensions and the saved viewer."""
from pathlib import Path
import subprocess
import sys
from build_view import render

root = Path(__file__).resolve().parent
for script in ['reproduce.py', 'welfare.py', 'entry.py']:
    subprocess.run([sys.executable, '-B', script], cwd=root, check=True)
if render() != (root/'Explore.html').read_text():
    raise SystemExit('The saved viewer does not match its data or template.')
print('The saved viewer matches the generated data.')
