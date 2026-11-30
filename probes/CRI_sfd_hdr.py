ALTS = {
    "l1": ("""        if (fn_80401C64(sfh, id, &v74) != 0 && v74 != 0) {
            goto found_c0;
        }""", [
        """        if (fn_80401C64(sfh, id, &v74) == 0 || v74 == 0) {
            continue;
        }
        goto found_c0;""",
        """        if (fn_80401C64(sfh, id, &v74) != 0) {
            if (v74 != 0) {
                goto found_c0;
            }
        }""",
        """        if (!(fn_80401C64(sfh, id, &v74) != 0 && v74 != 0)) {
            continue;
        }
        break;""",
    ]),
}
ALTS["q"] = ("""    q->total += n;
    i = q->hidx + 1;
    q->hist[i % 32] = q->total;
    q->hidx = i;""", [
    """    q->total += n;
    q->hist[(q->hidx + 1) % 32] = q->total;
    q->hidx++;""",
    """    q->total += n;
    i = q->hidx;
    q->hist[(i + 1) % 32] = q->total;
    q->hidx = i + 1;""",
    """    q->total += n;
    i = q->hidx + 1;
    q->hidx = i;
    q->hist[i % 32] = q->total;""",
    """    s32 t;
    q->total += n;
    t = q->total;
    i = q->hidx + 1;
    q->hist[i % 32] = t;
    q->hidx = i;""",
    """    q->total += n;
    q->hist[++q->hidx % 32] = q->total;""",
])
ALTS["s"] = ("""    SfdHdrSub *sub;
    if (hn->info.valid == 0) {
        return -1;
    }
    sub = &hn->info.sub;
    if (sub->valid != 0) {
        return sub->val;
    }
    return -1;""", [
    """    if (hn->info.valid == 0) {
        return -1;
    }
    return SfdHdrSubVal(&hn->info.sub);""",
    """    SfdHdrSub *sub = &hn->info.sub;
    if (hn->info.valid == 0) {
        return -1;
    }
    if (sub->valid == 0) {
        return -1;
    }
    return sub->val;""",
])
