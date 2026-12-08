"""Wave 59 (R2): fn_804A6F8C matched; the unit's @N numbers brought to retail's.

The kept source (src/RenderWare/RpMultiTextureGameCube.c, all seven functions 0 rows, main.dol OK
with the unit Matching) has tables @95-97 and FLT_MAX / int-to-float @576 / @578, retail's
numbers. These variants start from it (rows: fn_804A6F8C's full rows unless another is named;
the other functions stay 0 unless named):

  no_gadget        : the unused GcnMaterialGeneratesTexCoords removed: 0 rows, @77-79 / @558-560
                     (every number retail's minus 18: the gadget's definition is exactly 18).
  gadget_in_8478   : fn_804A8478 calls the helper: fn_804A8478 13 rows (materialised result:
                     li 1 / b / li 0 / cmpwi / beq); fn_804A8120 the same way: 14 rows.
  for_loops        : the 16 index loops and two stream loops as `for`: 0 rows, @95 / @594
                     (+1 number per loop after the tables).
  no_size          : `data += stride * count; offset += stride * count;` in each strip block:
                     0 rows, @95 / @584 (the common subexpression costs 1 number per block).
  cast_narrow      : GcnListTriangle8/16 narrow v1/v2 with (u8)/(u16) casts instead of & 0xFF /
                     & 0xFFFF: 607 rows (register-blind 0), @N unchanged: the casts become
                     back-end temporaries and the saved registers move.
  count_per_block  : `u32 count` declared in each strip block: 343 rows (blind 0; the saved
                     registers move), @95 / @569 (7 numbers fewer).
  stride_helper_ptr: the stride loop as an inline writing through `u32 *stride`: 0 rows, but
                     @103 / @591, +8 before the tables and +7 after them (by value: 256 rows; the
                     uv loop as a helper: 207 rows by value, 7 rows through a pointer; both
                     helpers by value: @93, 282 rows).
Measured in build/t (one process per batch) before the kept form: m1 (for loops, no size, no
gadget) @77 / @584; + while loops @77 / @566; + size @77 / @558; + gadget @95 / @576.
"""
import os
import re

SCORE = ["fn_804A6F8C", "fn_804A6C74", "fn_804A6CDC", "fn_804A6E34", "fn_804A8120", "fn_804A8478"]

_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare",
                    "RpMultiTextureGameCube.c")
_TEXT = open(_SRC, encoding="utf-8").read()

_GADGET_START = "/* Whether a material's GameCube instance data generates texture coordinates"
_GADGET_END = "    return FALSE;\n}\n\n"


def _gadget():
    a = _TEXT.index(_GADGET_START)
    b = _TEXT.index(_GADGET_END, a) + len(_GADGET_END)
    return _TEXT[a:b]


def _for_loops():
    pairs = []
    for m in re.finditer(r"( *)i = 0;\n\1while \(i < count\) \{\n((?:\1    .*\n)*?)\1    i\+\+;\n\1\}\n",
                         _TEXT):
        ind, body = m.group(1), m.group(2)
        pairs.append((m.group(0), ind + "for (i = 0; i < count; i++) {\n" + body + ind + "}\n"))
    pairs.append(("    i = 2;\n    while (((u8 *)&instance->streams[i].info)[0] != 0xD) {\n        i++;\n    }\n",
                  "    for (i = 2; ((u8 *)&instance->streams[i].info)[0] != 0xD; i++) {\n    }\n"))
    pairs.append(("    i = 0;\n    while (i < instance->numStreams) {\n"
                  "        stride = ((u8 *)&instance->streams[i].info)[2] == 3 ? stride + 2 : stride + 1;\n"
                  "        i++;\n    }\n",
                  "    for (i = 0; i < instance->numStreams; i++) {\n"
                  "        stride = ((u8 *)&instance->streams[i].info)[2] == 3 ? stride + 2 : stride + 1;\n"
                  "    }\n"))
    return pairs


def _no_size():
    pairs = []
    for m in re.finditer(r"( *)u32 size;\n\n", _TEXT):
        pairs.append((m.group(0), ""))
    for m in re.finditer(r"( *)size = stride \* count;\n\1data \+= size;\n\1offset \+= size;\n", _TEXT):
        ind = m.group(1)
        pairs.append((m.group(0), ind + "data += stride * count;\n" + ind + "offset += stride * count;\n"))
    return pairs


def _cast_narrow():
    pairs = []
    for w, t in (("0xFF", "u8"), ("0xFFFF", "u16")):
        for v in ("v1", "v2"):
            for _ in range(2):
                pairs.append(("(%s & %s)" % (v, w), "(%s)%s" % (t, v)))
    return pairs


def _count_per_block():
    pairs = [("    u32 count;\n    u32 i;\n", "    u32 i;\n")]
    for m in re.finditer(r"( *)u32 size;\n\n\1offset \+= 3;\n\1count = ", _TEXT):
        ind = m.group(1)
        pairs.append((m.group(0), ind + "u32 size;\n" + ind + "u32 count;\n\n" + ind + "offset += 3;\n"
                      + ind + "count = "))
    return pairs


_LOOP_8478 = """        u8 *data = (u8 *)fn_804A90C8(mesh->material, 6);
        if (data != NULL) {
            u8 *instance = *(u8 **)(data + 0x30);
            if (instance != NULL && *(s32 *)instance == 6) {
                GcnMatInstanceBody *body = (GcnMatInstanceBody *)fn_804A60D0(instance);
                s32 j;
                for (j = 0; j < body->numTexGens; j++) {
                    GcnMatTexGen *texGen = &body->texGens[j];
                    if (texGen->src == 2 || texGen->src == 3 ||
                        (texGen->type >= 2 && texGen->type <= 9)) {
                        return TRUE;
                    }
                }
            }
        }
"""

_STRIDE_LOOP = ("    stride = 0;\n    i = 0;\n    while (i < instance->numStreams) {\n"
                "        stride = ((u8 *)&instance->streams[i].info)[2] == 3 ? stride + 2 : stride + 1;\n"
                "        i++;\n    }\n")
_STRIDE_HELPER = """/* The size of one vertex's indices in the display list. */
static inline void GcnVertexStride(RwGameCubeInstance *instance, u32 *stride) {
    u32 i;

    *stride = 0;
    for (i = 0; i < instance->numStreams; i++) {
        *stride = ((u8 *)&instance->streams[i].info)[2] == 3 ? *stride + 2 : *stride + 1;
    }
}

"""

REPL = {
    "no_gadget": [(_gadget(), "")],
    "gadget_in_8478": [(_LOOP_8478, "        if (GcnMaterialGeneratesTexCoords(mesh->material)) {\n"
                                    "            return TRUE;\n        }\n")],
    "for_loops": _for_loops(),
    "no_size": _no_size(),
    "cast_narrow": _cast_narrow(),
    "count_per_block": _count_per_block(),
    "stride_helper_ptr": [(_STRIDE_LOOP, "    GcnVertexStride(instance, &stride);\n"),
                          ("/* Sets the component sizes of tri's", _STRIDE_HELPER + "/* Sets the component sizes of tri's")],
}
