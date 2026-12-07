/* RenderWare 3.7 PowerPipe: pipelines (0x8049B0CC..0x8049D407). The pipeline module's open and
 * close (an engine plugin: the global RxHeap and the pipeline free list), packets, RxPipelineExecute,
 * RxPipelineCreate and its destruction, the temporary memory the unlocking pass allocates from,
 * the node set-up of locked pipelines, RxLockedPipeUnlock, RxPipelineFindNodeByName,
 * RxLockedPipeAddFragment and RxLockedPipeAddPath.
 * The file owns the module's settings and the temporary memory's bounds (.sdata 0x805EDF48..
 * 0x805EDF5F), the execution context and the free list's record (.bss 0x805E3260..0x805E329F) and
 * the module's globals offset, heap and open flag (.sbss 0x805F1690..0x805F169F).
 *
 * Built as C with the driver's flags plus deferred inlining: retail emits these functions in the
 * reverse of their definition order and lays the .bss out in the reverse of its definition order
 * (the execution context, used by fn_8049B674, sits before the free list fn_8049B258 creates,
 * which only deferred code generation gives within one file), so the definitions below stand in
 * reverse address order.
 *
 * Boundary: the requirements-list helpers fn_8049D408..fn_8049D4FC that used to end this file are
 * the start of the dependency chase, RenderWare/RxDependencyChase.c (wave 42): they are called and
 * expanded only there.
 *
 * Names are inferred from behaviour.
 * Wave 42: written fn_8049D0D0 (RxLockedPipeAddFragment, matches: the varargs walk with
 * the toolchain's own va_list), fn_8049CCB8 (RxPipelineLock, 9 rows), fn_8049BA30 (the node block
 * copy, 7 rows) and fn_8049B350 (node destroy, 32 rows); probes/RenderWare_RwPowerPipe.py keeps
 * the shapes tried.
 * Wave 43: written fn_8049BDF0 (the topological sort's visit, matches) and fn_8049C1E0
 * (RxLockedPipeUnlock, 43 rows, register numbers only; it expands fn_8049B9A4, which therefore has
 * automatic inlining on, and the sort and node block grow as inline functions);
 * probes/RenderWare_RwPowerPipe_W43*.py.
 * Wave 44 (probes/RenderWare_RwPowerPipe_W44*.py) matched fn_8049BA30 and fn_8049CCB8 (the node
 * offset of their loops as a variable of its own, declared and stepped next to the counter: the
 * lever of RxDependencyChase's fn_8049D934), fn_8049B674 (the context's address formed behind the
 * heap reset, and the node body's zero result stored itself) and fn_8049BC4C (the outputs address
 * in two steps and walked by the fill loop, the sort data's address in three).
 * Wave 47 (r1): the two temporary-memory allocators fn_8049B8BC and fn_8049B92C match: their
 * out-of-memory error passes the size (`_rwerror(E_RW_NOMEM, size)`, RW_ERROR_STRING here), so
 * the aligned size stays live in r4 as the second argument of the variadic call, which is what
 * kept the restored stack pointer and the stack's address out of r4 and r5 in retail.
 * fn_8049B350 went from 33 rows to 14 under `#pragma opt_propagation off`: the index's pointer
 * difference in a signed local copied to the unsigned index (retail's `mr r31,r6`), the node
 * block's and the sort data's bases formed in two steps, and the outputs walk with its node
 * offset as a variable of its own; left are the first copy loop's counter and cursor (r28/r27 in
 * retail, the other way round here) and the output walk's offsets, which propagation off
 * initialises from the counters (`mulli`/`slwi`) where retail starts them at zero.
 * Wave 49 (r1, probes/RenderWare_RwPowerPipe_W49*.py, tools/alloctrace.py + tools/colsim.py):
 * fn_8049B350 14 rows to 3. A declaration climb put `i` after `src` (colsim: the first copy
 * loop's counter numbered below its cursor), and the output walk is written plainly
 * (`pipeline->nodes[k].outputs[j]`) with a counter `k` of its own declared just ahead of `j`
 * (colsim: the walk's counter numbered just above `j`), which gives every register. Left: retail
 * starts the walk's strength-reduced node offset with `mr r6,r8` (a copy of the zeroed counter)
 * and the output offset with `li r5,0`; under propagation off GC/2.7 writes `mulli r6,r8,40` and
 * `slwi r5,r9,2`, with it on `li`/`li` (and loses the index copy), and an explicit offset
 * variable is constant-folded to `li` in every spelling, type and pragma tried (about 70).
 * fn_8049C1E0: colsim wants the temporary size's second web numbered with the back end's
 * temporaries (after the cluster products) plus three more renumberings; a variable of its own,
 * the sums moved into the comparison or behind the block-size loop, and `+=` forms do not.
 * Wave 50 (R1, probes/RenderWare_RwPowerPipe_W50*.py): fn_8049B350 matches with propagation on:
 * a test unit showed a REUSED counter's zero copied into the strength-reduced offset (mr) where a
 * counter of its own gives li, so the output walk counts with `i`; the index copy survives
 * propagation when it is made before a test that reads the difference; the output is read
 * without a local. fn_8049C1E0: autowant lists 11 nodes (the temporary size's second web r22 for
 * retail's r7, the block size r7 for r11, the *36 product r12 for r22, the final size r25 for r24).
 * Wave 52 (R1): a colsim pair search (the wrong nodes and their neighbours renumbered two at a
 * time) gets no closer than 6 wrong nodes (v63 after v184 plus v141 first); it needs several
 * renumberings at once.
 * Wave 53 (R1): fn_8049C1E0 43 -> 19 rows (see the notes there).
 * Wave 54 (R1, probes/RenderWare_RwPowerPipe_W54R1*.py): fn_8049C1E0 stays at 19 rows; a new
 * lead is recorded there.
 * Wave 55 (R1, probes/RenderWare_RwPowerPipe_W55R1*.py): fn_8049C1E0 stays at 19 rows; see there.
 * NonMatching: fn_8049C1E0 (19 rows, register numbers only); see the notes there. */
#include <dolphin/types.h>
#include "Game/rw/r7.h"

void *memset(void *dst, int c, unsigned long n);
void *memcpy(void *dst, const void *src, unsigned long n);

extern RwDlGlobals *lbl_805F15B4;  /* RwEngineInstance */

