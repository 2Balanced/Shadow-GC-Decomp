"""Wave 49 (g4): the list range constructor's argument copies. The variants switch between
temporary MSL_LRV49_A..E paths added to <list> for the run and removed afterwards (record only)."""
SCORE = ["__ct<Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>>__Q23std86__list_base<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>FQ23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>Q23std96__list_const_iterator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>RCQ23std97__list_value_allocator<Q25boost63shared_ptr<Q412SonicteamUSA6System10CharaColli14CharaColliBase>>"]
D = "#define MSL_LIST_RANGE_INSERT\n"
REPL = {n: [(D, D + "#define MSL_LRV49_%s\n" % n)] for n in "ABCDE"}
REPL["F"] = [(D, D + "#define MSL_LRV49_F\n")]
REPL["FC"] = [(D, D + "#define MSL_LRV49_F\n#define MSL_LRV49_C\n")]
REPL["FA"] = [(D, D + "#define MSL_LRV49_F\n#define MSL_LRV49_A\n")]
