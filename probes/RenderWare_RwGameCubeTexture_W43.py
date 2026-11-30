"""Wave 43 (w5): fn_8049A518: GXInitTexObj's declared parameter types (argument scheduling)."""
import itertools
SCORE = ["fn_8049A518", "fn_80499C38"]
OLD = """void GXInitTexObj(GXTexObj *obj, void *image_ptr, u16 width, u16 height, GXTexFmt format,
                  GXTexWrapMode wrap_s, GXTexWrapMode wrap_t, GXBool mipmap);"""
HDR = {}
for fmt, wrap, mip in itertools.product(("GXTexFmt", "RwInt32", "u32"), ("GXTexWrapMode", "u32", "RwInt32", "u8"), ("GXBool", "u32", "int")):
    new = ("void GXInitTexObj(GXTexObj *obj, void *image_ptr, u16 width, u16 height, %s format,\n"
           "                  %s wrap_s, %s wrap_t, %s mipmap);") % (fmt.replace("RwInt32", "int"), wrap.replace("RwInt32", "int"), wrap.replace("RwInt32", "int"), mip)
    HDR["%s_%s_%s" % (fmt, wrap, mip)] = {"dolphin/gx.h": [(OLD, new)]}
