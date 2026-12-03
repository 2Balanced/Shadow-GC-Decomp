"""Wave 52 (agent S1): pre-delay counters of their own on the wave 52 source."""
SCORE = ['fn_80387898']
D = '    u8 k;\n    u8 j;\n    u8 i;\n'
P1 = ('        for (i = 0; i < 3; i++) {\n            rv->preDelayLine[i] = __AXFXAlloc(PreDelaySize(rv));\n', '        for (n = 0; n < 3; n++) {\n            rv->preDelayLine[n] = __AXFXAlloc(PreDelaySize(rv));\n')
P1b = [('            if (rv->preDelayLine[i] == NULL) {', '            if (rv->preDelayLine[n] == NULL) {'), ('memset(rv->preDelayLine[i], 0, PreDelaySize(rv));\n            rv->preDelayPtr[i] = rv->preDelayLine[i];', 'memset(rv->preDelayLine[n], 0, PreDelaySize(rv));\n            rv->preDelayPtr[n] = rv->preDelayLine[n];')]
P2 = [('        for (i = 0; i < 3; i++) {\n            rv->preDelayPtr[i] = NULL;\n            rv->preDelayLine[i] = NULL;', '        for (n = 0; n < 3; n++) {\n            rv->preDelayPtr[n] = NULL;\n            rv->preDelayLine[n] = NULL;')]
REPL = {}
for nm, d in (('n_last', D + '    u8 n;\n'), ('n_first', '    u8 n;\n' + D), ('n_mid', '    u8 k;\n    u8 n;\n    u8 j;\n    u8 i;\n'), ('n_mid2', '    u8 k;\n    u8 j;\n    u8 n;\n    u8 i;\n')):
    REPL[nm] = [(D, d), P1] + P1b
    REPL[nm + '_both'] = [(D, d), P1] + P1b + P2
REPL['blk'] = [P1] + P1b + [('    if (preDelay != 0.0f) {\n', '    if (preDelay != 0.0f) {\n        u8 n;\n')]
