"""Wave 58 (R3): fn_804754F4's halving reading p[0]/p[1] again instead of x0/x1/y0/y1: the loads
are common with the chord test's, so CSE leaves copies in the halving block for the allocator to
delete (the trigger for scheduling it again after allocation, as retail's was)."""
SCORE = ["fn_804754F4"]
A = "            left[1].x = 0.5f * (x0 + x1);\n"
B = "            mid.x = 0.5f * (x1 + p[2].x);\n"
C = "            left[1].y = 0.5f * (y0 + y1);\n"
D = "            mid.y = 0.5f * (y1 + p[2].y);\n"
PA = "            left[1].x = 0.5f * (p[0].x + p[1].x);\n"
PB = "            mid.x = 0.5f * (p[1].x + p[2].x);\n"
PC = "            left[1].y = 0.5f * (p[0].y + p[1].y);\n"
PD = "            mid.y = 0.5f * (p[1].y + p[2].y);\n"
REPL = {
    "pall": [(A, PA), (B, PB), (C, PC), (D, PD)],
    "px": [(A, PA), (B, PB)],
    "py": [(C, PC), (D, PD)],
    "pl1": [(A, PA), (C, PC)],
    "pmid": [(B, PB), (D, PD)],
}
