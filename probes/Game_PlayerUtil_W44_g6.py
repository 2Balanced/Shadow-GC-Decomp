"""Wave 44 (g6): fn_8009339C - the accessor each use of the player pointer goes through in the
last three statements (px, get(), operator->()). With dead assignments off (the unit's wave 43
shape) each form leaves different copies in front of the scheduler, which is what orders the
return slot's and the up vector's address (tools/shapesearch.py -m alt)."""
def acc(text, old="px"):
    return [text.replace("player->" + old, "player->get()"), text.replace("player->" + old, "player->operator->()")]
A1 = "    fn_800091D0(&Fields(player->px)->field_0x17C,\n"
A2 = "                &(const Vec3f &)fn_8040B67C(&Fields(player->px)->field_0x198,\n"
A3 = "    fn_8040C958(&Fields(player->px)->field_0x188);\n"
A4 = "    fn_8040C958(&Fields(player->px)->field_0x1D4);\n"
A5 = "    Fields(player->operator->())->field_0x198 =\n        fn_8040B228(&Fields(player->operator->())->field_0x188);\n"
ALTS = {
    "dst": (A1, acc(A1)),
    "tilt": (A2, acc(A2)),
    "n1": (A3, acc(A3)),
    "n2": (A4, acc(A4)),
    "prev": (A5, [A5.replace("player->operator->()", "player->get()"), A5.replace("player->operator->()", "player->px"),
                  "    Fields(player->operator->())->field_0x198 =\n        fn_8040B228(&Fields(player->get())->field_0x188);\n",
                  "    Fields(player->operator->())->field_0x198 =\n        fn_8040B228(&Fields(player->px)->field_0x188);\n"]),
}
ALTS_MODE = "cross"
