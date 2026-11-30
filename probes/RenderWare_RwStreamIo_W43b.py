# Wave 43: RwStreamOpen (fn_80481368): the order of the inlined initialiser's parameters.
import itertools
SIG = """static inline RwStream *StreamInitialize(RwStream *stream, RwBool rwOwned, s32 type, s32 accessType,
                                  const void *data) {"""
CALL = "StreamInitialize(stream, TRUE, type, accessType, data)"
P = {"s": ("RwStream *stream", "stream"), "o": ("RwBool rwOwned", "TRUE"), "t": ("s32 type", "type"),
     "a": ("s32 accessType", "accessType"), "d": ("const void *data", "data")}
REPL = {}
for perm in itertools.permutations("sotad"):
    sig = "static inline RwStream *StreamInitialize(" + ", ".join(P[k][0] for k in perm) + ") {"
    call = "StreamInitialize(" + ", ".join(P[k][1] for k in perm) + ")"
    REPL["p_" + "".join(perm)] = [(SIG, sig), (CALL, call)]
SCORE = ["fn_80481368"]
