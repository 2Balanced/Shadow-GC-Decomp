# Wave 43: RwStreamOpen (fn_80481368): the file case's open written in the initialiser instead of
# through the nested inline StreamOpenFile (and the memory case likewise).
SCORE = ["fn_80481368"]
OLDFILE = """    case 2: {
        void *file = StreamOpenFile((const char *)data, accessType);
        if (file) {"""
NEWFILE = """    case 2: {
        void *file = NULL;

        switch (accessType) {
        case 1:
            file = fn_8047A178((const char *)data, "rb");
            break;
        case 2:
            file = fn_8047A178((const char *)data, "wb");
            break;
        case 3:
            file = fn_8047A178((const char *)data, "ab");
            break;
        default:
            RWERROR((0xD));
            break;
        }
        if (file) {"""
REPL = {
    "asis": [],
    "fileexp": [(OLDFILE, NEWFILE)],
}
