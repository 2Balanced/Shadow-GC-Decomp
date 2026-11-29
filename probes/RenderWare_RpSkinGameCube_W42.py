"""Wave 42, RenderWare/RpSkinGameCube: fn_80451E6C (RpSkinAtomicSetType) switch shapes."""
SCORE = ["fn_80451E6C"]
OLD = """    switch (mode) {
    case 1:
        record[11] = 1;
        value = 1;
        break;
    case 2:
        record[11] = 2;
        value = 2;
        break;
    default:"""
V = {
 "c0": """    switch (mode) {
    case 1:
        record[11] = 1;
        value = 1;
        break;
    case 2:
        record[11] = 2;
        value = 2;
        break;
    case 0:
    default:""",
 "c3": """    switch (mode) {
    case 1:
        record[11] = 1;
        value = 1;
        break;
    case 2:
        record[11] = 2;
        value = 2;
        break;
    case 3:
    default:""",
 "c03": """    switch (mode) {
    case 1:
        record[11] = 1;
        value = 1;
        break;
    case 2:
        record[11] = 2;
        value = 2;
        break;
    case 0:
    case 3:
    default:""",
 "r21": """    switch (mode) {
    case 2:
        record[11] = 2;
        value = 2;
        break;
    case 1:
        record[11] = 1;
        value = 1;
        break;
    default:""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
