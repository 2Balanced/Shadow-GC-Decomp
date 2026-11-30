"""Wave 44: TVehicleCarMove.cpp's Sweep. Retail keeps the loop's node in a register and stores a
copy on the stack for the vehicle's hit callback, which takes it by reference."""
SCORE = ["Sweep__FPQ27Vehicle12TVehicleBaseUlP5Vec3fP5Vec3fbPQ25boost19weak_ptr<8CharInfo>iPUlP5Vec3fP5Vec3ff"]
C = "                        vehicle->vf_0x40(node);\n"
REPL = {
    "base": [],
    "iter_temp": [(C, "                        vehicle->vf_0x40(UnkColliContactIter_8001EDFC(node).m_node);\n")],
    "iter_named": [(C, "                        UnkColliContactIter_8001EDFC touchedIt(node);\n                        vehicle->vf_0x40(touchedIt.m_node);\n")],
    "ptr_named": [(C, "                        UnkColliContactNode_800587A0 *touchedNode = node;\n                        vehicle->vf_0x40(touchedNode);\n")],
}
