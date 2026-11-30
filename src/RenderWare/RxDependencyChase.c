/* RenderWare PowerPipe: the dependency chase run when a locked pipeline is unlocked,
 * 0x8049D408..0x8049EA2C.  Five passes over the pipeline's nodes (driven by fn_8049E9AC) work out
 * which clusters each node needs, which of them its outputs pass on, which clusters have to share a
 * packet slot and how many slots a packet needs.
 *
 * File boundary (wave 42): the old size cut Game/RwCpp63 (0x8049D934..) plus the requirements-list
 * helpers fn_8049D408, fn_8049D43C and fn_8049D4B8 and the recursive fn_8049D4FC, which ended
 * RenderWare/RwPowerPipe.c.  The helpers are called only from this file, and they are expanded
 * inside fn_8049D4FC, fn_8049D934, fn_8049DE44 and fn_8049E1A4: inlining stops at the file's
 * edge, so they belong to it.  The file has no data of its own.
 *
 * Built as C with the driver's flags but automatic, deferred inlining: the functions come out in
 * the reverse of their definition order (so the definitions below stand in reverse address order),
 * small functions are expanded where they are called even when they are defined after the caller
 * (fn_8049E4F4 in fn_8049E54C, the helpers everywhere), and the recursive fn_8049D4FC is expanded
 * into itself twice before its third level calls itself and the helpers out of line.  Measured
 * against the noauto flags of RwPowerPipe.c: with only `inline` functions expanded, the helpers
 * either all disappear into their callers or come out behind fn_8049D4FC.
 *
 * Register levers that decided these functions (probes/RenderWare_RxDependencyChase.py): locals
 * declared without initializers, in the order of retail's registers; a loop counter that an
 * earlier loop of the function already used (its strides start as copies of the counter, `mr`,
 * where a fresh counter gets `li`); helpers expanded inline where retail keeps a parameter or a
 * count in a register of its own (DepGroupMerge's argument order, DepNodeCountRequired).
 *
 * Status: Matching.  fn_8049D934 was the last (7 rows, wave 43): indexed by its counter, the first
 * loop's counter and the stride the compiler derives from it came out in each other's registers
 * (r6/r5 for retail's r5/r6) under every declaration order.  With the byte offset into the
 * clusters of interest as a variable of its own, declared right after the counter and stepped
 * ahead of it, both have retail's registers (probes/RenderWare_RxDependencyChase_W44.py).
 *
 * Functions keep their fn_ symbols; comments say what they do. */
#include <dolphin/types.h>
#include "Game/rw/r8.h"

void *fn_8049B8BC(u32 size); /* scratch allocations of the pipeline unlock (two bump allocators) */
void *fn_8049B92C(u32 size);
u32 fn_8049B9A4(RxPipeline *pipeline);
u32 fn_8049D934(RxPipeline *pipeline);
u32 fn_8049DE44(RxPipeline *pipeline);
u32 fn_8049E1A4(RxPipeline *pipeline, RxDepGroup **list);
u32 fn_8049E438(RxPipeline *pipeline, RxDepGroup **list);
u32 fn_8049E54C(RxPipeline *pipeline, RxDepGroup *list);
void fn_8049E4F4(RxClusterDefinition *clusterDef, u32 index, void *data);
void fn_8049F5B4(void *base, u32 count, u32 size, u32 keyOffset, u32 minKey, u32 maxKey); /* RxKeySort.c */
void fn_8049D4FC(RxPipeline *pipeline, RxPipelineNode *node, RxClusterDefinition *clusterDef);
u32 fn_8049D4B8(RxIoSpec *io, RxClusterDefinition *clusterDef);
void fn_8049D43C(RxDepReq *req, RxDepEntry *entry);
RxDepEntry *fn_8049D408(RxDepReq *req, RxClusterDefinition *clusterDef);

