"""Wave 43: fn_80038D24 - the inline helper's parameter order and forms."""
SCORE = ["fn_80038D24"]
H = "inline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 *search) {\n"
CALL = "    FindNodeFrame(root, &search);\n"
REPL = {
    "base": [],
    "swap": [(H, "inline RwFrame *FindNodeFrame(UnkNodeSearch_80038D24 *search, RwFrame *frame) {\n"), (CALL, "    FindNodeFrame(&search, root);\n")],
    "ref": [(H, "inline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 &search_) {\n    UnkNodeSearch_80038D24 *search = &search_;\n"), (CALL, "    FindNodeFrame(root, search);\n")],
    "void_data": [(H, "inline RwFrame *FindNodeFrame(RwFrame *frame, void *data) {\n    UnkNodeSearch_80038D24 *search = (UnkNodeSearch_80038D24 *)data;\n")],
    "static_inl": [(H, "static inline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 *search) {\n")],
}