void *fn_8049F168(RwUInt32 size);  /* RxHeapCreate */
void fn_8049F0CC(void *heap);      /* RxHeapDestroy */
void fn_8049EA2C(void *heap, void *block); /* RxHeapFree */
void fn_8049ECFC(void *heap);      /* RxHeapReset */
void fn_8049F2A4(void *vector);    /* RxRenderStateVectorSetDefaultRenderStateVector */
void *fn_8047FC04(RwInt32 size, RwInt32 entries, RwInt32 align, RwInt32 blocks, void *freeList,
                  RwUInt32 hint);  /* RwFreeListCreateAndPreallocateSpace */
void fn_8047FCDC(void *freeList);  /* RwFreeListDestroy */
RwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline);
RwBool fn_8049BC4C(RwDlPipeline *pipeline, RwDlPipelineNode *node, RwDlNodeDefinition *nodeDef);
RwBool fn_8049BA30(RwDlPipeline *dst, RwDlPipeline *src);
RwDlPipeline *fn_8049D368(RwDlPipeline *pipeline, RwUInt32 *index, RwDlPipelineNode *node);

typedef void (*RwDlNodeTerm)(RwDlNodeDefinition *nodeDef);
typedef void (*RwDlPipelineNodeTerm)(RwDlPipelineNode *node);

/* Variable arguments (the PowerPC EABI's, as the toolchain's stdarg.h has them). */
typedef struct RwDlVaList {
    char gpr;
    char fpr;
    char reserved[2];
    char *input_arg_area;
    char *reg_save_area;
} RwDlVaList[1];
void *__va_arg(void *list, int type);
#define RW_VA_START(ap, last) ((void)last, __builtin_va_info(&ap))
#define RW_VA_ARG(ap, type) (*((type *)__va_arg(ap, _var_arg_typeof(type))))

/* .sbss (defined in reverse: MWCC lays them out from the last definition). */
void *lbl_805F169C;                /* the global RxHeap */
RwBool lbl_805F1698;               /* PowerPipe is open */
RwDlModuleInfo lbl_805F1690;       /* the module's globals offset in RwEngineInstance */

/* .sdata */
RwUInt32 lbl_805EDF48 = 0x1000;    /* the global heap's size */
RwInt32 lbl_805EDF4C = 0x40;       /* the largest number of nodes a pipeline has */
RwInt32 lbl_805EDF50 = 0x40;       /* pipelines per free list block */
RwInt32 lbl_805EDF54 = 1;          /* free list blocks to preallocate */
u8 *lbl_805EDF58[2] = {0, 0};      /* the temporary memory: [0] top, [1] bottom */

/* The pipeline being executed and the parameters its nodes get (RxPipelineNodeParam). */
typedef struct RwDlExecution {
    RwDlPipeline *pipeline; /* 0x00 */
    u32 unk04;              /* 0x04 */
    RwBool result;          /* 0x08 */
    u32 unk0C;              /* 0x0C */
    void *dataParam;        /* 0x10 */
    void *heap;             /* 0x14 */
} RwDlExecution;

/* .bss (deferred code generation lays it out in the reverse of the definition order). */
static u8 sPipelineFreeList[0x28]; /* the pipeline free list's own record */
static RwDlExecution sExecution;   /* the pipeline being executed */

#define RW_PIPE_GLOBAL(type, offset) (*(type *)((u8 *)lbl_805F15B4 + lbl_805F1690.globalsOffset + (offset)))

/* The index of a node in its pipeline, or -1. */
static inline RwUInt32 RwDlNodeIndex(RwDlPipeline *pipeline, RwDlPipelineNode *node) {
    RwUInt32 index = node - pipeline->nodes;
    if (&pipeline->nodes[index] == node && index < pipeline->numNodes) return index;
    return (RwUInt32)-1;
}

/* RxLockedPipeAddPath: connects an unconnected output of a locked pipeline to a node of it. */
RwDlPipeline *fn_8049D368(RwDlPipeline *pipeline, RwUInt32 *index, RwDlPipelineNode *node) {
    if (pipeline != NULL && pipeline->locked && index != NULL && *index == (RwUInt32)-1 &&
        node != NULL && node->nodeDef != NULL) {
        RwUInt32 found = RwDlNodeIndex(pipeline, node);
        if (found != (RwUInt32)-1) {
            *index = found;
            return pipeline;
        }
    }
    return NULL;
}

/* RxPipelineNodeFindOutputByIndex */
static inline RwUInt32 *RwDlNodeOutput(RwDlPipelineNode *node, RwUInt32 index) {
    if (node != NULL && node->nodeDef != NULL && index < node->numOutputs) return &node->outputs[index];
    return NULL;
}

/* RxPipelineNodeFindInput */
static inline RwDlPipelineNode *RwDlNodeInput(RwDlPipelineNode *node) {
    if (node != NULL && node->nodeDef != NULL) return node;
    return NULL;
}

/* RxLockedPipeAddFragment: appends a chain of nodes (a NULL-terminated list of definitions) to a
 * locked pipeline, each node's first output leading to the next node. */
RwDlPipeline *fn_8049D0D0(RwDlPipeline *pipeline, RwUInt32 *firstIndex, RwDlNodeDefinition *nodeDef,
                          ...) {
    if (pipeline != NULL && pipeline->locked) {
        RwDlVaList va;
        RwDlNodeDefinition *def;
        RwUInt32 first;
        RwUInt32 numNodes;
        RwUInt32 n;
        RwDlPipelineNode *prev;
        numNodes = 0;
        RW_VA_START(va, nodeDef);
        for (def = nodeDef; def != NULL; def = RW_VA_ARG(va, RwDlNodeDefinition *)) {
            numNodes++;
        }
        if (numNodes != 0) {
            prev = NULL;
            first = pipeline->numNodes;
            if (first + numNodes > RW_PIPE_GLOBAL(RwUInt32, 0x38)) {
                RW_ERROR(0x2A);
                return NULL;
            }
            RW_VA_START(va, nodeDef);
            for (n = 0, def = nodeDef; def != NULL; def = RW_VA_ARG(va, RwDlNodeDefinition *)) {
                RwDlPipelineNode *node = &pipeline->nodes[first + n];
                if (!fn_8049BC4C(pipeline, node, def)) break;
                if (prev != NULL && fn_8049D368(pipeline, RwDlNodeOutput(prev, 0), RwDlNodeInput(node)) == NULL) {
                    fn_8049B350(node, pipeline);
                    break;
                }
                prev = node;
                n++;
            }
            if (n == numNodes) {
                if (firstIndex != NULL) *firstIndex = first;
                return pipeline;
            }
            while (n--) {
                fn_8049B350(&pipeline->nodes[n + first], pipeline);
            }
        }
    } else if (pipeline == NULL) {
        RW_ERROR(0x80000016);
    } else {
        RW_ERROR(0x34);
    }
    return NULL;
}


