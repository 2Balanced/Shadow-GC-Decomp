"""Wave 52 (agent G5): fn_8043C89C declaration orders after the caller's data became int again."""
import itertools
SCORE = ["fn_8043C89C"]
SRC = open('src/Game/gcaxSndVoice.c', encoding="utf-8").read()
a = SRC.index("void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, int data) {\n") 
a = SRC.index("\n", a) + 1
b = SRC.index("    node = NULL;", a)
OLD = SRC[a:b]
DECL = {
 "node": "GcaxListNode *node;", "layerCount": "int layerCount;", "first": "u8 *first;", "i": "int i;",
 "layers": "GcaxLayer *layers;", "regionCount": "int regionCount;", "j": "int j;",
 "programs": "GcaxTableRef *programs;", "next": "GcaxListNode *next;", "regions": "GcaxRegion *regions;",
 "table": "GcaxProgramBank *table;", "regionRef": "GcaxTableRef regionRef;", "layerRef": "GcaxTableRef layerRef;",
 "region": "GcaxRegion *region;", "layer": "GcaxLayer *layer;"}
def order(names):
    return "".join("    %s\n" % DECL[n] for n in names)
REST = ["layers", "regions", "node", "layer", "next", "programs", "regionRef", "layerRef"]
BASE = ["region", "table", "first", "layerCount", "i", "regionCount", "j"]
REPL = {}
REPL["retail"] = [(OLD, order(BASE + REST))]
REPL["retailrev"] = [(OLD, order(BASE + REST[::-1]))]
REPL["restfirst"] = [(OLD, order(REST + BASE))]
REPL["restfirstrev"] = [(OLD, order(REST[::-1] + BASE))]
REPL["base"] = []
