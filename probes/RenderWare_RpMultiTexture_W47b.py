"""Wave 47 (r3): fn_804A9914: the effect read from the stream in a variable of its own (retail keeps
it in r31 with the type entry, after the name dies), declared in each position."""
import os, itertools
SCORE = ["fn_804A9914"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpMultiTexture.c"), encoding="utf-8").read()
SIG = "MTEffect *fn_804A9914(const char *name) {\n"
_a = _src.index(SIG); _e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
TAILK = "    if (!fn_8047CF50(stream, 1, NULL, NULL)"
_t = FN.index(TAILK)
HEAD, TAIL = FN[:_t], FN[_t:]
TAIL2 = TAIL.replace("effect", "loaded")
DECLS = ["    u32 length;\n", "    u32 version;\n", "    u32 type;\n", "    MTChunkHeader header;\n",
         "    u8 *globals = MTGLOBALSBASE();\n",
         "    MTEffectDict *current = *(MTEffectDict **)(globals + 8);\n",
         "    MTEffect *effect = NULL;\n", "    RwStream *stream;\n", "    MTEffectType *entry;\n"]
blk = "".join(DECLS)
assert blk in HEAD
REPL = {}
NEW = "    MTEffect *loaded;\n"
base = HEAD + TAIL2
for pos in range(len(DECLS) + 1):
    d = DECLS[:pos] + [NEW] + DECLS[pos:]
    REPL["pos%d" % pos] = [(FN, base.replace(blk, "".join(d)))]
# the tail in a block of its own with its own locals
