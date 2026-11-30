"""Wave 45 (w2): RwFreeListAlloc (fn_8047FDB0), hill climb over function-scope declaration orders
(build/t/climb.py) with the list's end in a variable and the new block's first entry returned
directly (17 rows from sampled orders in RenderWare_RwFreeList_W45.py)."""
import os, re, importlib.util
_spec = importlib.util.spec_from_file_location("w45", os.path.join(os.path.dirname(__file__), "RenderWare_RwFreeList_W45.py"))
w45 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(w45)
SCORE = ["fn_8047FDB0"]
_src = w45._src
VAR = [1, 0, 1]
def make(order):
    return _src.replace(w45.OLD, w45.fn(order, w45.body2(*VAR)), 1)
START = ["skptenhmil", "tiemhspknl", "hkenpilstm"]
