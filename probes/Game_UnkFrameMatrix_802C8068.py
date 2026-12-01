ALTS = {
    'body': ("    return fn_800635A4(RwFrameGetLTM(frame));\r\n", [
        "    RwMatrix *ltm = RwFrameGetLTM(frame);\r\n    return fn_800635A4(ltm);\r\n",
        "    const RwMatrix *ltm = RwFrameGetLTM(frame);\r\n    return fn_800635A4(ltm);\r\n",
        "    Mtx34f m = fn_800635A4(RwFrameGetLTM(frame));\r\n    return m;\r\n",
        "    return fn_800635A4((const RwMatrix *)RwFrameGetLTM(frame));\r\n",
        "    RwMatrix *ltm;\r\n    ltm = RwFrameGetLTM(frame);\r\n    return fn_800635A4(ltm);\r\n",
        "    Mtx34f m;\r\n    m = fn_800635A4(RwFrameGetLTM(frame));\r\n    return m;\r\n",
    ]),
}
