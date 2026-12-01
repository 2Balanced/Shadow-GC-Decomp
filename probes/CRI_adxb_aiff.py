import itertools
NL = chr(10)
R32 = "#define AIFF_RD32(p) ((p)[0] | ((p)[1] << 8) | ((p)[2] << 16) | ((p)[3] << 24))"
RB = "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (p)[0])"
R32S = {
 "a": R32,
 "b": "#define AIFF_RD32(p) (((p)[3] << 24) | ((p)[2] << 16) | ((p)[1] << 8) | (p)[0])",
 "c": "#define AIFF_RD32(p) (((p)[0] | ((p)[1] << 8)) | (((p)[2] << 16) | ((p)[3] << 24)))",
 "d": "#define AIFF_RD32(p) ((p)[0] | ((p)[1] << 8 | ((p)[2] << 16 | (p)[3] << 24)))",
 "e": "#define AIFF_RD32(p) ((u32)(p)[0] | ((u32)(p)[1] << 8) | ((u32)(p)[2] << 16) | ((u32)(p)[3] << 24))",
 "f": "#define AIFF_RD32(p) (((((((p)[3] << 8) | (p)[2]) << 8) | (p)[1]) << 8) | (p)[0])",
}
RBS = {"0": RB, "1": "#define AIFF_RD16B(p) ((p)[0] | ((u16)(p)[1] << 8))"}
END = "    end = p + (size - 4);"
ENDS = {"x": END, "y": "    end = p + size - 4;"}
REPL = {}
for (a, av), (b, bv), (c, cv) in itertools.product(R32S.items(), RBS.items(), ENDS.items()):
    REPL[a + b + c] = [(R32, av), (RB, bv), (END, cv)]
SCORE = ["fn_803B90A4"]
