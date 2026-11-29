"""Wave 42, RenderWare/RpDMorph.c: fn_80444630 (add animation time): the frame chain step."""
SCORE = ["fn_80444630"]
NL = chr(10)
I = "                "
OLD = (I + "R1DMorphFrame *frame;" + NL + I + "u32 next;" + NL + I + "*times -= (*frames)->m_duration;" + NL +
       I + "next = (*frames)->m_nextFrame;" + NL + I + "if (next == (u32)-1) {" + NL + I + "    *frames = NULL;" + NL + I + "    break;" + NL + I + "}" + NL +
       I + "frame = &state->m_animation->m_interpolators[i].m_frames[next];" + NL + I + "looped |= *frames > frame;" + NL + I + "*frames = frame;" + NL)
A = (I + "R1DMorphFrame *frame;" + NL + I + "R1DMorphFrame *current;" + NL + I + "u32 next;" + NL + I + "*times -= (*frames)->m_duration;" + NL +
     I + "current = *frames;" + NL + I + "next = current->m_nextFrame;" + NL + I + "if (next == (u32)-1) {" + NL + I + "    *frames = NULL;" + NL + I + "    break;" + NL + I + "}" + NL +
     I + "frame = &state->m_animation->m_interpolators[i].m_frames[next];" + NL + I + "looped |= current > frame;" + NL + I + "*frames = frame;" + NL)
B = (I + "R1DMorphFrame *current;" + NL + I + "R1DMorphFrame *frame;" + NL + I + "u32 next;" + NL + I + "*times -= (*frames)->m_duration;" + NL +
     I + "current = *frames;" + NL + I + "next = current->m_nextFrame;" + NL + I + "if (next == (u32)-1) {" + NL + I + "    *frames = NULL;" + NL + I + "    break;" + NL + I + "}" + NL +
     I + "frame = &state->m_animation->m_interpolators[i].m_frames[next];" + NL + I + "looped |= current > frame;" + NL + I + "*frames = frame;" + NL)
C = (I + "R1DMorphFrame *frame;" + NL + I + "*times -= (*frames)->m_duration;" + NL +
     I + "if ((*frames)->m_nextFrame == (u32)-1) {" + NL + I + "    *frames = NULL;" + NL + I + "    break;" + NL + I + "}" + NL +
     I + "frame = &state->m_animation->m_interpolators[i].m_frames[(*frames)->m_nextFrame];" + NL + I + "looped |= *frames > frame;" + NL + I + "*frames = frame;" + NL)
D = (I + "u32 next;" + NL + I + "R1DMorphFrame *frame;" + NL + I + "*times -= (*frames)->m_duration;" + NL +
     I + "next = (*frames)->m_nextFrame;" + NL + I + "if (next == (u32)-1) {" + NL + I + "    *frames = NULL;" + NL + I + "    break;" + NL + I + "}" + NL +
     I + "frame = &state->m_animation->m_interpolators[i].m_frames[next];" + NL + I + "looped |= frame < *frames;" + NL + I + "*frames = frame;" + NL)
REPL = {"base": [], "A": [(OLD, A)], "B": [(OLD, B)], "C": [(OLD, C)], "D": [(OLD, D)]}
