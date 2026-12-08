# Wave 58 C1: work redefined after p = work + 0x300 (a dead assignment kept by opt_dead_assignments
# off, on work's own register under opt_lifetimes off): add propagation finds p's base redefined.
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, pr, A280, FN, END = A.OLD, A.tail, A.d, A.pr, A.A280, A.FN, A.END
REPL = {}
for pk, ps in {"ld": ["opt_lifetimes", "opt_dead_assignments"], "d": ["opt_dead_assignments"], "lddc": ["opt_lifetimes", "opt_dead_assignments", "opt_dead_code"]}.items():
    for fk, f in {"wp": "work = p;", "w0": "work = 0;", "wn": "work = NULL;", "wq": "work += 0x300;"}.items():
        body = A280 + "        p = work + 0x300;\n        %s\n" % f
        if fk == "wq":
            body = A280 + "        work += 0x300;\n        p = work;\n"
        REPL[fk + "_" + pk] = d("p") + [(OLD, body + tail("p"))] + pr(ps)
SCORE = ["fn_803DE34C"]