/* The entry of a node's requirement list, or NULL past its end. */
#define DepReqEntry(req, i) ((i) < (req)->numEntries ? &(req)->entries[i] : NULL)

static inline RxDepGroup *DepGroupCreate(RxDepGroup **list) {
    RxDepGroup *group = (RxDepGroup *)fn_8049B8BC(sizeof(RxDepGroup));
    if (group != NULL) {
        group->chain = NULL;
        group->entries = NULL;
        group->parent = NULL;
        group->next = *list;
        *list = group;
        return group;
    }
    return NULL;
}

/* _rxChaseDependencies: the passes that work out where every cluster lives in the packet; each
 * returns 0 or the error code it reported. */
u32 fn_8049E9AC(RxPipeline *pipeline) {
    RxDepGroup *list = NULL;
    u32 result;

    if ((result = fn_8049D934(pipeline)) == 0 && (result = fn_8049DE44(pipeline)) == 0 &&
        (result = fn_8049E1A4(pipeline, &list)) == 0 &&
        (result = fn_8049E438(pipeline, &list)) == 0) {
        result = fn_8049E54C(pipeline, list);
    }
    return result;
}

typedef void (*DepClusterCallBack)(RxClusterDefinition *clusterDef, u32 index, void *data);

/* Calls back once for every cluster the sets of a pipeline stand for (at the first set of each
 * cluster) and returns how many clusters there are. */
static inline u32 DepForEachCluster(RxDepGroup *list, DepClusterCallBack callback, void *data) {
    u32 count = 0;
    RxDepGroup *group;
    for (group = list; group != NULL; group = group->next) {
        RxDepGroup *other;
        for (other = list; other != group; other = other->next) {
            if (other->entries->clusterDef == group->entries->clusterDef) break;
        }
        if (other == group) {
            if (callback != NULL) callback(group->entries->clusterDef, count, data);
            count++;
        }
    }
    return count;
}

/* How many clusters a node requires or accepts. */
static inline u32 DepNodeCountRequired(RxPipelineNode *node) {
    u32 count = 0;
    u32 i;
    for (i = 0; i < node->topSortData->req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
        if (entry->required == 1 || entry->required == 2) count++;
    }
    return count;
}

/* Lists the clusters the pipeline's first node requires or accepts, with their slots. */
static inline u32 DepCollectRequired(RxPipeline *pipeline) {
    RxPipelineNode *first = pipeline->nodes;
    u32 i;
    u32 count = 0;
    for (i = 0; i < first->topSortData->req->numEntries; i++) {
        RxDepEntry *entry = DepReqEntry(first->topSortData->req, i);
        if (entry->required == 1 || entry->required == 2) {
            RxPipelineRequiresCluster *required = &pipeline->inputRequirements[count++];
            required->clusterDef = entry->clusterDef;
            required->rqdOrOpt = entry->required;
            required->slotIndex = entry->slot;
        }
    }
    return count;
}

/* Lays the pipeline out from the chase's results: the pipeline's clusters and embedded packet,
 * every node's slot tables, and the clusters the first node takes, sorted. */
