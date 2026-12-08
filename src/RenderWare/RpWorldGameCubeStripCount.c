/* RenderWare world plugin, GameCube: counting the strips of a triangle strip's index list,
 * 0x8046D8C8..0x8046DA24. fn_8046D8C8 counts the strips and strip vertices an index list becomes
 * once it is cut at its degenerate triangles; both instancing files (RpGeometryGameCubeInstance.c,
 * RpWorldSectorGameCubeInstance.c) and the skin plugin call it before they size and write a
 * display list with fn_8046E594 (RpWorldGameCubeDisplayList.c), whose fn_8046DA24 and fn_8046E3E0
 * cut the strips the same way. Names are inferred from behaviour.
 *
 * Source file (wave 58, R2): until wave 58 the first function of RpWorldGameCubeDisplayList.c.
 * With retail's code for fn_8046DA24 that file numbers its jump table @579 without this function
 * and @636 with it (retail @566): this function costs 53 compiler temporaries (@N numbers), more
 * than every equivalent spelling of the display-list functions can save, so retail compiled it in
 * another file. It has no data of its own and no @N names, so nothing places it further: it may as
 * well be the end of RpWorldSectorGameCubeInstance.c; kept as a unit of its own within this
 * range (probes/RenderWare_RpWorldGameCubeDisplayList_W58R2a.py .. W58R2o.py).
 *
 * Built as C with CodeWarrior GC 1.3.2, -O4,p, no stmw/lmw (cflags_rw_132). Matching.
 * Wave 43: no scoped optimizer pragma changes fn_8046D8C8 (probes/RenderWare_W43_pragmas.py,
 * RenderWare_RpWorldGameCubeDisplayList_W43.py: initialisation orders). */
#include <dolphin/types.h>

#define CLOSE_STRIP()            \
    do {                         \
        *numVertices += run + 2; \
        run = 0;                 \
        *numStrips += 1;         \
    } while (0)

/* Counts the strips and strip vertices a triangle strip's index list becomes once it is cut
 * at its degenerate triangles. With `swap` set a strip may only start on an even triangle, so
 * that its winding stays: an odd start takes one index more.
 * The indices are read by position (indices[i + k]), not through a moved pointer: the moved
 * pointer's copy, deleted after allocation, took the slot that retail gives the run's zero
 * (wave 52). */
void fn_8046D8C8(u16 *indices, u32 numIndices, s32 *numStrips, s32 *numVertices, s32 swap) {
    u32 run;
    u32 i;

    *numStrips = 0;
    *numVertices = 0;
    run = 0;
    for (i = 0; i < numIndices - 2; i++) {
        if (indices[i] != indices[i + 1] && indices[i] != indices[i + 2] && indices[i + 1] != indices[i + 2]) {
            if (run == 0 && (i & 1) && swap) {
                run = 2;
            } else {
                run++;
            }
        } else if (run != 0) {
            if (swap && i < numIndices - 3) {
                if (indices[i + 1] != indices[i + 2] && indices[i + 1] != indices[i + 3] &&
                    indices[i + 2] != indices[i + 3]) {
                    if (((i + 1) & 1) == 0) {
                        CLOSE_STRIP();
                    } else {
                        run++;
                    }
                } else {
                    CLOSE_STRIP();
                }
            } else {
                CLOSE_STRIP();
            }
        }
    }
    if (run != 0) {
        CLOSE_STRIP();
    }
}
