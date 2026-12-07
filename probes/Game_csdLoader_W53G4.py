"""Wave 53 (agent G4): InterpolateHermite with its keys through pointers to non-const (memory edges to the conversion's stores)."""
R = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
NN = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePQ34Chao3CSD4SKeyPQ34Chao3CSD4SKey"
N0 = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey"
N1 = "InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPQ34Chao3CSD4SKey"
SCORE = [(R, R), (R, NN), (R, N0), (R, N1)]
D = "void InterpolateHermite(float frame, CValue *out, const SKey *k0, const SKey *k1) {"
C = "        InterpolateHermite(frame, out, k0, k1);"
REPL = {
    "base": [],
    "nn": [(D, "void InterpolateHermite(float frame, CValue *out, SKey *k0, SKey *k1) {"), (C, "        InterpolateHermite(frame, out, (SKey *)k0, (SKey *)k1);")],
    "n0": [(D, "void InterpolateHermite(float frame, CValue *out, SKey *k0, const SKey *k1) {"), (C, "        InterpolateHermite(frame, out, (SKey *)k0, k1);")],
    "n1": [(D, "void InterpolateHermite(float frame, CValue *out, const SKey *k0, SKey *k1) {"), (C, "        InterpolateHermite(frame, out, k0, (SKey *)k1);")],
}
