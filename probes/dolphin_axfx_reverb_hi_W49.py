"""Wave 49 (agent s2): ReverbHICreate counter shapes with the colsim want (see the unit header)."""
SCORE = ['fn_80386990']
# retail's register for each saved-register node of the CURRENT source's 1.2.5n trace
# (python tools/colsim.py -u <unit> -s fn_80386990 --want WANT --greedy 6 --neighbours)
WANT = 'v32=31,v106=30,v80=29,v64=18,v60=18,v56=28,v55=27,v54=26,v53=25,v50=17,v45=24,v43=16,v35=17,v34=22,v33=23,v171=19,v170=21,v169=20,v74=16,v71=21,v68=17,v52=16,v51=19,v44=20,v39=16,v36=17'
REPL = {
    'ki': [
        ('    u8 i;\n    u8 k;\n',
         '    u8 k;\n    u8 i;\n'),
    ],
    'apj_ikj': [
        ('    u8 i;\n    u8 k;\n',
         '    u8 i;\n    u8 k;\n    u8 j;\n'),
        ('        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->AP[k + i * 3], lens[k + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[k + i * 3], lens[k + 3]);\n        }\n',
         '        for (j = 0; j < 2; j++) {\n            if (!DLcreate(&rv->AP[j + i * 3], lens[j + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[j + i * 3], lens[j + 3]);\n        }\n'),
    ],
    'apj_ijk': [
        ('    u8 i;\n    u8 k;\n',
         '    u8 i;\n    u8 j;\n    u8 k;\n'),
        ('        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->AP[k + i * 3], lens[k + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[k + i * 3], lens[k + 3]);\n        }\n',
         '        for (j = 0; j < 2; j++) {\n            if (!DLcreate(&rv->AP[j + i * 3], lens[j + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[j + i * 3], lens[j + 3]);\n        }\n'),
    ],
    'apj_kij': [
        ('    u8 i;\n    u8 k;\n',
         '    u8 k;\n    u8 i;\n    u8 j;\n'),
        ('        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->AP[k + i * 3], lens[k + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[k + i * 3], lens[k + 3]);\n        }\n',
         '        for (j = 0; j < 2; j++) {\n            if (!DLcreate(&rv->AP[j + i * 3], lens[j + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[j + i * 3], lens[j + 3]);\n        }\n'),
    ],
    'apj_kji': [
        ('    u8 i;\n    u8 k;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->AP[k + i * 3], lens[k + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[k + i * 3], lens[k + 3]);\n        }\n',
         '        for (j = 0; j < 2; j++) {\n            if (!DLcreate(&rv->AP[j + i * 3], lens[j + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[j + i * 3], lens[j + 3]);\n        }\n'),
    ],
    'apj_jik': [
        ('    u8 i;\n    u8 k;\n',
         '    u8 j;\n    u8 i;\n    u8 k;\n'),
        ('        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->AP[k + i * 3], lens[k + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[k + i * 3], lens[k + 3]);\n        }\n',
         '        for (j = 0; j < 2; j++) {\n            if (!DLcreate(&rv->AP[j + i * 3], lens[j + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[j + i * 3], lens[j + 3]);\n        }\n'),
    ],
    'apj_jki': [
        ('    u8 i;\n    u8 k;\n',
         '    u8 j;\n    u8 k;\n    u8 i;\n'),
        ('        for (k = 0; k < 2; k++) {\n            if (!DLcreate(&rv->AP[k + i * 3], lens[k + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[k + i * 3], lens[k + 3]);\n        }\n',
         '        for (j = 0; j < 2; j++) {\n            if (!DLcreate(&rv->AP[j + i * 3], lens[j + 3] + 2)) {\n                ReverbHIFree(rv);\n                return FALSE;\n            }\n            DLsetdelay(&rv->AP[j + i * 3], lens[j + 3]);\n        }\n'),
    ],
}
