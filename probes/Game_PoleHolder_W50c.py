"""Wave 50 (L5): StonePole::CreateStones under other optimizer settings (scoped)."""
SCORE = ["CreateStones__9StonePoleFv"]
B = "void StonePole::CreateStones() {"
E = """        m_stones.push_back(CreateFallingStone(m_owner, this, i, m_holder->GetParams()->steps[i]));
    }
}
"""
def scoped(on, off):
    return [(B, on + "\n" + B), (E, E + off + "\n")]
REPL = {
    "size": scoped("#pragma optimize_for_size on", "#pragma optimize_for_size reset"),
    "lvl3": scoped("#pragma optimization_level 3", "#pragma optimization_level reset"),
    "lvl2": scoped("#pragma optimization_level 2", "#pragma optimization_level reset"),
    "lvl1": scoped("#pragma optimization_level 1", "#pragma optimization_level reset"),
    "sched_once": scoped("#pragma scheduling once", "#pragma scheduling reset"),
    "peep_off": scoped("#pragma peephole off", "#pragma peephole reset"),
    "global_off": scoped("#pragma global_optimizer off", "#pragma global_optimizer reset"),
    "unroll_on": scoped("#pragma opt_unroll_loops on", "#pragma opt_unroll_loops reset"),
}
