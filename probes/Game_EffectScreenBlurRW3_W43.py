"""Wave 43: UnkScreenBlur_8042DA00::Draw under scoped pragmas."""
SCORE = ["Draw__22UnkScreenBlur_8042DA00Fv"]
_src = open("src/Game/EffectScreenBlurRW3.cpp", encoding="utf-8").read()
F = "void UnkScreenBlur_8042DA00::Draw() {\n"
_s = _src.index(F)
_e = _src.index("\n}\n", _s) + 3
FN = _src[_s:_e]
REPL = {"base": []}
for p in ("scheduling", "opt_propagation", "opt_common_subs", "opt_lifetimes", "peephole", "opt_dead_assignments"):
    REPL[p] = [(FN, "#pragma push\n#pragma " + p + " off\n" + FN + "#pragma pop\n")]
UV = """    RwV2d_8042DA00 u = {(0.5f + x) / (u32)screen->width, (0.5f + (x + width)) / (u32)screen->width};
    RwV2d_8042DA00 v = {(0.5f + y) / (u32)screen->height,
                        (0.5f + (y + height)) / (u32)screen->height};
"""
assert UV in FN
INL = """inline RwV2d_8042DA00 UVRange_(s32 offset, s32 size, u32 total) {
    RwV2d_8042DA00 r = {(0.5f + offset) / total, (0.5f + (offset + size)) / total};
    return r;
}

"""
REPL["inl_uv"] = [(FN, INL + FN.replace(UV, "    RwV2d_8042DA00 u = UVRange_(x, width, screen->width);\n    RwV2d_8042DA00 v = UVRange_(y, height, screen->height);\n"))]
INL2 = """inline float UVAt_(s32 offset, u32 total) {
    return (0.5f + offset) / total;
}

"""
REPL["inl_uvat"] = [(FN, INL2 + FN.replace(UV, "    RwV2d_8042DA00 u = {UVAt_(x, screen->width), UVAt_(x + width, screen->width)};\n    RwV2d_8042DA00 v = {UVAt_(y, screen->height), UVAt_(y + height, screen->height)};\n"))]
