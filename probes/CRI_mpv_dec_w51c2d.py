import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
B = _load('CRI_mpv_dec_w51c2b')
C = _load('CRI_mpv_dec_w51c2c')
REPL = {}
for g in ('g1', 'g2'):
    for d in ('d1', 'd2', 'd3', 'd4'):
        REPL[g + d] = C.REPL[g] + B.REPL[d]
SCORE = ["fn_803D9580"]
