"""cftcnv wave 62 (C8): fn_804091B4.  Built on W61C5f's all-variable model (gen(order)).
Question: retail spills one value more than GC/2.7 does here (y) and never uses r14 (stmw r15),
which reads as K = 28 in round 0 (34 virtual nodes, 27 free colours -> 7 spills).  Does an asm
statement naming r14 take it out of the allocator without making it a saved register?"""
import os
_W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W61C5f.py")
_g = {"__file__": _W}
exec(open(_W).read(), _g)
F, gen, ORD_R, CUR, TEMPS, ANN1 = _g["F"], _g["gen"], _g["ORD_R"], _g["CUR"], _g["TEMPS"], _g["ANN1"]
SCORE = ["fn_804091B4"]
OZ = ORD_R + ["zero", "g", "q", "g2"]
def addhead(s, text):
    a = "    ut = tbl + 0x100;\n"
    assert s.count(a) == 1
    return s.replace(a, text + a)
REPL = {"base": []}
REPL["or_zgq"] = [(F, gen(OZ))]
REPL["r14mr"] = [(F, addhead(gen(OZ), "    asm {\n        mr r14, r14\n    }\n"))]
# A file-scope global register variable on r14 (CW: `storage_class type name asm("rN");`): r14 is
# then outside every function's colouring (0x4D0800 starts the callee-saved list above it) and is
# never saved.
INC = '#include "CRI/c8.h"\n'
def greg(decl):
    return (INC, INC + decl)
REPL["g14r"] = [(F, gen(OZ)), greg('register Sint32 cft_r14 asm("r14");\n')]
REPL["g14s"] = [(F, gen(OZ)), greg('static Sint32 cft_r14 asm("r14");\n')]
REPL["g14e"] = [(F, gen(OZ)), greg('extern Sint32 cft_r14 asm("r14");\n')]
# the same declaration placed just before fn_804091B4 (after code for the earlier functions exists)
PRAG = "#pragma optimizewithasm off\nvoid fn_804091B4("
def greg_mid(decl):
    return (PRAG, decl + PRAG)
REPL["g14e_mid"] = [(F, gen(OZ)), greg_mid('extern Sint32 cft_r14 asm("r14");\n')]
# the declaration alone on the current source (effect on the other functions)
REPL["g14e_only"] = [greg('extern Sint32 cft_r14 asm("r14");\n')]
# diagnostic for fn_8040977C (C5's function, not edited here): C5's 48-row lead with the declaration
_W5 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W61C5h.py")
_g5 = {"__file__": _W5}
exec(open(_W5).read(), _g5)
REPL["g14e_loops48"] = [(_g5["F"], _g5["LOOPS48"]), greg('extern Sint32 cft_r14 asm("r14");\n')]
REPL["loops48"] = [(_g5["F"], _g5["LOOPS48"])]
G14 = greg('extern Sint32 cft_r14 asm("r14");\n')
# C5's annealed order (W61C5f ANN1: found on the graph with y's node dropped) with r14 reserved
REPL["g14e_ann1"] = [(F, gen(ANN1)), G14]
REPL["g14e_cur"] = [(F, gen(CUR + TEMPS + ["g", "q", "g2"])), G14]
# Results (rows of fn_804091B4 by pprobe; retail has 370 instructions; base 133 with 365):
#   base 133 (365).  or_zgq 230 (366): round 0 colours y and spills the other six; y gets r14.
#   r14mr 235 (370): naming r14 in an asm statement takes it out of the allocator (7 spills, y one
#     of them, mr r14, r14 itself deleted) but a named callee-saved register is always saved
#     (0x4CFE10 extends the save count for every state-1 register): stmw r14.  Dead end.
#   g14r 233, g14s 233 (both also emit a 4-byte .bss object cft_r14: would break .bss), g14e 233:
#     extern global register r14 (no object).  0x4D0800 builds the save list from above the
#     highest global register, so r14 is neither coloured nor saved: K = 28, round 0 spills
#     exactly retail's seven (bh, bw, y, cpw*2, ypw*12, cpw*4, skip*64), 370 instructions, stmw r15,
#     retail's slots for the four products (20..32).  Registers all differ (order not tuned).
#   g14e_mid: build error "cannot declare global register variables after code has been
#     generated" - the declaration must come before the file's first function (outside this
#     function's edit range: the header/C5's region).
#   g14e_only 130 (367): the declaration alone on the current source (stmw r15; fn_8040977C 165 to
#     156 by build/t/allfn.py's row count, the other six functions unchanged).
#   loops48 133 / fn_8040977C 50 (allfn); g14e_loops48 130 / fn_8040977C 190: C5's lead is tuned to
#     K = 29 and does not carry over.
#   g14e_ann1 235, g14e_cur 234 (both 370).
# Why g14e cannot reach retail (build/t/try2.py, try3.py on g14e_cur's traced final round, which
# the simulation replays exactly): a global register is live everywhere, so every node also has
# r14 as a physical neighbour.  The 27 values left in registers form a clique; each has degree
# 26 + r1 + r5 + r14 (+ r0 for rA operands) = 29..31 >= K = 28, so simplify stalls and pushes the
# cheapest by cost/degree, u and v (cost 57: one def outside the row loop, one in it, three uses),
# which are then coloured last and get r15/r16.  Retail has u r10, v r11 among the first ten
# colours (volatiles r0, r3.., then r31 down), so retail's last round is K = 29 with r14 free;
# with K = 28 in the last round (any mechanism: 26 + r1 + r5 = 28 is already not < 28) u and v
# always lose.  In the model (classic optimistic colouring, failures = clique - 28, survivor =
# the last cost push) one extra round-0 node that interferes with the clique makes the survivor
# (not y) take r14 and keeps it in round 1; so retail's one extra spill needs a node that exists
# in round 0 and is gone in round 1 without a stack slot, or a register reserved for round 0
# only.  0x5087B0 (assigncolors) restores state and count from the backup each round and K is
# counted (0x4FE3D0) at the start of every simplify, so no K difference between rounds was found.
# Best lead by name: g14e (retail's spill set, frame and stmw r15 in the all-variable model;
# blocked by the u/v cost push above).  Not applied: contrived, does not match, and the
# declaration would sit outside fn_804091B4.
