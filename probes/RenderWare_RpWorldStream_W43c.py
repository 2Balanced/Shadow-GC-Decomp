r'''RenderWare/RpWorldStream.c (wave 43): common subexpressions off for the whole file.'''
I0 = "#include <dolphin/types.h>\n"
REPL = {"file_cse": [(I0, I0 + "#pragma opt_common_subs off\n")]}
import os, subprocess
_nm = subprocess.run([os.path.join("build", "binutils", "powerpc-eabi-nm.exe"), os.path.join("build", "GUPE8P", "obj", "RenderWare", "RpWorldStream.o")], capture_output=True, text=True).stdout
SCORE = [l.split()[2] for l in _nm.splitlines() if len(l.split()) == 3 and l.split()[1] in "Tt"]
