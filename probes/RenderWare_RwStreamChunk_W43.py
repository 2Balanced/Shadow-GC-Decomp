# Wave 43: RwStreamReadChunkHeaderInfo (fn_8047D94C): retail's inlined header reader keeps its
# constant loop and its null tests, as if the inlined code were not optimised again; the
# optimisation-level pragmas around the function.
import os
NL = chr(10)
SCORE = ["fn_8047D94C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwStreamChunk.c"), encoding="utf-8").read()
HEAD = "RwStream *fn_8047D94C(RwStream *stream, R5ChunkHeaderInfo *headerInfo) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
V = {
 "glob_off": ("#pragma global_optimizer off", "#pragma global_optimizer reset"),
 "lvl0": ("#pragma optimization_level 0", "#pragma optimization_level reset"),
 "lvl1": ("#pragma optimization_level 1", "#pragma optimization_level reset"),
 "lvl2": ("#pragma optimization_level 2", "#pragma optimization_level reset"),
 "lvl3": ("#pragma optimization_level 3", "#pragma optimization_level reset"),
 "lvl4": ("#pragma optimization_level 4", "#pragma optimization_level reset"),
 "bottomup": ("#pragma inline_bottom_up on", "#pragma inline_bottom_up reset"),
 "prop_off": ("#pragma opt_propagation off", "#pragma opt_propagation reset"),
 "dead_off": ("#pragma opt_dead_code off", "#pragma opt_dead_code reset"),
 "deadass_off": ("#pragma opt_dead_assignments off", "#pragma opt_dead_assignments reset"),
 "unroll_off": ("#pragma opt_unroll_loops off", "#pragma opt_unroll_loops reset"),
 "unroll_prop": ("#pragma opt_unroll_loops off" + NL + "#pragma opt_propagation off", "#pragma opt_propagation reset" + NL + "#pragma opt_unroll_loops reset"),
 "unroll_prop_dead": ("#pragma opt_unroll_loops off" + NL + "#pragma opt_propagation off" + NL + "#pragma opt_dead_code off", "#pragma opt_dead_code reset" + NL + "#pragma opt_propagation reset" + NL + "#pragma opt_unroll_loops reset"),
}
REPL = {"asis": []}
for k, (pre, post) in V.items():
    REPL[k] = [(OLD, pre + NL + OLD + post + NL)]
# the level of the header reader or of the conversion where they are defined
HEAD2 = "RwBool fn_8047CDB4(RwStream *stream, u32 *type, u32 *length, u32 *version, u32 *buildNum) {"
_a2 = _src.index(HEAD2)
_b2 = _src.index(NL + "}" + NL, _a2) + 3
OLD2 = _src[_a2:_b2]
HEAD3 = "void *fn_8047D254(void *mem, u32 size) {"
_a3 = _src.index(HEAD3)
_b3 = _src.index(NL + "}" + NL, _a3) + 3
OLD3 = _src[_a3:_b3]
SCORE = ["fn_8047D94C", "fn_8047CDB4", "fn_8047D254", "fn_8047CF50"]
for lvl in ("1", "2", "3"):
    REPL["hdr_lvl" + lvl] = [(OLD2, "#pragma optimization_level %s%s%s#pragma optimization_level reset%s" % (lvl, NL, OLD2, NL))]
    REPL["cnv_lvl" + lvl] = [(OLD3, "#pragma optimization_level %s%s%s#pragma optimization_level reset%s" % (lvl, NL, OLD3, NL))]
