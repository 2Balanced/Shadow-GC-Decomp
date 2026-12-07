"""Wave 57 (R2): fn_8046E594 - the forms around the matching source (pprobe rows against retail;
@N of the jump table / double, retail @566/@568).
  src           0 rows, @566/@568
  ret_cast      rwToF32 as `return (f32)v;`: 0 rows, @565
  rw_all        rwToF32 (with its local) for POS and every TEX scale: 0 rows, @598 (an expansion of
                the local form costs 4 numbers, of `return (f32)v;` 3, its definition 3; casts none)
  tex0_fmt      TEX0's format through `format` too: 217 rows (6 register-blind), @567
  fmt_tex1      `format` in TEX1 only: propagated back into the call, 249 rows, @561
  attr_first    `attr` declared before `vtxOffset`: the two swap r31/r30, 46 rows
  init_apart    `vtxOffset = 3;` before the loop: 2 rows (retail sets attr first)
  scale_first   TEX1's scale into a float variable before the call: 0 rows, @566 (the same in all
                six blocks but assigned before the format: 237 rows)"""
SCORE = ["fn_8046E594"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8").read()
DEF = "static inline f32 rwToF32(s32 v) {\n    f32 f = v;\n    return f;\n}\n"
LOOP = "    for (attr = GX_VA_PNMTXIDX, vtxOffset = 3; attr < GX_VA_TEX7 + 1; attr++) {\n"
DECL = "    u32 vtxOffset;\n    u32 attr;\n"
T0 = ("                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatA >> 22) & 7, numIndices, vertexSize,\n"
      "                            rwToF32(1 << ((desc->vatA >> 25) & 0x1F)));\n")
T1 = ("                format = (desc->vatB >> 1) & 7;\n"
      "                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize,\n"
      "                            (f32)((1 << (desc->vatB >> 4)) & 0x1F));\n")
REPL = {"src": []}
REPL["ret_cast"] = [(DEF, "static inline f32 rwToF32(s32 v) {\n    return (f32)v;\n}\n")]
import re
def rw_all(t):
    t = t.replace("(f32)(1 << ((desc->vatA >> 4) & 0x1F))", "rwToF32(1 << ((desc->vatA >> 4) & 0x1F))")
    return re.sub(r"\(f32\)\(\(1 << ([^;]*)\) & 0x1F\)\);", r"rwToF32((1 << \1) & 0x1F));", t)
a = src.index("void fn_8046E594(RwGameCubeVtxDesc")
REPL["rw_all"] = [(src[a:], rw_all(src[a:]))]
REPL["tex0_fmt"] = [(T0, "                format = (desc->vatA >> 22) & 7;\n" + T0.replace("(desc->vatA >> 22) & 7", "format"))]
fn = src[a:]
fn1 = re.sub(r"                format = (\(desc->vat[BC] >> \d+\) & 7);\n(                fn_8046A270\(dst, \(const RwTexCoords \*\)indices\[attr\], )format",
             lambda m: m.group(2) + m.group(1), fn)
fn1 = fn1.replace(T1.replace("                format = (desc->vatB >> 1) & 7;\n", "").replace("format", "(desc->vatB >> 1) & 7"), T1)
REPL["fmt_tex1"] = [(fn, fn1)]
REPL["attr_first"] = [(DECL, "    u32 attr;\n    u32 vtxOffset;\n")]
REPL["init_apart"] = [(LOOP, "    vtxOffset = 3;\n    for (attr = GX_VA_PNMTXIDX; attr < GX_VA_TEX7 + 1; attr++) {\n")]
REPL["scale_first"] = [("    u32 format;\n", "    u32 format;\n    f32 scale;\n"),
                       (T1, "                scale = (f32)((1 << (desc->vatB >> 4)) & 0x1F);\n" + T1.replace("(f32)((1 << (desc->vatB >> 4)) & 0x1F)", "scale"))]
