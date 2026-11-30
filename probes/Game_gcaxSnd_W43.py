"""Wave 43: fn_8043F70C (retail: loader r27, command r28, count r29, base r30, result r31)."""
SCORE = ["fn_8043F70C"]
HEAD = 'int fn_8043F70C(GcaxLoader *loader) {\n    int error;\n    u32 *file;\n    u32 *command;\n    u32 *base;\n    int result;\n    int count;\n'
CHK = "    error = GcaxCheckLoader(loader);\n    if (error != 0) {\n        return error;\n    }\n"
INIT = "    result = 0;\n    count = file[7] >> 4;\n"
REPL = {
    "base": [],
    # one variable for the check's result and the loop's
    "shared_result": [(HEAD, 'int fn_8043F70C(GcaxLoader *loader) {\n    u32 *file;\n    u32 *command;\n    u32 *base;\n    int result;\n    int count;\n'),
                      (CHK, "    result = GcaxCheckLoader(loader);\n    if (result != 0) {\n        return result;\n    }\n")],
    "shared_result_first": [(HEAD, 'int fn_8043F70C(GcaxLoader *loader) {\n    int result;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n'),
                      (CHK, "    result = GcaxCheckLoader(loader);\n    if (result != 0) {\n        return result;\n    }\n")],
    "result_init_top": [(HEAD, 'int fn_8043F70C(GcaxLoader *loader) {\n    int result = 0;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n'),
                        (INIT, "    count = file[7] >> 4;\n")],
    "result_init_top2": [(HEAD, 'int fn_8043F70C(GcaxLoader *loader) {\n    int error;\n    u32 *file;\n    u32 *command;\n    u32 *base;\n    int result = 0;\n    int count;\n'),
                        (INIT, "    count = file[7] >> 4;\n")],
}
H2 = 'int fn_8043F70C(GcaxLoader *loader) {\n    int result = 0;\n    u32 *base;\n    int count;\n    u32 *command;\n    u32 *file;\n    int error;\n'
LOOP = "    while (count-- > 0) {\n"
CONT = "        if (command[1] == 0xFFFFFFFF) {\n            continue;\n        }\n"
REPL["rt_for_dec"] = REPL["result_init_top"] + [(LOOP, "    for (; count > 0; count--) {\n")]
REPL["rt_ne"] = REPL["result_init_top"] + [(LOOP, "    while (count-- != 0) {\n")]
REPL["rt_count_init_decl"] = [(HEAD, 'int fn_8043F70C(GcaxLoader *loader) {\n    int result = 0;\n    u32 *base;\n    u32 *command;\n    u32 *file;\n    int error;\n'),
                              (INIT, "    int count = file[7] >> 4;\n")]
REPL["rt_count_top"] = [(HEAD, 'int fn_8043F70C(GcaxLoader *loader) {\n    int result = 0;\n    u32 *base;\n    int count = 0;\n    u32 *command;\n    u32 *file;\n    int error;\n'),
                              (INIT, "    count = file[7] >> 4;\n")]
REPL["rt_count_first_decl"] = [(HEAD, 'int fn_8043F70C(GcaxLoader *loader) {\n    int count;\n    int result = 0;\n    u32 *base;\n    u32 *command;\n    u32 *file;\n    int error;\n'),
                              (INIT, "    count = file[7] >> 4;\n")]
