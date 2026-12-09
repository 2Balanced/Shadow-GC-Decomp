"""Wave 60 (agent G4): Draw, variants relative to the source as first applied in wave 60 (W60G4c
c1_perm_t with comments: 109 rows, 915 instructions). The tables W60G4a-c are relative to the
wave-59 source and no longer apply to src as it is. Applied in the end: nocse (115 rows, 13
blind, 915 instructions): the in-place u[1] - u[0] costs Draw 2 @N names of its own.
Results (rows / blind / instructions): applied (the first form) 109/13/915, nocse 115/13/915,
c1back 133/10/914, nocse_c1back 139/10/914. After the final edit src = nocse, so "applied" and
"nocse" anchors no longer apply as written."""

QUNEW = ("""        /* Not the original's code: the same value as uRange, written in place here only. The second
         * occurrence makes the front end share u[1] - u[0] as a common subexpression, which
         * numbers uRange's value above the hoisted loads (f31, retail's register; as a plain
         * local it is f29). It adds two @N names ahead of Draw's first constant (toward retail's
         * count: the file is short of retail there). */
        m_quad[q].u = (u[1] - u[0]) * (qx / rect.w) + u[0];
""", """        m_quad[q].u = uRange * (qx / rect.w) + u[0];
""")
REPL = {
    "applied": [],
    # without the in-place u[1] - u[0]: its common subexpression costs 2 @N names inside Draw
    "nocse": [QUNEW],
}
import os
_a = {"__file__": os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W60G4a.py")}
exec(open(os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W60G4a.py")).read(), _a)
SCORE = _a["SCORE"]
# case 1's floats back in their wave-59 places (amplitude after the root, the rest where assigned):
# 914 instructions, without the fmr the C-style order leaves
C1BACK = [("""                    /* C style, in the order that numbers them as retail colours them (py above
                     * fx/fy, falloff above falloffY, amplitude lowest). */
                    float root;
                    float py;
                    float fx;
                    float fy;
                    float falloff;
                    float falloffY;
                    float amplitude;
""", ""),
          ("                    root = fn_8000FEE4(", "                    float root = fn_8000FEE4("),
          ("""                                       m_points[offset].y * m_points[offset].y);
                    if ((s32)field_0x13C == 0) {""", """                                       m_points[offset].y * m_points[offset].y);
                    float amplitude;
                    if ((s32)field_0x13C == 0) {"""),
          ("                    fx = m_points", "                    float fx = m_points"),
          ("                    fy = m_points", "                    float fy = m_points"),
          ("                    falloffY = 1.0f", "                    float falloffY = 1.0f"),
          ("                    falloff = falloffX", "                    float falloff = falloffX"),
          ("                    py = scale", "                    float py = scale")]
REPL.update({
    "nocse_c1back": [QUNEW] + C1BACK,
    "c1back": C1BACK,
})
