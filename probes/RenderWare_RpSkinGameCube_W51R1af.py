"""Wave 51 (R1): fn_8044F9E4: declaration orders of SkinFillIndices and SkinNumGeometryArrays
(volatile registers of the index set-up and the stream count), and the end sum's operand order."""
import itertools
SCORE = ["fn_8044F9E4"]
FI = ["    R2VertexDesc *format = VERTEX_DESC(geometry);\n", "    u8 numTexCoords = geometry->numTexCoordSets;\n", "    u32 n;\n", "    u32 flags = geometry->flags;\n", "    u32 i;\n"]
FIH = "static inline void SkinFillIndices(R2Geometry *geometry, u16 **idx, u16 **indices, u16 *slots) {\n"
NG = ["    u32 flags = geometry->flags;\n", "    u32 n = 1;\n", "    s32 i;\n"]
NGH = "static inline u32 SkinNumGeometryArrays(R2Geometry *geometry) {\n"
E = "    end = (u32)(instData + headerSize) + listsSize;\n"
REPL = {}
for p in itertools.permutations(range(5)):
    REPL["fi" + "".join(map(str, p))] = [(FIH + "".join(FI), FIH + "".join(FI[k] for k in p))]
for p in itertools.permutations(range(3)):
    REPL["ng" + "".join(map(str, p))] = [(NGH + "".join(NG), NGH + "".join(NG[k] for k in p))]
REPL["endsw"] = [(E, "    end = listsSize + (u32)(instData + headerSize);\n")]
