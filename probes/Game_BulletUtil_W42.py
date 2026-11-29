"""Wave 42: fn_8005AFE4 (retail: node r22, object r23; GC/2.7 the other way round): the node read
through the iterator each time (a temporary) instead of a named local."""
SCORE = ["fn_8005AFE4"]
src = open("src/Game/BulletUtil.cpp", encoding="utf-8").read()
S = 'extern "C" HitResult fn_8005AFE4(int kind, const Vec3f *from, const Vec3f *to,\n                                 const boost::shared_ptr<CharaColliAttack> *attack) {\n'
i0 = src.rindex(S)
i1 = src.index("\n}\n", i0) + 3
FN = src[i0:i1]
N1 = FN.replace("            UnkColliContactNode_800587A0 *node = it.m_node;\n            void *object = node->m_object;\n",
                "            void *object = it.m_node->m_object;\n").replace("(node)", "(it.m_node)").replace(", node,", ", it.m_node,").replace("(manager, node)", "(manager, it.m_node)")
N2 = FN.replace("            UnkColliContactNode_800587A0 *node = it.m_node;\n            void *object = node->m_object;\n",
                "            void *object = it.m_node->m_object;\n            UnkColliContactNode_800587A0 *node = it.m_node;\n")
N3 = FN.replace("            UnkColliContactNode_800587A0 *node = it.m_node;\n            void *object = node->m_object;\n",
                "            void *object;\n            UnkColliContactNode_800587A0 *node = it.m_node;\n            object = node->m_object;\n")
REPL = {"no_node": [(FN, N1)], "object_first": [(FN, N2)], "object_decl_first": [(FN, N3)]}
