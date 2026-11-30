"""Wave 43 (w5): fn_804A6F8C: declaration orders of the locals."""
import itertools, random
SCORE = ["fn_804A6F8C"]
OLD = """    u8 *pos = (u8 *)instance->streams[0].data;
    u8 *nbt = (u8 *)instance->streams[1].data;
    u8 *uv;
    u8 *data;
    u32 offset;
    u32 stride;
    u32 count;
    u32 i;
    u32 k;
"""
D = {"P": "u8 *pos = (u8 *)instance->streams[0].data;", "N": "u8 *nbt = (u8 *)instance->streams[1].data;",
     "U": "u8 *uv;", "D": "u8 *data;", "O": "u32 offset;", "S": "u32 stride;", "C": "u32 count;",
     "I": "u32 i;", "K": "u32 k;"}
random.seed(4343)
orders = {"PNUDOSCIK", "OSPUNDICK", "KCIDNUPSO", "CIDNUPSOK", "KOSPUNDIC"}
letters = list("PNUDOSCIK")
while len(orders) < 300:
    random.shuffle(letters)
    orders.add("".join(letters))
REPL = {}
for o in sorted(orders):
    REPL["d_" + o] = [(OLD, "".join("    %s\n" % D[c] for c in o))]