u32 fn_8049E54C(RxPipeline *pipeline, RxDepGroup *list) {
    u32 numRequired;
    u32 numClusters;
    RxPipelineCluster *clusters;
    RxPipelineNode *node;
    u32 n;
    u8 *top;
    u32 i;
    u8 *bottom;

    numRequired = DepNodeCountRequired(pipeline->nodes);
    numClusters = DepForEachCluster(list, NULL, NULL);
    top = (u8 *)fn_8049B8BC(0);
    bottom = (u8 *)fn_8049B92C(0);
    memset(bottom, 0, top - bottom);
    pipeline->embeddedPacket = (RxPacket *)fn_8049B92C(
        (pipeline->packetNumClusterSlots - 1) * sizeof(RxCluster) + sizeof(RxPacket));
    pipeline->embeddedPacket->numClusters = pipeline->packetNumClusterSlots;
    pipeline->embeddedPacket->pipeline = pipeline;
    pipeline->embeddedPacketState = 0;
    clusters = NULL;
    DepForEachCluster(list, fn_8049E4F4, &clusters);
    for (n = 0; n < pipeline->numNodes; n++) {
        u32 mask;
        u32 c;
        node = &pipeline->nodes[n];
        if (pipeline->packetNumClusterSlots != 0) {
            node->slotClusterRefs = (RxPipelineCluster **)fn_8049B92C(pipeline->packetNumClusterSlots * sizeof(RxPipelineCluster *));
        }
        node->slotsContinue = (u32 *)fn_8049B92C((pipeline->packetNumClusterSlots + 1) * sizeof(u32));
        if (node->nodeDef->io.numClustersOfInterest != 0) {
            node->inputToClusterSlot = (u32 *)fn_8049B92C(node->nodeDef->io.numClustersOfInterest * sizeof(u32));
        }
        if (node->nodeDef->pipelineNodePrivateDataSize != 0) {
            node->privateData = fn_8049B92C((node->nodeDef->pipelineNodePrivateDataSize + 3) & ~3);
        }
        mask = (u32)-1;
        for (i = 0; i < node->topSortData->req->numEntries; i++) {
            RxPipelineCluster *cluster = NULL;
            RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
            for (c = 0; c < numClusters; c++) {
                if (clusters[c].clusterRef == entry->clusterDef) {
                    cluster = &clusters[c];
                    break;
                }
            }
            node->slotClusterRefs[entry->slot] = cluster;
            node->slotsContinue[entry->slot + 1] = entry->outputMask;
            mask &= entry->outputMask;
        }
        node->slotsContinue[0] = mask;
        for (i = 0; i < node->nodeDef->io.numClustersOfInterest; i++) {
            node->inputToClusterSlot[i] = (u32)-1;
            for (c = 0; c < pipeline->packetNumClusterSlots; c++) {
                if (node->slotClusterRefs[c] != NULL &&
                    node->slotClusterRefs[c]->clusterRef == node->nodeDef->io.clustersOfInterest[i].clusterDef) {
                    node->inputToClusterSlot[i] = c;
                    break;
                }
            }
        }
    }
    if (numRequired != 0) {
        pipeline->inputRequirements =
            (RxPipelineRequiresCluster *)fn_8049B92C(numRequired * sizeof(RxPipelineRequiresCluster));
    }
    pipeline->numInputRequirements = DepCollectRequired(pipeline);
    fn_8049F5B4(pipeline->inputRequirements, pipeline->numInputRequirements,
                sizeof(RxPipelineRequiresCluster), 0, 0, (u32)-1);
    return 0;
}

/* Appends the RxPipelineCluster of a definition to the array that starts at *data (the
 * records come out back to back from the scratch allocator). */
void fn_8049E4F4(RxClusterDefinition *clusterDef, u32 index, void *data) {
    RxPipelineCluster **first = (RxPipelineCluster **)data;
    RxPipelineCluster *cluster = (RxPipelineCluster *)fn_8049B92C(sizeof(RxPipelineCluster));
    if (*first == NULL) *first = cluster;
    cluster->clusterRef = clusterDef;
    cluster->creationAttributes = clusterDef->defaultAttributes;
}

/* Gives every set of entries a packet slot no entry of it finds taken at its node, and the
 * pipeline as many slots as that needs. */
