"""SfhFind0 shapes under peephole off (sfh_info.c, wave 46 c7)."""
OLD = """        p = &data->ent[i];
        if (p->u.v.id == id) {
            e = p;
            break;
        }"""
ALTS = {"g": (OLD, [
"""        p = &data->ent[i];
        if (data->ent[i].u.v.id == id) {
            e = p;
            break;
        }""",
"""        if (data->ent[i].u.v.id == id) {
            e = &data->ent[i];
            break;
        }""",
"""        p = data->ent + i;
        if (data->ent[i].u.v.id == id) {
            e = p;
            break;
        }""",
])}
