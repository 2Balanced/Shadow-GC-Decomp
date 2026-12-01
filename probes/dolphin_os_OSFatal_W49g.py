"""Wave 49 (agent s1), round 7: retail's xfb is not pushed by cost (this source: cost 17, used once
per line). If the line restart is a loop the compiler recognises (not a goto), the line start's
uses are loop-weighted. Line loops written with for/while/do instead of the label."""
SCORE = ["ScreenReport"]
HEAD = "next:\n    if (xfbH - 24 < y) {\n        return;\n    }\n"
G = "            goto next;\n"
TAIL = "        ptr += width * 2;\n        xpos += width;\n    }\n}\n\nstatic void ConfigureVideo"
NL = "            y += leading;\n            goto next;\n"
REPL = {
    "for_goto": [(HEAD, "    for (;;) {\n    if (xfbH - 24 < y) {\n        return;\n    }\n"),
                 (TAIL, "        ptr += width * 2;\n        xpos += width;\n    }\n    return;\n    next:;\n    }\n}\n\nstatic void ConfigureVideo")],
    "for_cont_flag": [(HEAD, "    for (;;) {\n    if (xfbH - 24 < y) {\n        return;\n    }\n"),
                      ("            ++string;\n" + NL, "            ++string;\n            y += leading;\n            break;\n"),
                      (NL, "            y += leading;\n            break;\n"),
                      (TAIL, "        ptr += width * 2;\n        xpos += width;\n    }\n    if (!*string) {\n        return;\n    }\n    }\n}\n\nstatic void ConfigureVideo")],
    "while_y": [(HEAD, "    while (xfbH - 24 >= y) {\n"),
                (TAIL, "        ptr += width * 2;\n        xpos += width;\n    }\n    return;\n    next:;\n    }\n}\n\nstatic void ConfigureVideo")],
    "for_y": [(HEAD, "    for (; y <= xfbH - 24; ) {\n"),
              (TAIL, "        ptr += width * 2;\n        xpos += width;\n    }\n    return;\n    next:;\n    }\n}\n\nstatic void ConfigureVideo")],
    "do_goto": [(HEAD, "    do {\n    if (xfbH - 24 < y) {\n        return;\n    }\n"),
                (TAIL, "        ptr += width * 2;\n        xpos += width;\n    }\n    return;\n    next:;\n    } while (1);\n}\n\nstatic void ConfigureVideo")],
}
