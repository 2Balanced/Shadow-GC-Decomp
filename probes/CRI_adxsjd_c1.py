NL = chr(10)
P = "extern void *memset(void *dst, int val, u32 n);"
REPL = {
 "ps32": [(P, "extern void *memset(void *dst, int val, s32 n);")],
 "pint": [(P, "extern void *memset(void *dst, int val, int n);")],
 "pul": [(P, "extern void *memset(void *dst, int val, unsigned long n);")],
}
for k in list(REPL):
    REPL[k + "_lt"] = REPL[k] + [("void fn_803B67C0(AdxsjdObj *sjd) {", "#pragma opt_lifetimes off\nvoid fn_803B67C0(AdxsjdObj *sjd) {")]
REPL["lt"] = [("void fn_803B67C0(AdxsjdObj *sjd) {", "#pragma opt_lifetimes off\nvoid fn_803B67C0(AdxsjdObj *sjd) {")]
SCORE = ["fn_803B67C0", "fn_803B6C6C"]
