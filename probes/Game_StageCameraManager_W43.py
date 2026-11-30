"""Wave 43: ChangeState's mode pointer kept across the handle's GetModeId call (r26 in retail, r27
from GC/2.7). Every variant keeps r27; taken apart (the first switch removed, the handle switch's
other cases removed), GC/2.7 still picks r27, so no other variable holds r26 there: the choice is
the allocator's, not an interference. The optimizer pragmas other wave 43 units closed with,
scoped to ChangeState, keep r27 as well (scheduling off gives 192 rows)."""
SCORE = ["ChangeState__23UnkStageCamera_801CBB30FiP13SetCameraAreaPQ29PJSCamera21ExternalCameraRequest"]
A = "if (m_request->GetMode()->GetModeId() == m_handle.m_mode->GetModeId()) {"
B = "if (mode->GetModeId() == m_handle.m_mode->GetModeId()) {"
T = "if (top.get() != 0 && m_request.get() != 0) {"
REPL = {
    "a_deref_req": [(A, "if ((*m_request).GetMode()->GetModeId() == m_handle.m_mode->GetModeId()) {")],
    "a_get_req": [(A, "if (m_request.get()->GetMode()->GetModeId() == m_handle.m_mode->GetModeId()) {")],
    "a_deref_mode": [(A, "if ((*m_request->GetMode()).GetModeId() == m_handle.m_mode->GetModeId()) {")],
    "a_deref_h": [(A, "if (m_request->GetMode()->GetModeId() == (*m_handle.m_mode).GetModeId()) {")],
    "a_get_h": [(A, "if (m_request->GetMode()->GetModeId() == m_handle.m_mode.get()->GetModeId()) {")],
    "b_deref": [(B, "if ((*mode).GetModeId() == m_handle.m_mode->GetModeId()) {")],
    "b_get": [(B, "if (mode.get()->GetModeId() == m_handle.m_mode->GetModeId()) {")],
    "t_bool": [(T, "if (top && m_request) {")],
    "t_get": [(T, "if (top.get() && m_request.get()) {")],
    "b_constptr": [(B, "CameraMode *const p = mode.get();\n                if (p->GetModeId() == m_handle.m_mode->GetModeId()) {")],
    "b_ref": [(B, "CameraMode &m = *mode;\n                if (m.GetModeId() == m_handle.m_mode->GetModeId()) {")],
    "b_bool": [(B, "bool same = mode->GetModeId() == m_handle.m_mode->GetModeId();\n                if (same) {")],
    "a_bool": [(A, "bool same = m_request->GetMode()->GetModeId() == m_handle.m_mode->GetModeId();\n                    if (same) {")],
    "b_handle_first": [(B, "CameraMode *h = m_handle.m_mode.get();\n                if (mode->GetModeId() == h->GetModeId()) {")],
    "data_getter": [("const SetCameraData *data = m_slot.m_areaData;", "const SetCameraData *data = m_slot.GetAreaData();")],
}

F = "void UnkStageCamera_801CBB30::ChangeState(int state"
N = "SetCameraArea *UnkStageCamera_801CBB30::FindPriorityArea("
NL = chr(10)


def prag(names=(), on=()):
    pre = "".join("#pragma %s off" % n + NL for n in names) + "".join("#pragma %s on" % n + NL for n in on)
    post = "".join("#pragma %s reset" % n + NL for n in list(names) + list(on))
    return [(F, pre + F), (N, post + N)]


REPL.update({
    "p_cse_off": prag(["opt_common_subs"]),
    "p_loopinv_off": prag(["opt_loop_invariants"]),
    "p_lifetimes_off": prag(["opt_lifetimes"]),
    "p_ptr_on": prag(on=["opt_pointer_analysis"]),
    "p_prop_off": prag(["opt_propagation"]),
    "p_cse_lifetimes": prag(["opt_common_subs", "opt_lifetimes"]),
    "p_cse_ptr": prag(["opt_common_subs"], ["opt_pointer_analysis"]),
    "p_lifetimes_ptr": prag(["opt_lifetimes"], ["opt_pointer_analysis"]),
    "p_sched_off": prag(["scheduling"]),
})
