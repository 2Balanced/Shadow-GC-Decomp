"""Wave 60 (C3): fn_803C4ADC, direct-index form: spellings of the table read (which operand of
the indexed load the address is; the address used as rA gets an interference edge with r0)."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_W60C3.py"), encoding="utf-8").read())
SP = {
    "sub": "lbl_80515A00[%s & 0xF]",
    "rev": "(%s & 0xF)[lbl_80515A00]",
    "add": "*(lbl_80515A00 + (%s & 0xF))",
    "radd": "*((%s & 0xF) + lbl_80515A00)",
    "chr": "*(const s32 *)((const char *)lbl_80515A00 + (%s & 0xF) * 4)",
    "rchr": "*(const s32 *)((%s & 0xF) * 4 + (const char *)lbl_80515A00)",
    "u32": "*(const s32 *)((u32)lbl_80515A00 + ((%s & 0xF) << 2))",
    "ru32": "*(const s32 *)(((%s & 0xF) << 2) + (u32)lbl_80515A00)",
}
def spell(sp):
    def f(rest):
        for v in ("dL", "dR"):
            rest = rest.replace("lbl_80515A00[%s & 0xF]" % v, SP[sp] % v)
        return rest
    return f
REPL = {"base": [(OFN, OFN)]}
for k in SP:
    REPL["sp_" + k] = [(OFN, make(B, "direct", None, spell(k)))]
# RESULTS (wave 60): best 31 (= the plain direct form); the u32 index puts the table address in rB of lwzx.
