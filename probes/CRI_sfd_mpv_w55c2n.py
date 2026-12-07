exec(open("probes/CRI_sfd_mpv_w55c2a.py").read().split("REPL = {\"base\"")[0])
F0 = "s32 fn_803F4084(SfdMpvHn *hn) {"
FE = """        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);
    }
    return 0;
}
"""
SCORE = ["fn_803F4084"]
REPL = {"Dp": [(O, D), (F0, "#pragma push\n#pragma opt_propagation off\n" + F0), (FE, FE + "#pragma pop\n")]}
