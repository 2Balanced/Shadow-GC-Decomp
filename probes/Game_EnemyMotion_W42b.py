"""Wave 42: EnemyMotion - where boost::function1::operator() is emitted (retail: between UnkTree::find<Ul>
and UnkTree::destroy)."""
CALL = """inline void UnkEnemyMotionCallback::Call(EnemyMotionEventArg &arg) {
    if (!m_function.empty()) {
        m_function(arg);
    }
}
"""
REPL = {
  "opcall": [(CALL, CALL.replace("m_function(arg);", "m_function.operator()(arg);"))],
  "call_early": [(CALL, ""), ("UnkMotion_801A4D28::UnkMotion_801A4D28() : m_work(0)", CALL + "\nUnkMotion_801A4D28::UnkMotion_801A4D28() : m_work(0)")],
  "call_inclass": [(CALL, ""), ("    void Call(EnemyMotionEventArg &arg);\n", "    void Call(EnemyMotionEventArg &arg) {\n        if (!m_function.empty()) {\n            m_function(arg);\n        }\n    }\n")],
}
