# Entry point of the hosted copy on Streamlit Community Cloud.
# The dashboard itself is dashboard/app.py; this file only starts it, so the hosted link keeps working.
import os, runpy, sys

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard")
if D not in sys.path:
    sys.path.insert(0, D)
runpy.run_path(os.path.join(D, "app.py"), run_name="__main__")
