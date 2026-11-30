# Wave 43: the files whose retail code holds hand-written assembly functions (RwMatrix: the
# multiply at 0x8047EBB8; RwV3d: the three transforms before the module close). An `asm` function
# switches MWCC's peephole pass off for the rest of its file (research notes, the runtime's
# __start.c and __ppc_eabi_init.cpp); the assembly stays unwritten here, so the pragma stands in
# for it from the assembly's place to the end of the file.
import os, sys
NL = chr(10)
unit = sys.argv[sys.argv.index("-u") + 1]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", unit + ".c"), encoding="utf-8").read()
ANCHORS = {
    "RenderWare/RwMatrix": ["/* RwMatrixOrthoNormalize. */", "void fn_8047EBA0(u32 *object) {"],
    "RenderWare/RwV3d": ["/* _rwVectorClose. */"],
}
SCORE = {
    "RenderWare/RwMatrix": ["fn_8047EBA0", "fn_8047ECB4", "fn_8047ECD4", "fn_8047EFC8", "fn_8047F0B0", "fn_8047F398",
                            "fn_8047F59C", "fn_8047F72C", "fn_8047F958", "fn_8047F994"],
    "RenderWare/RwV3d": ["fn_80482548", "fn_804825EC"],
}[unit]
REPL = {"asis": []}
for i, anc in enumerate(ANCHORS[unit]):
    assert anc in _src, anc
    REPL["peep_off_%d" % i] = [(anc, "#pragma peephole off" + NL + anc)]
    REPL["sched_off_%d" % i] = [(anc, "#pragma scheduling off" + NL + anc)]
    REPL["both_off_%d" % i] = [(anc, "#pragma peephole off" + NL + "#pragma scheduling off" + NL + anc)]
