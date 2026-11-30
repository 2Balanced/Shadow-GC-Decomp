"""Wave 43: the open functions of the event scene unit under each optimizer pragma scoped to one of
them (singles only)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/PjsEventActionScene.cpp", encoding="utf-8").read()
FUNCS = [
    ("Show__22UnkEventModel_80170A9CFv", "bool UnkEventModel_80170A9C::Show() {"),
    ("Update__22UnkEventModel_80170A9CFff", "void UnkEventModel_80170A9C::Update(float previous, float time) {"),
    ("__dt__22UnkEventModel_80170A9CFv", "UnkEventModel_80170A9C::~UnkEventModel_80170A9C() {"),
    ("fn_80170C58", 'extern "C" void fn_80170C58(TPjsEventActionScene *scene, const char *name, bool start, int id) {'),
    ("StartLoad__20TPjsEventActionSceneFv", "bool TPjsEventActionScene::StartLoad() {"),
    ("Update__23UnkEventCamera_80171F80Fv", "void UnkEventCamera_80171F80::Update() {"),
    ("Find__26UnkEventCharaList_80172D4CFPCc", "UnkEventCharaModel *UnkEventCharaList_80172D4C::Find(const char *name) {"),
    ("LinkParts__26UnkEventCharaList_80172D4CFv", "void UnkEventCharaList_80172D4C::LinkParts() {"),
]
SCORE = [f for f, h in FUNCS]
REPL = {"base": []}
for sym, hdr in FUNCS:
    for k, v in _ns["sweep"](SRC, hdr, pairs=False).items():
        if k != "base":
            REPL[sym[:12] + ":" + k] = v
