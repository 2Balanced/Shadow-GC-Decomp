"""Wave 43: Tick with the loop-invariant pass off (file-wide in the scan table: 0 rows), scoped to
the one function."""
SCORE = ["Tick__Q29PJSCamera22StageCameraPostProcessFf"]
T = "void StageCameraPostProcess::Tick(float dt) {\n"
R = "bool StageCameraPostProcess::Restore(boost::weak_ptr<CharInfo> hidden) {\n"
REPL = {
    "base": [],
    "loopinv_scoped": [(T, "#pragma opt_loop_invariants off\n" + T),
                       (R, "#pragma opt_loop_invariants reset\n\n" + R)],
}