/* RxPipelineFindNodeByName: the first node after `start` (or the first of all) whose
 * definition has that name. */
RwDlPipelineNode *fn_8049CFCC(RwDlPipeline *pipeline, const char *name, RwDlPipelineNode *start,
                              RwInt32 *nodeIndex) {
    RwBool valid = 0;
    if (pipeline != NULL && name != NULL && pipeline->numNodes != 0) valid = 1;
    if (valid) {
        RwDlPipelineNode *node = pipeline->nodes;
        RwInt32 count = pipeline->numNodes;
        if (start != NULL) {
            while (node != start && count > 0) {
                node++;
                count--;
            }
            node++;
            count--;
        }
        while (count > 0) {
            if (node->nodeDef != NULL && lbl_805F15B4->strcmp(node->nodeDef->name, name) == 0) {
                if (nodeIndex != NULL) *nodeIndex = pipeline->numNodes - count;
                return node;
            }
            node++;
            count--;
        }
    }
    if (nodeIndex != NULL) *nodeIndex = -1;
    return NULL;
}

/* Moves a pipeline's node block to a bigger allocation and moves every pointer into it along. */
static inline RwBool RwDlPipelineGrow(RwDlPipeline *pipeline, RwUInt32 size) {
    void *old = pipeline->superBlock;
    void *block = lbl_805F15B4->realloc(old, size, 0x1040409);
    if (block != NULL) {
        RwUInt32 numNodes = pipeline->numNodes;
        RwInt32 delta = (u8 *)block - (u8 *)old;
        RwUInt32 i;
        pipeline->superBlock = block;
        pipeline->superBlockSize = size;
        pipeline->nodes = pipeline->superBlock;
        if (pipeline->embeddedPacket != NULL) {
            pipeline->embeddedPacket = (RwDlPacket *)((u8 *)pipeline->embeddedPacket + delta);
        }
        if (pipeline->inputRequirements != NULL) {
            pipeline->inputRequirements = (u8 *)pipeline->inputRequirements + delta;
        }
        for (i = 0; i < numNodes; i++) {
            if (pipeline->nodes[i].outputs != NULL) {
                pipeline->nodes[i].outputs = (RwUInt32 *)((u8 *)pipeline->nodes[i].outputs + delta);
            }
            if (pipeline->nodes[i].slotClusterRefs != NULL) {
                pipeline->nodes[i].slotClusterRefs = (u8 *)pipeline->nodes[i].slotClusterRefs + delta;
            }
            if (pipeline->nodes[i].slotsContinue != NULL) {
                pipeline->nodes[i].slotsContinue = (u8 *)pipeline->nodes[i].slotsContinue + delta;
            }
            if (pipeline->nodes[i].privateData != NULL) {
                pipeline->nodes[i].privateData = (u8 *)pipeline->nodes[i].privateData + delta;
            }
            if (pipeline->nodes[i].inputToClusterSlot != NULL) {
                pipeline->nodes[i].inputToClusterSlot = (u8 *)pipeline->nodes[i].inputToClusterSlot + delta;
            }
            if (pipeline->nodes[i].topSortData != NULL) {
                pipeline->nodes[i].topSortData =
                    (RwDlTopSortData *)((u8 *)pipeline->nodes[i].topSortData + delta);
            }
        }
    } else {
        RW_ERROR_STRING(0x80000013, size);
        return 0;
    }
    return 1;
}

/* RxPipelineLock: makes room for the most nodes a pipeline has (the node block holds the nodes,
 * their outputs and their sort data) and takes the nodes out of their run-time state.
 * NonMatching (9 rows): in the loop over the nodes retail keeps the node's definition in r30 and
 * the node's offset in r29, here the other way round (declaration orders and scopes tried). */
RwDlPipeline *fn_8049CCB8(RwDlPipeline *pipeline) {
    if (!pipeline->locked) {
        RwUInt32 max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
        RwUInt32 size = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) + max * sizeof(RwDlTopSortData);
        if (pipeline->nodes != NULL) {
            if (size > pipeline->superBlockSize && !RwDlPipelineGrow(pipeline, size)) return NULL;
            if (!fn_8049BA30(pipeline, pipeline)) return NULL;
        } else {
            pipeline->superBlock = lbl_805F15B4->malloc(size, 0x1030409);
            if (pipeline->superBlock == NULL) {
                RW_ERROR_STRING(0x80000013, size);
                return NULL;
            }
            pipeline->superBlockSize = size;
            pipeline->nodes = pipeline->superBlock;
        }
        pipeline->locked = 1;
        if (pipeline->nodes != NULL) {
            RwUInt32 offset;
            RwDlNodeDefinition *nodeDef;
            RwUInt32 i;
            for (i = 0, offset = 0; i < pipeline->numNodes; offset += sizeof(RwDlPipelineNode), i++) {
                nodeDef = ((RwDlPipelineNode *)((u8 *)pipeline->nodes + offset))->nodeDef;
                if ((RwDlPipelineNodeTerm)nodeDef->nodeMethods[4] != NULL) {
                    ((RwDlPipelineNodeTerm)nodeDef->nodeMethods[4])(((RwDlPipelineNode *)((u8 *)pipeline->nodes + offset)));
                }
                if (--((RwDlPipelineNode *)((u8 *)pipeline->nodes + offset))->nodeDef->inputPipesCnt == 0 &&
                    (RwDlNodeTerm)nodeDef->nodeMethods[2] != NULL) {
                    ((RwDlNodeTerm)nodeDef->nodeMethods[2])(((RwDlPipelineNode *)((u8 *)pipeline->nodes + offset))->nodeDef);
                }
                ((RwDlPipelineNode *)((u8 *)pipeline->nodes + offset))->slotClusterRefs = NULL;
            }
        }
    }
    return pipeline;
}

/* The unlock's topological sort: the pipeline and the next place to fill. */
typedef struct RwDlTopSort {
    RwDlPipeline *pipeline; /* 0x00 */
    RwUInt32 next;          /* 0x04 */
} RwDlTopSort;

