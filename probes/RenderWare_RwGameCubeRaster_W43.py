"""Wave 43 (w5): the tiling copies fn_8049572C / fn_804959C0 (9 rows each in the source).

The 32-bit case's two tiled halves are two addresses (dst + at, dst + (at + 0x20)): retail stores
the first with sthx and adds the base again for the second, so it did not share dst + at. The
16-bit case of fn_804959C0 increments the tile before the line pointer (fn_8049572C the other way
round). Each variant here undoes one of those choices."""
SCORE = ["fn_8049572C", "fn_804959C0"]
S572 = ("                *(u16 *)(dst + at) = *(u16 *)(line + offset);\n"
        "                *(u16 *)(dst + (at + 0x20)) = *(u16 *)(line + offset + 2);\n")
S572_CSE = ("                *(u16 *)(dst + at) = *(u16 *)(line + offset);\n"
            "                *(u16 *)(dst + at + 0x20) = *(u16 *)(line + offset + 2);\n")
S59 = ("                *(u16 *)(line + offset) = *(u16 *)(src + at);\n"
       "                *(u16 *)(line + offset + 2) = *(u16 *)(src + (at + 0x20));\n")
S59_CSE = ("                *(u16 *)(line + offset) = *(u16 *)(src + at);\n"
           "                *(u16 *)(line + offset + 2) = *(u16 *)(src + at + 0x20);\n")
C16_59 = ("                memcpy(line, src + ((((rowBase + tile) << 4) + lineOffset) << 1), 8);\n"
          "                tile++;\n"
          "                line += 8;\n")
C16_59_SWAP = ("                memcpy(line, src + ((((rowBase + tile) << 4) + lineOffset) << 1), 8);\n"
               "                line += 8;\n"
               "                tile++;\n")
REPL = {
    "c32_shared_dst": [(S572, S572_CSE)],
    "c32_shared_src": [(S59, S59_CSE)],
    "c16_line_first": [(C16_59, C16_59_SWAP)],
}
