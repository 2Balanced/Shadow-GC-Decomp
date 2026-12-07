"""Wave 53 (R3): fn_8049572C 32-bit row set-up, `li offset,0` first: the zero copied from a
declared zero under opt_propagation off (the li frees the copy in the first pass; the copy is
coalesced and deleted), with line before lineOffset."""
SCORE = ["fn_8049572C"]
A = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
"""
D = "        RwInt32 at;\n"
FN = "void fn_8049572C(u8 *dst"
END = """    case 24:
    default:
        RW_ERROR(0x8000000C);
        break;
    }
}
"""
RLN = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"
RNL = "            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n"
REPL = {}
for pk, prs in (("np", []), ("pp", ["opt_propagation"]), ("pl", ["opt_lifetimes"]), ("ppl", ["opt_propagation", "opt_lifetimes"])):
    pre = "".join("#pragma %s off\n" % p for p in prs)
    post = "".join("#pragma %s reset\n" % p for p in prs)
    for mk, m in (("ln", RLN), ("nl", RNL)):
        for zk, (decl, z0, oz) in {
            "z": ("        RwInt32 zero;\n", "            zero = 0;\n", "            offset = zero;\n"),
            "zt": ("", "            tileOffset = 0;\n", "            offset = tileOffset;\n"),
            "zo": ("", "            offset = 0;\n", "            tileOffset = offset;\n"),
        }.items():
            body = z0 + oz + "            rowBase = tilesPerRow * (y >> 2);\n" + m
            if zk == "z":
                body += "            tileOffset = 0;\n"
            r = [(A, body), (D, D + decl)]
            if pre:
                r += [(FN, pre + FN)]
            REPL["%s_%s_%s" % (pk, mk, zk)] = r
