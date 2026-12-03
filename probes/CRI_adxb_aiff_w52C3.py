import itertools
HEAD = """    tag = AIFF_RD32(hdr);
    size = AIFF_RD32(hdr + 4);
    size = AIFF_SWAP32(size);
    type = AIFF_RD32(hdr + 8);
"""
END = "    end = p + (size - 4);\n"
HEADS = {
 "h0": HEAD,
 "h1": """    tag = AIFF_RD32(hdr);
    size = AIFF_RD32(hdr + 4);
    type = AIFF_RD32(hdr + 8);
    size = AIFF_SWAP32(size);
""",
 "h2": """    size = AIFF_RD32(hdr + 4);
    tag = AIFF_RD32(hdr);
    size = AIFF_SWAP32(size);
    type = AIFF_RD32(hdr + 8);
""",
 "h3": """    type = AIFF_RD32(hdr + 8);
    size = AIFF_RD32(hdr + 4);
    size = AIFF_SWAP32(size);
    tag = AIFF_RD32(hdr);
""",
 "h4": """    tag = AIFF_RD32(hdr);
    type = AIFF_RD32(hdr + 8);
    size = AIFF_RD32(hdr + 4);
    size = AIFF_SWAP32(size);
""",
}
ENDS = {"e0": END, "e1": "    size -= 4;\n    end = p + size;\n", "e2": "    end = p;\n    end += size - 4;\n"}
REPL = {}
for (a, av), (b, bv) in itertools.product(HEADS.items(), ENDS.items()):
    REPL[a + b] = [(HEAD, av), (END, bv)]
SCORE = ["fn_803B90A4"]
