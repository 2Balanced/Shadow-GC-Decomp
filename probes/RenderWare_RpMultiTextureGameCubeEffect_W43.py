"""Wave 43 (w5): fn_804A5F48: the aligned size sums."""
SCORE = ["fn_804A5F48"]
OLD = """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size = RWALIGN4(size + numTevStages * sizeof(GcnMatTevStage));
    size = RWALIGN4(size + numIndStages * sizeof(GcnMatIndStage));
    size = RWALIGN4(size + numC * sizeof(GcnMatElementC));
    size = RWALIGN4(size + numE * sizeof(GcnMatElementE));
"""
V = {
    "two": """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size += numTevStages * sizeof(GcnMatTevStage);
    size = RWALIGN4(size);
    size += numIndStages * sizeof(GcnMatIndStage);
    size = RWALIGN4(size);
    size += numC * sizeof(GcnMatElementC);
    size = RWALIGN4(size);
    size += numE * sizeof(GcnMatElementE);
    size = RWALIGN4(size);
""",
    "two0": """    size = sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen);
    size = RWALIGN4(size);
    size += numTevStages * sizeof(GcnMatTevStage);
    size = RWALIGN4(size);
    size += numIndStages * sizeof(GcnMatIndStage);
    size = RWALIGN4(size);
    size += numC * sizeof(GcnMatElementC);
    size = RWALIGN4(size);
    size += numE * sizeof(GcnMatElementE);
    size = RWALIGN4(size);
""",
    "tmp": """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    {
        u32 s;
        s = size + numTevStages * sizeof(GcnMatTevStage);
        size = RWALIGN4(s);
        s = size + numIndStages * sizeof(GcnMatIndStage);
        size = RWALIGN4(s);
        s = size + numC * sizeof(GcnMatElementC);
        size = RWALIGN4(s);
        s = size + numE * sizeof(GcnMatElementE);
        size = RWALIGN4(s);
    }
""",
    "order": """    size = RWALIGN4(sizeof(GcnMatInstance) + numTexGens * sizeof(GcnMatTexGen));
    size = RWALIGN4(numTevStages * sizeof(GcnMatTevStage) + size);
    size = RWALIGN4(numIndStages * sizeof(GcnMatIndStage) + size);
    size = RWALIGN4(numC * sizeof(GcnMatElementC) + size);
    size = RWALIGN4(numE * sizeof(GcnMatElementE) + size);
""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
REPL["two_cse"] = [(OLD, V["two"]), ("GcnMatInstance *fn_804A5F48(u32 numTevStages, u32 numTexGens, u32 numC, u32 numIndStages,\n                            u32 numE) {",
                    "#pragma opt_propagation off\nGcnMatInstance *fn_804A5F48(u32 numTevStages, u32 numTexGens, u32 numC, u32 numIndStages,\n                            u32 numE) {")]
