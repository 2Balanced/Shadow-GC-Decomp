"""Wave 42: CameraManager - the checked_deleter instances' order (retail: CameraManagerUnit's first)."""
A = "typedef boost::shared_ptr<CameraManagerUnit> UnitPtr;\n"
REPL = {
  "sizeof_cmu": [(A, A + "enum { kUnitDeleterSize42 = sizeof(boost::checked_deleter<CameraManagerUnit>) };\n")],
  "inl_touch": [(A, A + "inline void UnitDeleterTouch42(CameraManagerUnit *p) {\n    boost::checked_deleter<CameraManagerUnit>()(p);\n}\n")],
  "inl_sp": [(A, A + "inline UnitPtr UnitMake42(CameraManagerUnit *p) {\n    return UnitPtr(p);\n}\n")],
  "typedef_impl": [(A, A + "enum { kUnitImplSize42 = sizeof(boost::detail::sp_counted_base_impl<CameraManagerUnit *, boost::checked_deleter<CameraManagerUnit> >) };\n")],
}
