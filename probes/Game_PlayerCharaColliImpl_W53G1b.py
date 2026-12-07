"""Wave 53 (agent G1): which part of fn_80098224's closing shape changes the unit's template instances
(the list's range insert and constructors, boost::bind's functor manager)."""
import os
_here = os.path.dirname(__file__)
_aff = os.path.join(_here, "..", "build", "t", "affected.txt")
SCORE = ["fn_80098224"] + (open(_aff).read().split("\n") if os.path.exists(_aff) else [])
PX = ("    PlayerBase *px = player->px;\n    float radius = World(px)->m_radius;\n", "    float radius = World(player->px)->m_radius;\n")
PF = ("    self = PlayerFilter(&filter);\n", "    self = &filter;\n")
PR = ("#pragma push\n#pragma opt_dead_assignments off\nextern \"C\" UnkCopyVector3_800091EC fn_80098224(", "extern \"C\" UnkCopyVector3_800091EC fn_80098224(")
PR2 = ("    return point;\n}\n#pragma pop\n", "    return point;\n}\n")
REPL = {"all": [], "no_px": [PX], "no_pf": [PF], "no_pragma": [PR, PR2]}
PRON = ("    return point;\n}\n#pragma pop\n", "    return point;\n}\n#pragma pop\n#pragma opt_dead_assignments on\n")
EB = 'extern "C" bool fn_80097EB0('
DC = 'extern "C" void fn_800984DC('
E9 = 'extern "C" float fn_800979E8('
REPL["on_after"] = [PRON]
REPL["only_EB0"] = [PR, PR2, (EB, "#pragma opt_dead_assignments off\n" + EB), ('extern "C" float fn_800979E8(', '#pragma opt_dead_assignments reset\nextern "C" float fn_800979E8(')]
REPL["only_4DC"] = [PR, PR2, (DC, "#pragma opt_dead_assignments off\n" + DC), ("/* The filter fn_80098224 passes", "#pragma opt_dead_assignments reset\n/* The filter fn_80098224 passes")]
# Where the pragma is read: inside the body (push after the brace, pop before the closing one).
OPEN = ("                                               const Vec3f *position) {\n    void *world;\n", "                                               const Vec3f *position) {\n#pragma push\n#pragma opt_dead_assignments off\n    void *world;\n")
CLOSE = ("    return point;\n}\n#pragma pop\n", "    return point;\n#pragma pop\n}\n")
REPL["inside"] = [PR, CLOSE, OPEN]
# Off only at the closing brace.
REPL["at_close"] = [PR, ("    return point;\n}\n#pragma pop\n", "    return point;\n#pragma push\n#pragma opt_dead_assignments off\n}\n#pragma pop\n")]
# The other instances explicitly instantiated before the function, outside the pragma.
INST = ("/* The constants of the attribute mask", "template void std::__list_imp<boost::shared_ptr<CharaColliBase> >::insert(\n    std::__list_imp<boost::shared_ptr<CharaColliBase> >::iterator, ColliderList::const_iterator,\n    ColliderList::const_iterator, std::__list_input_tag);\n\n/* The constants of the attribute mask")
REPL["inst4"] = [INST]
