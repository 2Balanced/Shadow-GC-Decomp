r'''RenderWare/RpWorldStream.c (wave 43): fn_80454CE4 (world sector reader) with common
subexpressions off (the sector stays a scratch register for the stores before the first call, as
in retail), and where its size variables are declared.'''
import os

A = "u32 *fn_80454CE4(void *stream, u8 **cursor, u32 *object, u32 flags) {"
PRE = "#pragma opt_common_subs off\n"
POST = "#pragma opt_common_subs reset\n"
TOP0 = '''    u32 *base;
    s32 status = 1;
    u32 version;
    s32 header[11];
'''
S0 = '''        if (header[2] != 0) {
            u32 size;

            size = header[2] * 12;'''
S1 = '''        if (header[2] != 0) {
            size = header[2] * 12;'''
T0 = '''            u32 size = header[1] * 8;
'''
T1 = '''            size = header[1] * 8;
'''
ST0 = '''                u32 stride;
                s32 i;

                stride = ((u16 *)base)[65] * 8;
'''
ST1 = '''                stride = ((u16 *)base)[65] * 8;
'''


def top(extra):
    return TOP0 + extra


REPL = {
    "cse": [(A, PRE + A)],
    "size_top": [(A, PRE + A), (TOP0, top("    u32 size;\n")), (S0, S1), (T0, T1)],
    "size_top_first": [(A, PRE + A), (TOP0, "    u32 size;\n" + TOP0), (S0, S1), (T0, T1)],
    "all_top": [(A, PRE + A), (TOP0, top("    u32 size;\n    u32 stride;\n    s32 i;\n")), (S0, S1), (T0, T1), (ST0, ST1)],
    "all_top2": [(A, PRE + A), (TOP0, top("    u32 stride;\n    u32 size;\n    s32 i;\n")), (S0, S1), (T0, T1), (ST0, ST1)],
    "all_top3": [(A, PRE + A), (TOP0, top("    s32 i;\n    u32 stride;\n    u32 size;\n")), (S0, S1), (T0, T1), (ST0, ST1)],
}

_text = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare",
                          "RpWorldStream.c"), encoding="utf-8").read()
_a = _text.index(A)
_b = _text.index("\n}\n", _a) + 3
_END = _text[_b - 60:_b]
for _k in REPL:
    REPL[_k] = REPL[_k] + [(_END, _END + POST)]
SCORE = ["fn_80454CE4"]
C0 = '''static inline void SectorConvertTriangles(u32 *sector, const s32 *header) {
    s32 i;

    for (i = 0; i < header[1]; i++) {
        u32 packed[2];

        u32 *source = (u32 *)sector[1] + i * 2;

        packed[0] = source[0];
        packed[1] = source[1];
        ((u16 *)sector[1])[i * 4] = ((u16 *)packed)[1];
        ((u16 *)sector[1])[i * 4 + 1] = ((u16 *)packed)[2];
        ((u16 *)sector[1])[i * 4 + 2] = ((u16 *)packed)[3];
        ((u16 *)sector[1])[i * 4 + 3] = ((u16 *)packed)[0];
    }
}'''
CV = {
    "c_packed_out": C0.replace('''    s32 i;

    for (i = 0; i < header[1]; i++) {
        u32 packed[2];
''', '''    u32 packed[2];
    s32 i;

    for (i = 0; i < header[1]; i++) {
'''),
    "c_tri_ptr": C0.replace('''        ((u16 *)sector[1])[i * 4] = ((u16 *)packed)[1];
        ((u16 *)sector[1])[i * 4 + 1] = ((u16 *)packed)[2];
        ((u16 *)sector[1])[i * 4 + 2] = ((u16 *)packed)[3];
        ((u16 *)sector[1])[i * 4 + 3] = ((u16 *)packed)[0];''', '''        ((u16 *)((u32 *)sector[1] + i * 2))[0] = ((u16 *)packed)[1];
        ((u16 *)((u32 *)sector[1] + i * 2))[1] = ((u16 *)packed)[2];
        ((u16 *)((u32 *)sector[1] + i * 2))[2] = ((u16 *)packed)[3];
        ((u16 *)((u32 *)sector[1] + i * 2))[3] = ((u16 *)packed)[0];'''),
    "c_src_i4": C0.replace("u32 *source = (u32 *)sector[1] + i * 2;", "u32 *source = (u32 *)((u16 *)sector[1] + i * 4);"),
    "c_unsigned": C0.replace("    s32 i;\n", "    u32 i;\n").replace("i < header[1]", "i < (u32)header[1]"),
}
for k, v in CV.items():
    assert v != C0, k
    REPL[k] = [(A, PRE + A), (C0, v), (_END, _END + POST)]
