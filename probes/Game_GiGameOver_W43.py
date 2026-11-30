"""Wave 43: GiGameOver's constructor. One more register value flips this/base (wave 39); here the
extra value comes from an inline helper's local (the shape that moves this to r31 in
TPjsEventActionManager::FindScenes under GC/2.7), which leaves the scratch numbering alone if the
helper's code is the same."""
SCORE = ["__ct__10GiGameOverFP4Task"]
F = "GiGameOver::GiGameOver(Task *parent) : Task(parent) {"
L1 = "        fn_800422A8(m_project, fn_800C02CC(s_fileName));\n"
L2 = "        fn_8036E114(m_project, fn_800423B8(fn_8003F8D4(), s_fileName, 0));\n"
P1 = "                fn_80367238(scene.Get(), \"ContinueOpen\");\n"
P2 = "                fn_80367238(scene.Get(), \"GameoverOpen\");\n"
P3 = "            fn_80367238(scene.Get(), \"Loop\");\n"
H_PLAY = "inline void PlayMotion(CScene *scene, const char *name) {\n    CScene *target = scene;\n    fn_80367238(target, name);\n}\n\n"
H_PATH = "inline const char *LocalizedPath(const char *name) {\n    const char *path = fn_800C02CC(name);\n    return path;\n}\n\n"
H_LOAD = "inline void LoadTextures(Chao::CSD::CProject *project, const char *name) {\n    const char *path = fn_800C02CC(name);\n    fn_800422A8(project, path);\n}\n\n"
H_LOAD2 = "inline void LoadProject(Chao::CSD::CProject *project, const char *name) {\n    void *resource = fn_8003F8D4();\n    fn_8036E114(project, fn_800423B8(resource, name, 0));\n}\n\n"
REPL = {
    "base": [],
    "play_all": [(F, H_PLAY + F), (P1, P1.replace("fn_80367238(scene.Get(),", "PlayMotion(scene.Get(),")),
                 (P2, P2.replace("fn_80367238(scene.Get(),", "PlayMotion(scene.Get(),")),
                 (P3, P3.replace("fn_80367238(scene.Get(),", "PlayMotion(scene.Get(),"))],
    "play_loop": [(F, H_PLAY + F), (P3, P3.replace("fn_80367238(scene.Get(),", "PlayMotion(scene.Get(),"))],
    "play_1": [(F, H_PLAY + F), (P1, P1.replace("fn_80367238(scene.Get(),", "PlayMotion(scene.Get(),"))],
    "path": [(F, H_PATH + F), (L1, L1.replace("fn_800C02CC(s_fileName)", "LocalizedPath(s_fileName)"))],
    "load": [(F, H_LOAD + F), (L1, "        LoadTextures(m_project, s_fileName);\n")],
    "load2": [(F, H_LOAD2 + F), (L2, "        LoadProject(m_project, s_fileName);\n")],
    "load_both": [(F, H_LOAD + H_LOAD2 + F), (L1, "        LoadTextures(m_project, s_fileName);\n"), (L2, "        LoadProject(m_project, s_fileName);\n")],
}
REPL.update({
    "n1": [(P1, "                CScene *target = scene.Get();\n                fn_80367238(target, \"ContinueOpen\");\n")],
    "n2": [(P2, "                CScene *target = scene.Get();\n                fn_80367238(target, \"GameoverOpen\");\n")],
    "n3": [(P3, "            CScene *target = scene.Get();\n            fn_80367238(target, \"Loop\");\n")],
    "n1_play": [(F, H_PLAY + F), (P1, "                CScene *target = scene.Get();\n                PlayMotion(target, \"ContinueOpen\");\n")],
    "n2_play": [(F, H_PLAY + F), (P2, "                CScene *target = scene.Get();\n                PlayMotion(target, \"GameoverOpen\");\n")],
    "n3_play": [(F, H_PLAY + F), (P3, "            CScene *target = scene.Get();\n            PlayMotion(target, \"Loop\");\n")],
})