typedef RwBool (*RwDlNodeInit)(RwDlNodeDefinition *nodeDef);
typedef RwBool (*RwDlPipelineNodeInit)(RwDlPipelineNode *node);
typedef RwBool (*RwDlPipelineNodeConfig)(RwDlPipelineNode *node, RwDlPipeline *pipeline);

void fn_8049BDF0(RwDlTopSort *sort, RwUInt32 index);
RwUInt32 fn_8049E9AC(RwDlPipeline *pipeline); /* the dependency chase (RxDependencyChase.c) */
RwUInt32 fn_8049B9A4(RwDlPipeline *pipeline);

/* Sorts the nodes of a pipeline so that each comes after every node that leads to it, the entry
 * point first; NULL when a node has no input or the graph has a cycle. */
static inline RwDlPipeline *RwDlPipelineSort(RwDlPipeline *pipeline) {
    RwDlTopSort sort;
    RwDlPipelineNode *node;
    RwUInt32 i;
    RwUInt32 j;
    sort.pipeline = pipeline;
    sort.next = 0;
    node = pipeline->nodes;
    for (i = 0; i < pipeline->numNodes; node++, i++) {
        if (node->nodeDef != NULL) {
            node->topSortData->word[0] = node->topSortData->word[1] = 0;
        }
    }
    node = pipeline->nodes;
    for (i = 0; i < pipeline->numNodes; node++, i++) {
        if (node->nodeDef != NULL) {
            RwUInt32 n = node->numOutputs;
            if (n != 0) {
                RwUInt32 *out = node->outputs;
                do {
                    if ((RwInt32)*out != -1) pipeline->nodes[*out].topSortData->word[0]++;
                    out++;
                } while (--n);
            }
        }
    }
    if (pipeline->nodes[pipeline->entryPoint].topSortData->word[0] != 0) {
        RW_ERROR(0x24);
        return NULL;
    }
    for (j = 0; j < pipeline->numNodes; j++) {
        if (j != pipeline->entryPoint && pipeline->nodes[j].topSortData->word[0] == 0) {
            RW_ERROR(0x22);
            return NULL;
        }
    }
    fn_8049BDF0(&sort, pipeline->entryPoint);
    for (j = 0; j < pipeline->numNodes; j++) {
        if (pipeline->nodes[j].topSortData->word[0] != pipeline->nodes[j].topSortData->word[1]) {
            RW_ERROR(0x1C);
            return NULL;
        }
    }
    pipeline->entryPoint = 0;
    return pipeline;
}

/* RxLockedPipeUnlock: sorts the nodes, works out the clusters' packet slots (the dependency
 * chase, which allocates from the temporary memory: the node block's free space between the
 * outputs and the sort data), shrinks the node block to what the unlocked pipeline keeps and runs
 * the nodes' initialisation, undoing it when one fails.  The output sizes are summed from the
 * first node only, as retail does.
 * NonMatching (19 rows, every one a register number): in the size sums retail keeps the
 * temporary size in r7 and the node and cluster product * 36 in r22, GC/2.7 the other way round.
 * The instruction order of the sums is retail's (GC/2.7 adds the first term of a longer sum
 * last, so the temporary size is two statements and the block size four).
 * Wave 53 (R1, probes/RenderWare_RwPowerPipe_W53R1*.py): 43 -> 19 rows. The sort data's size is a
 * local of its own (sortSize, declared last) shared by the lock size and the temporary size:
 * GC/2.7 puts the lower-numbered node first in a commutative add, and retail's
 * `add r7,r12,r9` has the sort size first, which only a declared local numbered below the
 * temporary size gives; the output-size loop is an inline (RwDlOutputSizes, its counter the
 * expansion's: the unrolled loop's counter and remainder take r8/r10); `size` declared after
 * sortSrc gives r24. Left: colsim wants the temporary size's second web (first add to the
 * comparison) numbered after the cluster products (a back-end temporary, v44 -> 184.3); it is a
 * web of a named variable in every spelling tried: a variable of its own at each declaration
 * place, one-expression and local-holding inlines, chained `+=`, the sums regrouped, the sum
 * written again in the comparison (no global CSE: recomputed after the loop), scoped pragmas
 * alone and in pairs, coalesced getters in the block-size loop (folded).
 * Wave 54 (R1, probes/RenderWare_RwPowerPipe_W54R1*.py, ~75 variants): colsim --greedy with
 * retail's 7 nodes wanted (saved registers kept) offers a second route: the block-size loop's
 * node definition (v39, a block local) numbered above the temporary size's later web (v44.5+)
 * leaves 2 wrong. Reading it through a one-expression inline,
 * `RwDlNodeDefinition *def = RwDlNodeDef(pipeline, i);` (`return pipeline->nodes[i].nodeDef;`,
 * W54R1f g1), gives retail's r7 for the temporary size and r22 for the *36 product, but the
 * getter's result (v139) is coloured ahead of the unroll remainder and the block size takes r8
 * (39 rows, 13 wrong nodes); colsim on that form asks for the block size numbered after the
 * cluster products (v42 -> 184.5, 3 wrong). Not found: the getter on a node pointer or const
 * pipeline or unsigned index (19-34 rows, some change the code), a const result (folded), the
 * getter also used by the init loops (54-55), g1 under each scoped optimizer pragma (39-486),
 * the block size computed in an inline (109-161: the schedule changes), a function-scope `def`
 * set in the entry test or shared with the init loops (19-51), the temporary size through an
 * inline's local, a const-pointer argument (wave 53's reverb lever), chained/embedded
 * assignments, a second name, a cast or other types (19 or reassociated, 70).
 * Wave 55 (R1, probes/RenderWare_RwPowerPipe_W55R1*.py, ~330 variants): a local struct's fields
 * are scalar-replaced and numbered in the optimizer's band (v137-v139: above the declared locals,
 * below the expansions' locals and the back end's temporaries). `def` as such a field is the
 * getter route (39 rows); with the block size a field too (22) and the final sum written into the
 * temporary size (`tempSize += blockSize; size = lockSize; if (tempSize > lockSize) ...`, 20) the
 * sum's own node is gone and colsim --greedy reaches 0 wrong nodes with two renumberings: the
 * block size above the cluster products (183.3, a back-end temporary's place, which no field or
 * local reaches) and the private size's load above the node definition (137.3). Products or
 * their sum as fields are propagated back into the expression (25); field order and the block
 * size's first statement moved do not change the numbers; the six size statements interleaved
 * (19-27), the sums written into the block-size loop as an invariant (63, hoisted partly) and
 * `blockSize += tempSize` (17, but one node then holds two retail registers) do not close it. */
