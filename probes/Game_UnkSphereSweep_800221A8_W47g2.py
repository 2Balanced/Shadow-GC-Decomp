"""Wave 47 (g2): fn_800221A8. The allocator replay (float class) puts the radius in f31, 0.001f +
radius and the hoisted constant above the corners' saved contact once px/py/pz are numbered like
an inline function's locals (index ~100) instead of the function's own."""
SCORE = ["fn_800221A8"]
NL = chr(10)
BLK = ("            RwV3d edgeMove = *move;" + NL + "            float edgeDistance;" + NL + "            float edgeDistance2;" + NL +
       "            float px;" + NL + "            float py;" + NL + "            float pz;" + NL)
BLK2 = ("            RwV3d edgeMove = *move;" + NL + "            float edgeDistance;" + NL + "            float edgeDistance2;" + NL)
TOP = "    float mz;" + NL
REPL = {
    "p_top": [(BLK, BLK2), (TOP, TOP + "    float px;" + NL + "    float py;" + NL + "    float pz;" + NL)],
    "p_first": [(TOP, "    float px;" + NL + "    float py;" + NL + "    float pz;" + NL + TOP), (BLK, BLK2)],
    "p_before": [(BLK, "            float px;" + NL + "            float py;" + NL + "            float pz;" + NL + BLK2)],
    "p_rev": [(BLK, BLK2 + "            float pz;" + NL + "            float py;" + NL + "            float px;" + NL)],
}
REPL["base"] = []
