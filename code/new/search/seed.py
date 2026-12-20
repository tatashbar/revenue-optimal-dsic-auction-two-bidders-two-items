"""Initialize the optional field search in a clean directory."""
from pathlib import Path
from shutil import copyfile
if any(Path(f).exists() for f in ('iron36.npy','saved.npy','shift.npy')):
    raise RuntimeError("Use a fresh copy of the search directory")
copyfile("iron36-start.npy","iron36.npy")
