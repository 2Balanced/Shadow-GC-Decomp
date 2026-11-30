"""Wave 45 (t1): vfDisp_0x64: the callees' parameter types (an int passed to a u32 parameter is
a conversion node of its own, wave 44)."""
ALTS = {
    "m": ("void *fn_80012684(void *loader, int slot, int kind);",
          ["void *fn_80012684(void *loader, u32 slot, int kind);", "void *fn_80012684(void *loader, int slot, u32 kind);",
           "void *fn_80012684(void *loader, u32 slot, u32 kind);", "void *fn_80012684(void *loader, long slot, int kind);"]),
    "o": ("void *fn_8001258C(void *loader, int handle, const char *name);",
          ["void *fn_8001258C(void *loader, u32 handle, const char *name);", "void *fn_8001258C(void *loader, long handle, const char *name);"]),
    "r": ("boost::shared_ptr<EnemyRender> fn_802CDB08(int slot,",
          ["boost::shared_ptr<EnemyRender> fn_802CDB08(u32 slot,", "boost::shared_ptr<EnemyRender> fn_802CDB08(long slot,"]),
}
ALTS_MODE = "cross"
