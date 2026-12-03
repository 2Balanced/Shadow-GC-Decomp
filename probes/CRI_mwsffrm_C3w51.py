SCORE = ["fn_804026E8"]
SIG = "/* The picture header callback: records the picture type and GOP position of each video packet. */\nvoid fn_804026E8(MwPly *ply, void *buf, Sint32 len) {"
CORE = """    gopTop = 0;
    if (fn_80401C64(sfh, 0xE0, &seq) != 1 || seq != 1) {
        gopTop = 0;
    } else if (fn_80400338(sfh, 0xE0, &pstr) != 1) {
        gopTop = 0;
    } else if (pstr == 3) {
        gopTop = 1;
    }
    if (fn_8040102C(sfh, &tr) != 1) {
        tmpRef = -1;
    } else {
        tmpRef = tr;
    }
    if (fn_803FF848(sfh, 0xE0, &code) != 1) {
        type = 0x11;
    } else {
        switch (code) {
        case 1:
            type = 0x21;
            break;
        case 3:
            type = 0x51;
            break;
        case 6:
            type = 0x61;
            break;
        case 0:
        case 2:
        case 4:
        case 5:
        case 7:
        case 8:
        default:
            type = 0x11;
            break;
        }
    }
    idx = ply->hdrIdx;
    ply->hdr[idx].no = ply->nHdr - 1;
    ply->hdr[idx].gopTop = gopTop;
    ply->hdr[idx].tmpRef = tmpRef;
    ply->hdr[idx].type = type;
    ply->hdr[idx].valid = 1;
    ply->hdrIdx++;
    ply->hdrIdx = ply->hdrIdx % 8;
"""
DECL = """    Sint32 pstr;
    Sint32 seq;
    Sint32 tr;
    Sint32 code;
    Sint32 tmpRef;
    Sint32 type;
    Sint32 gopTop;
    Sint32 idx;
"""
INL = "static inline void mwsffrm_ReadHdr(MwPly *ply, void *sfh) {\n" + DECL + CORE + "}\n\n"
NEWF = """void fn_804026E8(MwPly *ply, void *buf, Sint32 len) {
    Sint32 vid;
    void *sfh;
    ply->nHdr++;
    if (len < 0x800 || buf == NULL) {
        return;
    }
    sfh = fn_80401FEC(buf, len);
    if (sfh == NULL) {
        return;
    }
    if (fn_80401D54(sfh, &vid) != 1 || vid != 1) {
        fn_80401FC0(sfh);
        return;
    }
    mwsffrm_ReadHdr(ply, sfh);
    fn_80401FC0(sfh);
}
"""
import re
def build(inl, newf):
    return [("@@FN@@", "")] if False else None
REPL = {}
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "mwsffrm.c"), newline="").read().replace("\r\n", "\n")
i = src.index("void fn_804026E8(MwPly *ply, void *buf, Sint32 len) {")
j = src.index("\n}\n", i) + 3
OLDF = src[i:j]
REPL["inl"] = [(OLDF, INL + NEWF)]
INL2 = INL.replace("void mwsffrm_ReadHdr(MwPly *ply, void *sfh)", "void mwsffrm_ReadHdr(void *sfh, MwPly *ply)")
REPL["inl2"] = [(OLDF, INL2 + NEWF.replace("mwsffrm_ReadHdr(ply, sfh)", "mwsffrm_ReadHdr(sfh, ply)"))]
INL3 = INL.replace("    ply->hdrIdx = ply->hdrIdx % 8;\n", "    ply->hdrIdx = ply->hdrIdx % 8;\n    fn_80401FC0(sfh);\n")
REPL["inl3"] = [(OLDF, INL3 + NEWF.replace("    mwsffrm_ReadHdr(ply, sfh);\n    fn_80401FC0(sfh);\n", "    mwsffrm_ReadHdr(ply, sfh);\n"))]
# inline for the gop-top flag + tmpRef + type only, record outside