static inline RwUInt32 RwDlOutputSizes(RwDlPipeline *pipeline, RwUInt32 size) {
    RwInt32 k;
    for (k = 0; k < pipeline->numNodes; k++) {
        size += pipeline->nodes->numOutputs * sizeof(RwUInt32);
    }
    return size;
}

RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {
    if (pipeline != NULL && pipeline->locked) {
        if (pipeline->numNodes != 0) {
            RwDlTopSortData *sortDst;
            RwDlTopSortData *sortSrc;
            RwUInt32 size;
            RwUInt32 *packed;
            RwUInt32 numOutputs = 0;
            RwBool failed = 0;
            RwUInt32 numInited = 0;
            RwUInt32 numClusters;
            RwUInt32 max;
            RwUInt32 lockSize;
            RwUInt32 tempSize;
            RwUInt32 blockSize;
            RwUInt32 *outputs;
            RwInt32 i;
            RwUInt32 sortSize;
            if (pipeline->entryPoint >= pipeline->numNodes ||
                pipeline->nodes[pipeline->entryPoint].nodeDef == NULL) {
                RW_ERROR(0x24);
                return NULL;
            }
            numClusters = fn_8049B9A4(pipeline);
            max = RW_PIPE_GLOBAL(RwUInt32, 0x38);
            sortSize = max * sizeof(RwDlTopSortData);
            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);
            lockSize = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) +
                       sortSize;
            tempSize = RwDlOutputSizes(pipeline, tempSize);
            /* the dependency chase's scratch data (36 and 16 bytes per node and cluster, 20 per
             * node) and the sort data go in the temporary memory, the slot tables, the private
             * data and the embedded packet stay in the node block */
            tempSize = sortSize + tempSize;
            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
            blockSize = numClusters * 8;
            blockSize += numClusters * 12;
            blockSize += pipeline->numNodes * numClusters * 4;
            blockSize += pipeline->numNodes * (numClusters + 1) * 4;
            for (i = 0; i < pipeline->numNodes; i++) {
                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;
                if (def->pipelineNodePrivateDataSize != 0) {
                    blockSize += def->pipelineNodePrivateDataSize;
                }
                blockSize += def->numClustersOfInterest * sizeof(RwUInt32);
            }
            blockSize += (numClusters - 1) * 0x1C + 0x30;
            size = lockSize;
            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;
            if (size > pipeline->superBlockSize && !RwDlPipelineGrow(pipeline, size)) return NULL;
            lbl_805EDF58[0] = (u8 *)pipeline->superBlock + size;
            lbl_805EDF58[1] = NULL;
            pipeline = RwDlPipelineSort(pipeline);
            if (pipeline == NULL) return NULL;
            {
                RwInt32 j;
                outputs = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
                sortDst = (RwDlTopSortData *)((u8 *)pipeline->superBlock + size);
                sortDst--;
                sortSrc = (RwDlTopSortData *)(outputs + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
                sortSrc += pipeline->numNodes - 1;
                for (j = pipeline->numNodes - 1; j >= 0; j--) {
                    memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                    pipeline->nodes[j].topSortData = sortDst;
                    sortSrc--;
                    sortDst--;
                }
                packed = (RwUInt32 *)(pipeline->nodes + pipeline->numNodes);
                for (i = 0; i < pipeline->numNodes; i++) {
                    if (pipeline->nodes[i].numOutputs == 0) {
                        pipeline->nodes[i].outputs = NULL;
                    } else {
                        memcpy(packed, outputs, pipeline->nodes[i].numOutputs * sizeof(RwUInt32));
                        pipeline->nodes[i].outputs = packed;
                    }
                    outputs += 32;
                    numOutputs += pipeline->nodes[i].numOutputs;
                    packed += pipeline->nodes[i].numOutputs;
                }
                lbl_805EDF58[0] = (u8 *)sortSrc;
                lbl_805EDF58[1] = (u8 *)(outputs + numOutputs);
            }
            if (fn_8049E9AC(pipeline) != 0) return NULL;
            size = lbl_805EDF58[1] - (u8 *)pipeline->superBlock;
            if (!RwDlPipelineGrow(pipeline, size)) goto fail;
            for (i = 0; i < pipeline->numNodes; i++) {
                pipeline->nodes[i].topSortData = NULL;
            }
            for (i = pipeline->numNodes - 1; i >= 0; i--) {
                RwDlPipelineNode *n = &pipeline->nodes[i];
                RwDlNodeDefinition *def = n->nodeDef;
                if (def->inputPipesCnt++ == 0 && (RwDlNodeInit)def->nodeMethods[1] != NULL &&
                    !((RwDlNodeInit)def->nodeMethods[1])(def)) {
                    failed = 1;
                    numInited = pipeline->numNodes - 1 - i;
                    break;
                }
                if ((RwDlPipelineNodeInit)def->nodeMethods[3] != NULL &&
                    !((RwDlPipelineNodeInit)def->nodeMethods[3])(n)) {
                    def->inputPipesCnt--;
                    if (def->inputPipesCnt == 0 && (RwDlNodeTerm)def->nodeMethods[2] != NULL) {
                        ((RwDlNodeTerm)def->nodeMethods[2])(def);
                    }
                    failed = 1;
                    numInited = pipeline->numNodes - 1 - i;
                    break;
                }
            }
            if (!failed) {
                for (i = pipeline->numNodes - 1; i >= 0; i--) {
                    RwDlPipelineNode *n = &pipeline->nodes[i];
                    if ((RwDlPipelineNodeConfig)n->nodeDef->nodeMethods[5] != NULL &&
                        !((RwDlPipelineNodeConfig)n->nodeDef->nodeMethods[5])(n, pipeline)) {
                        numInited = pipeline->numNodes;
                        failed = 1;
                        break;
                    }
                }
            }
            if (failed) {
                for (i = pipeline->numNodes - numInited; i < pipeline->numNodes; i++) {
                    RwDlPipelineNode *n = &pipeline->nodes[i];
                    RwDlNodeDefinition *def = n->nodeDef;
                    if ((RwDlPipelineNodeTerm)def->nodeMethods[4] != NULL) {
                        ((RwDlPipelineNodeTerm)def->nodeMethods[4])(n);
                    }
                    def->inputPipesCnt--;
                    if (def->inputPipesCnt == 0 && (RwDlNodeTerm)def->nodeMethods[2] != NULL) {
                        ((RwDlNodeTerm)def->nodeMethods[2])(def);
                    }
                }
                goto fail;
            }
        }
        pipeline->locked = 0;
        return pipeline;
    }
    if (pipeline == NULL) {
        RW_ERROR(0x80000016);
    } else {
        RW_ERROR(0x34);
    }
    return NULL;
