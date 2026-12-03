"""Wave 51 (agent D1): ReverbSTDCreate, the outer counter as a block-scoped or late value (colsim on
the 1.2.5n trace wants the outer i, v35, renumbered past the temporaries, ~94)."""
SCORE = ['fn_80387898']
D = '    u8 i;\n    u8 k;\n    u8 j;\n'
OUT = '    memset(rv, 0, sizeof(AXFX_REVSTD_WORK));\n\n    for (i = 0; i < 3; i++) {\n'
END = '        rv->lpLastout[i] = 0.0f;\n    }\n'
PRE = '    if (preDelay != 0.0f) {\n'
REPL = {
    'blk_outer': [(D, '    u8 k;\n    u8 j;\n    u8 i;\n'),
                  (OUT, '    memset(rv, 0, sizeof(AXFX_REVSTD_WORK));\n\n    {\n    u8 n;\n    for (n = 0; n < 3; n++) {\n'),
                  (END, '        rv->lpLastout[n] = 0.0f;\n    }\n    }\n')],
    'blk_pre': [(D, '    u8 n;\n    u8 k;\n    u8 j;\n'),
                (PRE, '    if (preDelay != 0.0f) {\n        u8 i;\n')],
    'blk_both': [(D, '    u8 k;\n    u8 j;\n'),
                 (OUT, '    memset(rv, 0, sizeof(AXFX_REVSTD_WORK));\n\n    {\n    u8 i;\n    for (i = 0; i < 3; i++) {\n'),
                 (END, '        rv->lpLastout[i] = 0.0f;\n    }\n    }\n'),
                 ('    if (preDelay != 0.0f) {\n', '    {\n    u8 i;\n    if (preDelay != 0.0f) {\n'),
                 ('            rv->preDelayLine[i] = NULL;\n        }\n    }\n', '            rv->preDelayLine[i] = NULL;\n        }\n    }\n    }\n')],
    'kj_shared': [(D, '    u8 i;\n    u8 k;\n'),
                  ('for (j = 0; j < 2; j++)', 'for (k = 0; k < 2; k++)'),
                  ('&rv->AP[j + i * 2], lens[j + 2] + 2)', '&rv->AP[k + i * 2], lens[k + 2] + 2)'),
                  ('DLsetdelay(&rv->AP[j + i * 2], lens[j + 2]);', 'DLsetdelay(&rv->AP[k + i * 2], lens[k + 2]);')],
}
