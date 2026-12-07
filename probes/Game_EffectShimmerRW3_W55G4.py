"""Wave 55 (agent G4): EffectShimmerRW3::Draw. Retail's conversion slots put (float)rect.w and
(float)rect.h (screenWidth/screenHeight) first (0x40, 0x48), ahead of the u/v conversions."""
SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
SW = "    float screenWidth = rect.w;\n    float screenHeight = rect.h;\n"
CALL = "    fn_80489DC4(raster, raster->parent, &rect);\n"
MV = [(SW, ""), (CALL, CALL + SW)]
REPL = {
    "base": [],
    "swfirst": MV,
}
