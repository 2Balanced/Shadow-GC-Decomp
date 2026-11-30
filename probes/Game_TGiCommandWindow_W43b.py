"""Wave 43: UpdateWindow (retail keeps next's car icon in r26 for the test against 16)."""
SCORE = ["UpdateWindow__20TGiCommandWindowImplFPQ34Chao3CSD8CProjectP22UnkPlayerInfo_80178B5CP15TGiCommandState"]
C1 = """        if (next.m_car.m_icon != (icon = state->m_car.m_icon) ||
            next.m_car.m_button != state->m_car.m_button) {
            if (next.m_car.m_icon != 16 && icon == 16) {"""
REPL = {
    "base": [],
    "not_or": [(C1, C1.replace("if (next.m_car.m_icon != 16 && icon == 16) {", "if (!(next.m_car.m_icon == 16 || icon != 16)) {"))],
    "sixteen_first": [(C1, C1.replace("if (next.m_car.m_icon != 16 && icon == 16) {", "if (16 != next.m_car.m_icon && icon == 16) {"))],
    "nested": [(C1, C1.replace("if (next.m_car.m_icon != 16 && icon == 16) {", "if (next.m_car.m_icon != 16 ? icon == 16 : false) {"))],
    "goto_style": [(C1, """        if (next.m_car.m_icon != (icon = state->m_car.m_icon)) {
            goto changed;
        }
        if (next.m_car.m_button != state->m_car.m_button) {
        changed:
            if (next.m_car.m_icon != 16 && icon == 16) {""")],
}
