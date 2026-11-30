ALTS = {}
ALTS["s"] = ("""    SfdHdrSub *sub;
    if (hn->info.valid == 0) {
        return -1;
    }
    sub = &hn->info.sub;
    if (sub->valid != 0) {
        return sub->val;
    }
    return -1;""", [
"""    SfdHdrSub *sub = (SfdHdrSub *)((u8 *)hn + 0xD4);
    if (hn->info.valid == 0) {
        return -1;
    }
    if (sub->valid != 0) {
        return sub->val;
    }
    return -1;""",
"""    SfdHdrInfo *info = &hn->info;
    SfdHdrSub *sub = &info->sub;
    if (info->valid == 0) {
        return -1;
    }
    return SfdHdrSubVal(sub);""",
"""    if (hn->info.valid == 0) {
        return -1;
    }
    return SfdHdrSubVal2(hn->info.sub.x00 ? &hn->info.sub : &hn->info.sub);""",
"""    SfdHdrSub *sub = &hn->info.sub;
    if (hn->info.valid != 0) {
        if (sub->valid != 0) {
            return sub->val;
        }
    }
    return -1;""",
"""    s32 ret = -1;
    SfdHdrSub *sub = &hn->info.sub;
    if (hn->info.valid != 0 && sub->valid != 0) {
        ret = sub->val;
    }
    return ret;""",
"""    SfdHdrSub *const sub = &hn->info.sub;
    if (hn->info.valid == 0) {
        return -1;
    }
    if (sub->valid != 0) {
        return sub->val;
    }
    return -1;""",
])
