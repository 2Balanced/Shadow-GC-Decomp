"""Wave 42: fn_801EEB2C (the label function) with the query as a pointer to const."""
SCORE = ["fn_801EEB2C"]
SIG = 'extern "C" const char *fn_801EEB2C(UnkLabelQuery_800CBC20 *query) {'
FWD = 'extern "C" const char *fn_801EEB2C_c(const UnkLabelQuery_800CBC20 *query);\n'
REPL = {
  "base": [],
  "cq": [(SIG, 'extern "C" const char *fn_801EEB2C(const UnkLabelQuery_800CBC20 *query) {'),
         ("    Query *q = reinterpret_cast<Query *>(query);", "    const Query *q = reinterpret_cast<const Query *>(query);")]
        + [(" fn_801EEB2C, 0},", " (const char *(*)(UnkLabelQuery_800CBC20 *))fn_801EEB2C, 0},")] * 9,
}
