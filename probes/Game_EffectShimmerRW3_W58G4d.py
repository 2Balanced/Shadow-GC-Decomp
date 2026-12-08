"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): RenderWare's render-state and Im2D calls
as macros (RenderWare's non-debug builds define RwRenderStateSet/Get and RwIm2DRenderPrimitive as
macros through the device's function pointers; Game/EffectRW3.h has inline stand-ins, whose
expansions each cost a label and argument temporaries in Draw's back end)."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
ANCHOR = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {"
INC = '#include "Game/MathConstants.h"\n'

M1 = ("#define RwRenderStateSet(state, value) \\\n"
      "    lbl_805F15B4->dOpenDevice.fpRenderStateSet((state), (void *)(value))\n"
      "#define RwIm2DRenderPrimitive(primType, vertices, count) \\\n"
      "    lbl_805F15B4->dOpenDevice.fpIm2DRenderPrimitive((primType), (vertices), (count))\n")
M1G = M1 + ("#define RwRenderStateGet(state, value) \\\n"
            "    lbl_805F15B4->dOpenDevice.fpRenderStateGet((state), (void *)(value))\n")
M2 = ("#define RwRenderStateSet(state, value) \\\n"
      "    (lbl_805F15B4->dOpenDevice.fpRenderStateSet((state), (void *)(value)))\n"
      "#define RwIm2DRenderPrimitive(primType, vertices, count) \\\n"
      "    (lbl_805F15B4->dOpenDevice.fpIm2DRenderPrimitive((primType), (vertices), (count)))\n")

REPL = {
    "base": [(DRAW, DRAW + " ")],
    "m_draw": [(ANCHOR, M1 + ANCHOR)],
    "m_draw_p": [(ANCHOR, M2 + ANCHOR)],
    "m_all": [(INC, INC + M1G)],
    "m_all_noget": [(INC, INC + M1)],
}
