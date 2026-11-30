"""Wave 45 (c3): sud.c's init, the count's increment and the banner store."""
ALTS = {
    "inc": ("    sud_init_count++;\n    sud_version = sud_build;\n", [
        "    sud_version = sud_build;\n    sud_init_count++;\n",
        "    sud_init_count = sud_init_count + 1;\n    sud_version = sud_build;\n",
        "    sud_init_count += 1;\n    sud_version = (const char *)sud_build;\n",
        "    sud_version = (char *)sud_build;\n    sud_init_count++;\n",
        "    sud_init_count++;\n    sud_version = (char *)sud_build;\n",
    ]),
    "ver": ("static const char *sud_version;\n", [
        "static char *sud_version;\n",
        "static const char *volatile sud_version;\n",
        "static void *sud_version;\n",
    ]),
}
