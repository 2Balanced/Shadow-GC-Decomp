"""Wave 49 (g4): fn_8005B2F0 and fn_8005A9D0 with fn_8005AFE4's closing shape (the object through
ContactObject, the object's two vectors assigned by fn_800091D0 directly)."""
SCORE = ["fn_8005B2F0", "fn_8005A9D0", "fn_8005AFE4"]
B_O = "            UnkColliContactNode_800587A0 *node = it.m_node;\n            void *object = node->m_object;\n            AssignVector((Vec3f &)result.m_position, *fn_8001E9BC(object));\n            AssignVector((Vec3f &)result.m_normal, *fn_800266D4(object));\n"
B_N = "            UnkColliContactNode_800587A0 *node = it.m_node;\n            void *object = ContactObject(node);\n            fn_800091D0((Vec3f *)&result.m_position, fn_8001E9BC(object));\n            fn_800091D0((Vec3f *)&result.m_normal, fn_800266D4(object));\n"
B_Nd = B_N.replace("ContactObject(node)", "node->m_object")
B_No = B_O.replace("node->m_object", "ContactObject(node)")
A_O1 = "            void *object = node->m_object;\n            boost::shared_ptr<CharInfo> hit;\n"
A_N1 = "            void *object = ContactObject(node);\n            boost::shared_ptr<CharInfo> hit;\n"
A_O2 = "            AssignVector((Vec3f &)result.m_position, *fn_8001E9BC(object));\n            AssignVector((Vec3f &)result.m_normal, *fn_800266D4(object));\n            AssignVector((Vec3f &)result.field_0x18, ((VectorSubtractFn)fn_8040CD74)(to, from));\n            result.field_0x2C = fn_80026588(node) & 0x0FFFFFFF;\n            result.field_0x30 = fn_80026588(node) >> 28;\n            result.m_target = hit;\n"
A_N2 = A_O2.replace("AssignVector((Vec3f &)result.m_position, *fn_8001E9BC(object));", "fn_800091D0((Vec3f *)&result.m_position, fn_8001E9BC(object));").replace("AssignVector((Vec3f &)result.m_normal, *fn_800266D4(object));", "fn_800091D0((Vec3f *)&result.m_normal, fn_800266D4(object));")
REPL = {
  "none": [],
  "b_both": [(B_O, B_N)],
  "b_d": [(B_O, B_Nd)],
  "b_o": [(B_O, B_No)],
  "a_both": [(A_O1, A_N1), (A_O2, A_N2)],
  "a_d": [(A_O2, A_N2)],
  "a_o": [(A_O1, A_N1)],
}
