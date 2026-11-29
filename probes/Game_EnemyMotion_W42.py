"""Wave 42: EnemyMotion - boost::function1's operator() with and without the empty-function throw."""
SCORE = ["__cl__Q25boost78function1<v,R19EnemyMotionEventArg,Q23std34allocator<Q25boost13function_base>>CFR19EnemyMotionEventArg"]
REPL = {
  "with_throw": [("#define BOOST_FUNCTION_NO_EMPTY_CHECK\n", "")],
}
REPL["with_throw_str"] = [("#define BOOST_FUNCTION_NO_EMPTY_CHECK\n", "#define MSL_RUNTIME_ERROR_STRING\n")]