u32 fn_8049E438(RxPipeline *pipeline, RxDepGroup **list) {
    RxDepGroup *group;
    u32 taken;
    u32 numSlots;
    RxDepGroup *root;
    RxDepEntry *entry;
    u32 slot;
    RxDepGroup *group2;
    RxDepEntry *entry2;

    numSlots = 0;
    for (root = *list; root != NULL; root = root->next) {
        taken = 0;
        group = root;
        do {
            for (entry = group->entries; entry != NULL; entry = entry->next) {
                taken |= entry->req->slotsInUse;
            }
            group = group->chain;
        } while (group != NULL);
        for (slot = 0; taken & 1; slot++) taken >>= 1;
        if (slot >= numSlots) numSlots = slot + 1;
        group2 = root;
        do {
            for (entry2 = group2->entries; entry2 != NULL; entry2 = entry2->next) {
                entry2->slot = slot;
                entry2->req->slotsInUse |= 1 << slot;
            }
            group2 = group2->chain;
        } while (group2 != NULL);
    }
    pipeline->packetNumClusterSlots = numSlots;
    return 0;
}

/* Puts an entry into a set. */
static inline void DepGroupAddEntry(RxDepGroup *group, RxDepEntry *entry) {
    entry->next = group->entries;
    group->entries = entry;
}

/* Merges two sets: the second one's root hangs off the first one's chain and leaves the list of
 * roots. */
static inline void DepGroupMerge(RxDepGroup *a, RxDepGroup *b, RxDepGroup **list) {
    while (a->parent != NULL) a = a->parent;
    while (b->parent != NULL) b = b->parent;
    if (a != b) {
        RxDepGroup *last;
        for (last = a; last->chain != NULL; last = last->chain) {
        }
        last->chain = b;
        b->parent = a;
        while (*list != b) list = &(*list)->next;
        *list = (*list)->next;
    }
}

/* Puts every entry in a set: a cluster that leaves a node by an output joins the set of the
 * same cluster at the node that output leads to; sets that meet are merged. */
