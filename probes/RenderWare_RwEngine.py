# Probes for RenderWare/RwEngine (wave 42): fn_80485C3C (_rwDeviceSystemRequest), case 13's store of 1
# (retail keeps the stored 1 and the result's TRUE in two registers).
OLD = """        case 13:
            *(s32 *)out = 1;
            result = TRUE;
            break;"""
V = {
    "u32": """        case 13:
            *(u32 *)out = 1U;
            result = TRUE;
            break;""",
    "u8store": """        case 13:
            *(s32 *)out = (u8)1;
            result = TRUE;
            break;""",
    "swap": """        case 13:
            result = TRUE;
            *(s32 *)out = 1;
            break;""",
    "chain": """        case 13:
            result = *(s32 *)out = 1;
            break;""",
    "short": """        case 13:
            *(s32 *)out = (s16)1;
            result = TRUE;
            break;""",
    "float": """        case 13:
            *(s32 *)out = (s32)1.0f;
            result = TRUE;
            break;""",
    "longlong": """        case 13:
            *(s32 *)out = (s32)1LL;
            result = TRUE;
            break;""",
    "neg": """        case 13:
            *(s32 *)out = -(-1);
            result = TRUE;
            break;""",
    "bool": """        case 13:
            *(s32 *)out = (out != 0);
            result = TRUE;
            break;""",
    "vol": """        case 13:
            {
                s32 one = 1;
                *(s32 *)out = one;
            }
            result = TRUE;
            break;""",
    "resultfirst_ret": """        case 13:
            *(s32 *)out = 1;
            return TRUE;""",
    "unsigned_long": """        case 13:
            *(unsigned long *)out = 1UL;
            result = TRUE;
            break;""",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
SCORE = ["fn_80485C3C", "fn_80485DE4", "fn_80485E70", "fn_80485EF4", "fn_80485FE0", "fn_80486204"]
