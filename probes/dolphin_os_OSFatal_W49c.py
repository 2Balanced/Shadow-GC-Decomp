"""Wave 49 (agent s1), round 3: a what-if replay of the traced graph gives retail's clear loop
(induction value r5) when the induction value is the node made late, at counter-loop conversion
(v191), not the early copy v73 it is coalesced into. Shapes that change how 24 * (i / 8) is
formed."""
SCORE = ["ScreenReport"]
J = "            j = 24 * (i / 8) + (i % 8);\n"
REPL = {
    "split_add": [(J, "            j = i % 8;\n            j += 24 * (i / 8);\n")],
    "split_mul": [(J, "            j = i / 8;\n            j = 24 * j + (i % 8);\n")],
    "split_mul2": [(J, "            j = i / 8 * 24;\n            j += i % 8;\n")],
    "j3": [(J, "            j = 8 * (i / 8) * 3 + (i % 8);\n")],
    "j_sub": [(J, "            j = i + 16 * (i / 8);\n")],
    "j_sub2": [(J, "            j = 16 * (i / 8) + i;\n")],
    "j_and": [(J, "            j = 3 * (i & ~7) + (i & 7);\n")],
    "j_mul": [(J, "            j = (i / 8) * 24 + i % 8;\n")],
}