u32 fn_8049E1A4(RxPipeline *pipeline, RxDepGroup **list) {
    u32 numNodes = pipeline->numNodes;
    u32 i;
    RxPipelineNode *node = pipeline->nodes;

    do {
        u32 out;
        for (i = 0; i < node->topSortData->req->numEntries; i++) {
            RxDepEntry *entry = DepReqEntry(node->topSortData->req, i);
            if (entry->group == NULL) {
                if ((entry->group = DepGroupCreate(list)) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
                DepGroupAddEntry(entry->group, entry);
            }
        }
        for (out = 0; out < node->numOutputs; out++) {
            if (node->outputs[out] != (u32)-1) {
                RxPipelineNode *dest = &pipeline->nodes[node->outputs[out]];
                for (i = 0; i < dest->topSortData->req->numEntries; i++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, i);
                    if (entry->required != 0) {
                        RxDepEntry *source = fn_8049D408(node->topSortData->req, entry->clusterDef);
                        if (source != NULL && (source->outputMask & (1 << out))) {
                            if (entry->group == NULL) {
                                DepGroupAddEntry(source->group, entry);
                                entry->group = source->group;
                            } else {
                                DepGroupMerge(entry->group, source->group, list);
                            }
                        }
                    }
                }
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
}


/* The entry of a node's requirements for a cluster, added when the node has none yet; a
 * requirement that is already there becomes required when this one is. */
static inline RxDepEntry *DepReqAdd(RxDepReq *req, RxClusterDefinition *clusterDef, s32 required,
                                    u32 refCount, RxPipelineNode *consumer) {
    RxDepEntry *entry = fn_8049D408(req, clusterDef);
    if (entry != NULL) {
        if (required == 1) {
            entry->required = 1;
            entry->consumer = consumer;
        }
        return entry;
    } else {
        entry = &req->entries[req->numEntries];
        req->numEntries++;
        entry->clusterDef = clusterDef;
        entry->required = required;
        entry->refCount = refCount;
        entry->next = NULL;
        entry->req = req;
        entry->group = NULL;
        entry->outputMask = 0;
        entry->slot = (u32)-1;
        entry->consumer = consumer;
        return entry;
    }
}

/* Adds the clusters a node creates: those it forces present and those its outputs pass on as
 * valid; marks the outputs every cluster of the node leaves by. */
u32 fn_8049DE44(RxPipeline *pipeline) {
    RxIoSpec *io;
    u32 j;
    u32 numNodes;
    u32 k;
    RxPipelineNode *node;
    RxPipelineNode *dest;
    RxOutputSpec *spec;

    numNodes = pipeline->numNodes;
    node = pipeline->nodes;
    do {
        io = &node->nodeDef->io;
        for (j = 0; j < io->numClustersOfInterest; j++) {
            RxClusterRef *ref = &io->clustersOfInterest[j];
            if (ref->forcePresent != 0) {
                if (DepReqAdd(node->topSortData->req, ref->clusterDef, 0, 1, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        for (j = 0; j < node->numOutputs; j++) {
            if (node->outputs[j] != (u32)-1) {
                dest = &pipeline->nodes[node->outputs[j]];
                spec = &node->nodeDef->io.outputs[j];
                for (k = 0; k < dest->topSortData->req->numEntries; k++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                    u32 index = fn_8049D4B8(io, entry->clusterDef);
                    s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                    if (valid != 2) {
                        RxDepEntry *mine;
                        if (valid != 0) {
                            mine = DepReqAdd(node->topSortData->req, entry->clusterDef, 0, 1, node);
                            if (mine == NULL) {
                                RWERROR(1, (0x20));
                                return 0x20;
                            }
                        } else {
                            mine = fn_8049D408(node->topSortData->req, entry->clusterDef);
                        }
                        if (mine != NULL) mine->outputMask |= 1 << j;
                    }
                }
            }
        }
        node++;
    } while (--numNodes != 0);
    return 0;
}



/* A node's requirements list, with room for every cluster the pipeline uses. */
static inline RxDepReq *DepReqCreate(u32 maxEntries, RxPipelineNode *node) {
    RxDepReq *req = (RxDepReq *)fn_8049B8BC(sizeof(RxDepReq));
    if (req != NULL) {
        req->entries = (RxDepEntry *)fn_8049B8BC(maxEntries * sizeof(RxDepEntry));
        if (req->entries != NULL) {
            req->maxEntries = maxEntries;
            req->numEntries = 0;
            req->node = node;
            req->slotsInUse = 0;
            return req;
        }
    }
    return NULL;
}

/* Works out every node's requirements, from the last node to the first: the clusters the node
 * needs itself, and those the nodes its outputs lead to need of the clusters it passes on
 * unchanged.  A cluster an output invalidates is taken away from the nodes downstream again. */
u32 fn_8049D934(RxPipeline *pipeline) {
    RxNodeDefinition *nodeDef;
    u32 numNodes;
    RxPipelineNode *node;
    u32 j;
    u32 off;
    u32 numClusters;
    u32 k;
    RxPipelineNode *dest;
    RxOutputSpec *spec;

    numNodes = pipeline->numNodes;
    node = &pipeline->nodes[numNodes - 1];
    do {
        nodeDef = node->nodeDef;
        numClusters = nodeDef->io.numClustersOfInterest;
        for (j = 0, off = 0; j < numClusters; off += sizeof(RxClusterRef), j++) {
            RxClusterDefinition *clusterDef = *(RxClusterDefinition **)((u8 *)nodeDef->io.clustersOfInterest + off);
            if (clusterDef == NULL) {
                RWERROR(1, (0x1F, node->nodeDef->name));
                return 0x1F;
            }
            for (k = j + 1; k < numClusters; k++) {
                RxClusterDefinition *other = nodeDef->io.clustersOfInterest[k].clusterDef;
                if (clusterDef == other) {
                    RWERROR(1, (0x1E, node->nodeDef->name, other->name));
                    return 0x1E;
                }
            }
        }
        if ((node->topSortData->req = DepReqCreate(fn_8049B9A4(pipeline), node)) == NULL) {
            RWERROR(1, (0x20));
            return 0x20;
        }
        for (j = 0; j < node->numOutputs; j++) {
            if (node->outputs[j] != (u32)-1) {
                dest = &pipeline->nodes[node->outputs[j]];
                spec = &node->nodeDef->io.outputs[j];
                for (k = 0; k < dest->topSortData->req->numEntries; k++) {
                    RxDepEntry *entry = DepReqEntry(dest->topSortData->req, k);
                    u32 index = fn_8049D4B8(&nodeDef->io, entry->clusterDef);
                    s32 valid = (index == (u32)-1) ? spec->allOtherClusters : spec->outputClusters[index];
                    if (valid == 0) {
                        if (DepReqAdd(node->topSortData->req, entry->clusterDef, entry->required,
                                      node->topSortData->numIns, entry->consumer) == NULL) {
                            RWERROR(1, (0x20));
                            return 0x20;
                        }
                    } else if (entry->required == 1) {
                        if (valid != 1) {
                            RWERROR(1, (0x1D, entry->clusterDef->name, entry->consumer->nodeDef->name,
                                        node->nodeDef->name, j, spec->name));
                            return 0x1D;
                        }
                    } else if (valid == 2) {
                        fn_8049D4FC(pipeline, dest, entry->clusterDef);
                    }
                }
            }
        }
        for (j = 0; j < nodeDef->io.numClustersOfInterest; j++) {
            if (nodeDef->io.inputRequirements[j] != 0) {
                if (DepReqAdd(node->topSortData->req, nodeDef->io.clustersOfInterest[j].clusterDef,
                              nodeDef->io.inputRequirements[j], node->topSortData->numIns, node) == NULL) {
                    RWERROR(1, (0x20));
                    return 0x20;
                }
            }
        }
        node--;
    } while (--numNodes != 0);
    return 0;
}


/* Takes a cluster away from a node's requirements; once none of the node's inputs wants it any
 * more, it is taken from the nodes that the outputs passing it on unchanged lead to as well. */
void fn_8049D4FC(RxPipeline *pipeline, RxPipelineNode *node, RxClusterDefinition *clusterDef) {
    u32 i;
    RxIoSpec *io = &node->nodeDef->io;
    RxDepEntry *entry = fn_8049D408(node->topSortData->req, clusterDef);

    if (entry != NULL && --entry->refCount == 0) {
        fn_8049D43C(node->topSortData->req, entry);
        for (i = 0; i < node->numOutputs; i++) {
            if (node->outputs[i] != (u32)-1) {
                RxOutputSpec *out = &node->nodeDef->io.outputs[i];
                u32 index = fn_8049D4B8(io, clusterDef);
                s32 valid = (index == (u32)-1) ? out->allOtherClusters : out->outputClusters[index];
                if (valid == 0) {
                    fn_8049D4FC(pipeline, &pipeline->nodes[node->outputs[i]], clusterDef);
                }
            }
        }
    }
}


/* The index of a cluster among a node's clusters of interest, or -1. */
u32 fn_8049D4B8(RxIoSpec *io, RxClusterDefinition *clusterDef) {
    u32 i;
    for (i = 0; i < io->numClustersOfInterest; i++) {
        if (io->clustersOfInterest[i].clusterDef == clusterDef) return i;
    }
    return (u32)-1;
}

/* Removes an entry from a requirements list (the last one takes its place).  As C the structure
 * copy is word by word, as retail's is. */
void fn_8049D43C(RxDepReq *req, RxDepEntry *entry) {
    if (entry != &req->entries[req->numEntries - 1]) {
        *entry = (req->entries + req->numEntries)[-1];
    }
    req->numEntries--;
}

/* The entry of a requirements list for a cluster, or NULL. */
RxDepEntry *fn_8049D408(RxDepReq *req, RxClusterDefinition *clusterDef) {
    if (req->numEntries != 0) {
        RxDepEntry *entry = req->entries;
        u32 i;
        for (i = 0; i < req->numEntries; i++) {
            if (entry->clusterDef == clusterDef) return entry;
            entry++;
        }
    }
    return NULL;
}
