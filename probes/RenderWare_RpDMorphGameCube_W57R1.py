"""Wave 57 (R1): fn_80444E7C, the measured alternatives to the committed form (56 rows): run with
python tools/pprobe.py -u RenderWare/RpDMorphGameCube -p RenderWare_RpDMorphGameCube_W57R1."""
SCORE = ["fn_80444E7C"]
_src = open("src/RenderWare/RpDMorphGameCube.c", "rb").read().decode().replace("\r\n", "\n")
_a = _src.index("    if (targetFlags & 0x4) {\n")
_b = _src.index("    DCStoreRange(&RES_OF(instance->streams[0].data)->instance,")
_TB = _src[_a:_b]
_TFIRST = ("        /* A flag of its own: as one more live range of the function's `first` it moves most of\n"
           "         * the function's loop registers (146 rows differ instead of 56). */\n"
           "        s32 first = 1;\n")
_LOOP = "\n        for (i = 0; i < data->m_numTargets; i++) {\n"
_C_OLD = "        R1RGBA *source = data->m_sources[index];\n\n        first = 1;\n"
_POS = ("        componentSize = DMorphPositionsFormat(VERTEX_DESC(geometry), &gqr);\n        SetGQR6(gqr);\n"
        "        source = data->m_sources[index];\n")
_NV = "        u32 value = (fracs[desc->type[1]] << 8) | types[desc->type[1]];\n"
_NB = ("        u32 value = (fracs[desc->type[1]] << 8) | types[desc->type[1]];\n\n"
       "        *gqr = value | (value << 16);\n        size = sizes[desc->type[1]];\n"
       "        extra = desc->frac[1] != 0 ? size * 6 : 0;\n")
_CALL = "    if (!fn_80444A2C(atomic, instance, repEntry, data->m_sources, geometryFlags, targetFlags)) {\n"
_DECL = "    u8 *source;\n    s32 first;\n"
REPL = {
    "committed": [],
    # the texture coordinates share the function's first too (146)
    "tex_shared_first": [(_TB, _TB.replace(_TFIRST, "").replace(_LOOP, "\n        first = 1;" + _LOOP, 1))],
    # the colours' flag a block local again (wave 56's v47: 75)
    "colour_own_first": [(_C_OLD, "        s32 first = 1;\n        R1RGBA *source = data->m_sources[index];\n\n")],
    # the positions' source loaded before the format call (58, and the load moves)
    "source_first": [(_POS, "        source = data->m_sources[index];\n" + _POS.replace("        source = data->m_sources[index];\n", ""))],
    # the declarations of source and first swapped (59)
    "decl_swap": [(_DECL, "    s32 first;\n    u8 *source;\n")],
    # the normals' GQR value type first (60: the table addresses' volatile registers)
    "nor_type_first": [(_NV, "        u32 value = types[desc->type[1]] | (fracs[desc->type[1]] << 8);\n")],
    # the normals' size before the GQR value (56, the same)
    "nor_size_first": [(_NB, "        u32 value = (fracs[desc->type[1]] << 8) | types[desc->type[1]];\n\n"
                             "        size = sizes[desc->type[1]];\n"
                             "        extra = desc->frac[1] != 0 ? size * 6 : 0;\n"
                             "        *gqr = value | (value << 16);\n")],
    # the object parameter passed to fn_80444A2C (one more value across the first loop: 685 instructions, 116)
    "object_call": [(_CALL, _CALL.replace("(atomic,", "(object,"))],
}
