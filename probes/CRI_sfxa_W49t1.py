"""Wave 49 (t1, tools/schedtrace.py): fn_803D1568 with the scheduler's pre-allocation pass off
(#pragma scheduling once = schedule after register allocation only; twice is the -O4 default)."""
SCORE = ["fn_803D1568"]
A = "/* Create. */\nSfxAHn *fn_803D1568(void) {"
B = "/* Finish. */"
REPL = {
    "once": [(A, "#pragma scheduling once\n" + A), (B, "#pragma scheduling twice\n" + B)],
    "once_reset": [(A, "#pragma scheduling once\n" + A), (B, "#pragma scheduling reset\n" + B)],
    "off": [(A, "#pragma scheduling off\n" + A), (B, "#pragma scheduling twice\n" + B)],
}