fail:
    fn_8049BA30(pipeline, pipeline);
    return NULL;
}

/* Visits a node of the topological sort: the node moves to the next place (it trades places,
 * outputs and sort data with the node there, and every output that led to either is
 * renumbered), then each node it leads to is visited once all of that node's inputs are placed. */
void fn_8049BDF0(RwDlTopSort *sort, RwUInt32 index) {
    RwUInt32 place = sort->next;
    RwUInt32 i;
    if (place != index) {
        RwUInt32 *a = sort->pipeline->nodes[place].outputs;
        RwUInt32 *b = sort->pipeline->nodes[index].outputs;
        RwDlTopSortData *sa;
        RwDlTopSortData *sb;
        RwDlTopSortData sortTmp;
        RwDlPipelineNode nodeTmp;
        for (i = 0; i < 32; i++) {
            RwUInt32 t = a[i];
            a[i] = b[i];
            b[i] = t;
        }
        sort->pipeline->nodes[place].outputs = b;
        sort->pipeline->nodes[index].outputs = a;
        sa = sort->pipeline->nodes[place].topSortData;
        sb = sort->pipeline->nodes[index].topSortData;
        sortTmp = *sa;
        *sa = *sb;
        *sb = sortTmp;
        sort->pipeline->nodes[place].topSortData = sb;
        sort->pipeline->nodes[index].topSortData = sa;
        nodeTmp = sort->pipeline->nodes[place];
        sort->pipeline->nodes[place] = sort->pipeline->nodes[index];
        sort->pipeline->nodes[index] = nodeTmp;
        for (i = 0; i < sort->pipeline->numNodes; i++) {
            RwUInt32 j;
            RwDlPipelineNode *node = &sort->pipeline->nodes[i];
            for (j = 0; j < node->numOutputs; j++) {
                if (place == node->outputs[j]) {
                    node->outputs[j] = index;
                } else if (index == node->outputs[j]) {
                    node->outputs[j] = place;
                }
            }
        }
    }
    {
        RwDlPipelineNode *node = &sort->pipeline->nodes[sort->next];
        sort->next++;
        if (node->numOutputs != 0) {
            for (i = 0; i < node->numOutputs; i++) {
                RwUInt32 out = node->outputs[i];
                if (out != (RwUInt32)-1) {
                    RwDlPipelineNode *dest = &sort->pipeline->nodes[out];
                    dest->topSortData->word[1]++;
                    if (dest->topSortData->word[0] == dest->topSortData->word[1]) {
                        fn_8049BDF0(sort, out);
                    }
                }
            }
        }
    }
}

/* Sets up a new node at the end of an unlocked pipeline: its output and sort data live in the
 * pipeline's node block, after the nodes.
 * NonMatching (15 rows): retail adds the node block's base first, (nodes + max * 40) + n * 128;
 * every form tried (probes/Game_RwCpp61_R6.py) adds it last. */
