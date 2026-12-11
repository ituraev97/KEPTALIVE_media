# s030 page inserts (s1) + number cards (s2) + footage composites: see make_assets.py (this file kept for the s02x naming pattern)
import subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, "make_assets.py"] + sys.argv[1:], check=True)
