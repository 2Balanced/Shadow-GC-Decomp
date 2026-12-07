"""Wave 57 (agent G3): fn_8043C89C: which argument spellings at the fn_8043CA7C call add a coalesced
copy (a conversion copy alive with all 17 saved values); graph read by build/t/check.py."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\n"
CALL = ("fn_8043CA7C(bank, (GcaxVoice *)next->m_item, layer, table, region, key,\n"
        "                                    first, data);")
assert CALL in SRC
def c(s): return [(CALL, s)]
REPL = {"base": []}
REPL["lay_void"] = c("fn_8043CA7C(bank, (GcaxVoice *)next->m_item, (GcaxLayer *)(void *)layer, table, region, key, first, data);")
REPL["lay_u32"] = c("fn_8043CA7C(bank, (GcaxVoice *)next->m_item, (GcaxLayer *)(u32)layer, table, region, key, first, data);")
REPL["item_u32"] = c("fn_8043CA7C(bank, (GcaxVoice *)(u32)next->m_item, layer, table, region, key, first, data);")
REPL["both_u32"] = c("fn_8043CA7C(bank, (GcaxVoice *)(u32)next->m_item, (GcaxLayer *)(u32)layer, table, region, key, first, data);")
REPL["bank_u32"] = c("fn_8043CA7C((int)(u32)bank, (GcaxVoice *)next->m_item, layer, table, region, key, first, data);")
REPL["key_long"] = c("fn_8043CA7C(bank, (GcaxVoice *)next->m_item, layer, table, region, (long)key, first, data);")
REPL["data_u32"] = c("fn_8043CA7C(bank, (GcaxVoice *)next->m_item, layer, table, region, key, first, (int)(u32)data);")
REPL["lay_int"] = c("fn_8043CA7C(bank, (GcaxVoice *)next->m_item, (GcaxLayer *)(int)layer, table, region, key, first, data);")