RwBool fn_8049BC4C(RwDlPipeline *pipeline, RwDlPipelineNode *node, RwDlNodeDefinition *nodeDef) {
    RwBool ok = 1;
    RwUInt32 numOutputs = nodeDef->numOutputs;
    memset(node, 0, sizeof(RwDlPipelineNode));
    if (numOutputs > 32) {
        RW_ERROR(0x29);
        ok = 0;
    }
    if (nodeDef->numClustersOfInterest > 32) {
        RW_ERROR(0x28);
        ok = 0;
    }
    if (numOutputs >= RW_PIPE_GLOBAL(RwUInt32, 0x38)) {
        RW_ERROR(0x2A);
        ok = 0;
    }
    if (ok) {
        RwUInt32 i;
        RwUInt32 *outputs;
        RwDlTopSortData *sort;
        outputs = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
        outputs += pipeline->numNodes * 32;
        node->outputs = outputs;
        node->numOutputs = numOutputs;
        for (i = 0; i < node->numOutputs; i++) {
            *outputs = (RwUInt32)-1;
            outputs++;
        }
        sort = (RwDlTopSortData *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
        sort = (RwDlTopSortData *)((RwUInt32 *)sort + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
        sort += pipeline->numNodes;
        sort->word[0] = 0;
        sort->word[1] = 0;
        sort->word[2] = 0;
        node->topSortData = sort;
        node->initializationData = NULL;
        node->initializationDataSize = 0;
        node->nodeDef = nodeDef;
        pipeline->numNodes++;
    }
    return ok;
}

/* Points every node of a pipeline at its outputs and sort data in the pipeline's node block (the
 * outputs copied from another pipeline's nodes, the sort data cleared). */
static inline void RwDlPipelineSetNodeBlock(RwDlPipeline *dst, RwDlPipeline *src) {
    RwUInt32 *block = (RwUInt32 *)(dst->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
    RwInt32 i = src->numNodes - 1;
    RwInt32 offset;
    RwUInt32 *outputs = block + i * 32;
    RwDlTopSortData *sort;
    for (offset = i * (RwInt32)sizeof(RwDlPipelineNode); i >= 0; offset -= (RwInt32)sizeof(RwDlPipelineNode), i--) {
        ((RwDlPipelineNode *)((u8 *)dst->nodes + offset))->outputs = outputs;
        if (((RwDlPipelineNode *)((u8 *)src->nodes + offset))->outputs != NULL) {
            memcpy(((RwDlPipelineNode *)((u8 *)dst->nodes + offset))->outputs, ((RwDlPipelineNode *)((u8 *)src->nodes + offset))->outputs, 32 * sizeof(RwUInt32));
        }
        outputs -= 32;
    }
    sort = (RwDlTopSortData *)(block + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
    for (i = 0; i < src->numNodes; i++) {
        sort->word[0] = 0;
        sort->word[1] = 0;
        sort->word[2] = 0;
        dst->nodes[i].topSortData = sort;
        sort++;
    }
}

/* Copies the nodes of one pipeline to another whose node block has the same layout: the nodes
 * (their run-time data cleared and their initialization data duplicated), the outputs, and fresh
 * sort data.
 * NonMatching (7 rows): in the outputs loop retail colours the stride ahead of the counter (r27 and
 * r26); every declaration order keeps them the other way round (probes/RenderWare_RwPowerPipe.py). */
RwBool fn_8049BA30(RwDlPipeline *dst, RwDlPipeline *src) {
    RwInt32 i;
    if (dst != src) {
        for (i = src->numNodes - 1; i >= 0; i--) {
            memcpy(&dst->nodes[i], &src->nodes[i], sizeof(RwDlPipelineNode));
            dst->nodes[i].slotClusterRefs = NULL;
            dst->nodes[i].slotsContinue = NULL;
            dst->nodes[i].privateData = NULL;
            dst->nodes[i].inputToClusterSlot = NULL;
            if (dst->nodes[i].initializationDataSize != 0) {
                dst->nodes[i].initializationData =
                    lbl_805F15B4->malloc(dst->nodes[i].initializationDataSize, 0x30409);
                if (dst->nodes[i].initializationData == NULL) {
                    RW_ERROR_STRING(0x80000013, dst->nodes[i].initializationDataSize);
                    return 0;
                }
                memcpy(dst->nodes[i].initializationData, src->nodes[i].initializationData,
                       dst->nodes[i].initializationDataSize);
            }
        }
        dst->numNodes = src->numNodes;
    }
    RwDlPipelineSetNodeBlock(dst, src);
    return 1;
}

/* The number of distinct clusters the nodes of a pipeline use.  RxLockedPipeUnlock expands it
 * while it stays out of line for the dependency chase: automatic inlining is on for it alone. */
#pragma auto_inline on
RwUInt32 fn_8049B9A4(RwDlPipeline *pipeline) {
    void *prev;
    void *next;
    RwUInt32 count;
    count = 0;
    next = NULL;
    for (;;) {
        RwUInt32 i;
        prev = next;
        next = (void *)-1;
        for (i = 0; i < pipeline->numNodes; i++) {
            RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;
            RwUInt32 j;
            for (j = 0; j < def->numClustersOfInterest; j++) {
                void *cluster = def->clustersOfInterest[j].clusterDef;
                if (cluster > prev && cluster < next) next = cluster;
            }
        }
        if (next == (void *)-1) break;
        count++;
    }
    return count;
}
#pragma auto_inline reset

/* Temporary memory from the bottom of the stack. */
void *fn_8049B92C(RwUInt32 size) {
    size = (size + 3) & ~3;
    lbl_805EDF58[1] += size;
    if (lbl_805EDF58[1] > lbl_805EDF58[0]) {
        lbl_805EDF58[1] -= size;
        RW_ERROR_STRING(0x80000013, size);
        return NULL;
    }
    return lbl_805EDF58[1] - size;
}

/* Temporary memory from the top of the stack.
 * NonMatching, like fn_8049B92C: retail keeps the aligned size in r4 and the stack pointer in r5,
 * this the other way round (5 rows each). Array, struct, integer and pointer forms of the stack,
 * the alignment in the parameter, a local, each expression or an inline function, and compound
 * or plain assignments were tried: probes/Game_RwCpp61*.py. */
void *fn_8049B8BC(RwUInt32 size) {
    size = (size + 3) & ~3;
    lbl_805EDF58[0] -= size;
    if (lbl_805EDF58[0] < lbl_805EDF58[1]) {
        lbl_805EDF58[0] += size;
        RW_ERROR_STRING(0x80000013, size);
        return NULL;
    }
    return lbl_805EDF58[0];
}

/* RxPipelineDestroy */
void fn_8049B800(RwDlPipeline *pipeline) {
    if (pipeline != NULL) {
        RwUInt32 numNodes;
        RwUInt32 i;
        RwDlPipelineNode *node = pipeline->nodes;
        i = 0;
        numNodes = pipeline->numNodes;
        for (; i < numNodes; i++) {
            fn_8049B350(node, pipeline);
            node++;
        }
        pipeline->nodes = NULL;
        if (pipeline->superBlock != NULL) {
            lbl_805F15B4->free(pipeline->superBlock);
            pipeline->superBlock = NULL;
            pipeline->superBlockSize = 0;
        }
        lbl_805F15B4->freeListFree(RW_PIPE_GLOBAL(void *, 0), pipeline);
    }
}

/* RxPipelineCreate */
RwDlPipeline *fn_8049B76C(void) {
    RwDlPipeline *pipeline =
        (RwDlPipeline *)lbl_805F15B4->freeListAlloc(RW_PIPE_GLOBAL(void *, 0), 0x30409);
    if (pipeline != NULL) {
        memset(pipeline, 0, sizeof(RwDlPipeline));
        pipeline->locked = 0;
        return pipeline;
    }
    RW_ERROR_STRING(0x80000013, sizeof(RwDlPipeline));
    return NULL;
}

void fn_8049B14C(RwDlPacket *packet);

typedef void *(*RwDlNodeBody)(RwDlPipelineNode *node, void **params);

/* RxPipelineExecute: runs the first node, which calls the others.
 * NonMatching (10 rows): retail forms the context's address after the heap reset yet keeps it
 * in r31 and the parameters in r30; formed there, it gets r30 and the pipeline r31 (21 rows).
 * Retail also stores the node's zero result itself where this loads a 0. Probes:
 * probes/Game_RwCpp61_R5.py. */
RwDlPipeline *fn_8049B674(RwDlPipeline *pipeline, void *data, RwBool heapReset) {
    RwDlExecution *exec;
    void **params;
    void *ret;
    if (heapReset && *(RwInt32 *)((u8 *)lbl_805F169C + 0x18) != 0) fn_8049ECFC(lbl_805F169C);
    exec = &sExecution;
    exec->result = 1;
    params = &exec->dataParam;
    exec->pipeline = pipeline;
    exec->dataParam = data;
    exec->heap = lbl_805F169C;
    pipeline->embeddedPacketState = 0;
    ret = ((RwDlNodeBody)pipeline->nodes->nodeDef->nodeMethods[0])(pipeline->nodes, params);
    if (ret == NULL) {
        exec->result = (RwBool)ret;
    }
    if (pipeline->embeddedPacketState > 1) {
        pipeline->embeddedPacketState = 2;
        fn_8049B14C(pipeline->embeddedPacket);
    }
    *params = NULL;
    sExecution.pipeline = NULL;
    exec->heap = NULL;
    if (exec->result) return pipeline;
    return NULL;
}

/* RxHeapGetGlobalHeap */
void *fn_8049B66C(void) {
    return lbl_805F169C;
}

/* Destroys a node of a pipeline.  In an unlocked pipeline its definition's terms run; in a locked
 * one the nodes, outputs and sort data behind it move down a place and the outputs that led to the
 * nodes behind it are renumbered (an output that led to it is cut).  The sort data moves from the
 * start of its table, as retail's does.  Wave 50: the index is copied before the test (the copy
 * stays, mr r31,r6), the output walk reuses `i` (its zero is then copied into the walk's offset,
 * retail's mr r6,r8, where a counter of its own gives li) and reads the output without a local
 * (the read is a temporary numbered after the counter's web: r7/r8). */
RwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {
    if (!pipeline->locked) {
        if ((RwDlPipelineNodeTerm)node->nodeDef->nodeMethods[4] != NULL) {
            ((RwDlPipelineNodeTerm)node->nodeDef->nodeMethods[4])(node);
        }
        node->nodeDef->inputPipesCnt--;
        if (node->nodeDef->inputPipesCnt == 0) {
            if ((RwDlNodeTerm)node->nodeDef->nodeMethods[2] != NULL) {
                ((RwDlNodeTerm)node->nodeDef->nodeMethods[2])(node->nodeDef);
            }
            if (node->nodeDef->editable) {
                lbl_805F15B4->free(node->nodeDef);
                node->nodeDef = NULL;
            }
        }
        if (node->initializationData != NULL) {
            lbl_805F15B4->free(node->initializationData);
            node->initializationData = NULL;
            node->initializationDataSize = 0;
        }
        memset(node, 0, sizeof(RwDlPipelineNode));
    } else {
        RwUInt32 index;
        RwInt32 diff;
        RwUInt32 *dst;
        RwUInt32 *src;
        RwUInt32 i;
        RwDlTopSortData *sortDst;
        RwDlTopSortData *sortSrc;
        RwUInt32 j;

        if (node->initializationData != NULL) {
            lbl_805F15B4->free(node->initializationData);
            node->initializationData = NULL;
            node->initializationDataSize = 0;
        }
        if (node->nodeDef->inputPipesCnt == 0 && node->nodeDef->editable) {
            lbl_805F15B4->free(node->nodeDef);
            node->nodeDef = NULL;
        }
        diff = node - pipeline->nodes;
        index = diff;
        if ((RwUInt32)diff < pipeline->numNodes - 1) {
            dst = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
            dst += index * 32;
            src = dst + 32;
            for (i = index; i < pipeline->numNodes - 1; i++) {
                memcpy(dst, src, 32 * sizeof(RwUInt32));
                dst = src;
                src += 32;
            }
            sortDst = (RwDlTopSortData *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
            sortDst = (RwDlTopSortData *)((RwUInt32 *)sortDst + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
            sortSrc = sortDst + 1;
            for (i = index; i < pipeline->numNodes - 1; i++) {
                memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                sortDst = sortSrc;
                sortSrc++;
            }
            for (i = index; i < pipeline->numNodes - 1; i++) {
                memcpy(&pipeline->nodes[i], &pipeline->nodes[i + 1], sizeof(RwDlPipelineNode));
                pipeline->nodes[i].outputs -= 32;
                pipeline->nodes[i].topSortData--;
            }
            for (i = 0; i < pipeline->numNodes - 1; i++) {
                for (j = 0; j < pipeline->nodes[i].numOutputs; j++) {
                    if (pipeline->nodes[i].outputs[j] >= index) {
                        if (index == pipeline->nodes[i].outputs[j]) {
                            pipeline->nodes[i].outputs[j] = (RwUInt32)-1;
                        } else {
                            pipeline->nodes[i].outputs[j]--;
                        }
                    }
                }
            }
        }
    }
    pipeline->numNodes--;
    return node;
}


/* Starts PowerPipe: the global heap and the pipeline free list. */
RwBool fn_8049B258(void) {
    if (!lbl_805F1698) {
        lbl_805F169C = fn_8049F168(lbl_805EDF48);
        if (lbl_805F169C == NULL) return 0;
        RW_PIPE_GLOBAL(void *, 0) =
            fn_8047FC04(sizeof(RwDlPipeline), lbl_805EDF50, 4, lbl_805EDF54, sPipelineFreeList, 0x40409);
        if (RW_PIPE_GLOBAL(void *, 0) == NULL) {
            fn_8049F0CC(lbl_805F169C);
            lbl_805F169C = NULL;
            return 0;
        }
        RW_PIPE_GLOBAL(RwInt32, 0x38) = lbl_805EDF4C;
        fn_8049F2A4(&RW_PIPE_GLOBAL(u8, 4));
        RW_PIPE_GLOBAL(RwInt32, 0x34) = 0;
        RW_PIPE_GLOBAL(RwInt32, 0x30) = 0;
        lbl_805F1698 = 1;
        return 1;
    }
    return 0;
}

/* Shuts PowerPipe down: the pipeline free list and the global heap. */
RwBool fn_8049B1F8(void) {
    if (lbl_805F1698) {
        fn_8047FCDC(RW_PIPE_GLOBAL(void *, 0));
        RW_PIPE_GLOBAL(void *, 0) = NULL;
        fn_8049F0CC(lbl_805F169C);
        lbl_805F169C = NULL;
        lbl_805F1698 = 0;
    }
    return 1;
}

/* Frees the data of a packet's clusters and marks the packet empty. */
void fn_8049B14C(RwDlPacket *packet) {
    RwUInt32 count;
    RwDlCluster *cluster = packet->clusters;
    packet->pipeline->embeddedPacketState = 1;
    count = packet->numClusters;
    do {
        if (cluster->clusterRef != NULL) {
            if (cluster->data != NULL && !(cluster->flags & 2)) {
                fn_8049EA2C(lbl_805F169C, cluster->data);
            }
            *(RwUInt32 *)cluster = 0;
            cluster->data = NULL;
            cluster->numAlloced = 0;
            cluster->numUsed = 0;
            cluster->clusterRef = NULL;
        }
        cluster++;
    } while (--count);
    packet->flags = 0;
}

void fn_8049B148(void) {
}

RwBool fn_8049B140(void) {
    return 1;
}

/* PowerPipe's close (an engine plugin destructor). */
void *fn_8049B110(void *instance) {
    fn_8049B1F8();
    return instance;
}

/* PowerPipe's open (an engine plugin constructor). */
void *fn_8049B0CC(void *instance, RwInt32 offset, RwInt32 size) {
    lbl_805F1690.globalsOffset = offset;
    if (fn_8049B258()) return instance;
    return NULL;
}
