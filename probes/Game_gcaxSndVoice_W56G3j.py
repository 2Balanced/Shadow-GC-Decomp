"""Wave 56 (agent G3): fn_8043C89C: layer and region written as &layers[i] / &regions[j] at each use
(common-subexpression temporaries instead of declared locals)."""
SCORE = ["fn_8043C89C"]
exec(open("probes/Game_gcaxSndVoice_W56G3i.py", encoding="utf-8").read().split("DECL =")[0])
LYV = "            layer = &layers[i];" + NL
RGV = "                region = &regions[j];" + NL
REPL = {"base": []}
def nolayer():
    return [(LYV, ""), ("            regionRef = layer->m_regions;", "            regionRef = layers[i].m_regions;"),
            ("(GcaxVoice *)next->m_item, layer, table", "(GcaxVoice *)next->m_item, &layers[i], table")]
def noregion():
    return [(RGV, ""), ("if (region->m_keyLow <= key && key <= region->m_keyHigh)", "if (regions[j].m_keyLow <= key && key <= regions[j].m_keyHigh)"),
            ("table, region, key,", "table, &regions[j], key,")]
REPL["nolayer"] = sub(nolayer())
REPL["noregion"] = sub(noregion())
REPL["noboth"] = sub(nolayer() + noregion())
