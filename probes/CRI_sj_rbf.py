ALTS = {
    'dst': ('''memcpy(sj->buf + ofs + sj->bufsize, ck->data, n);''', [
'''memcpy(sj->buf + sj->bufsize + ofs, ck->data, n);''',
'''memcpy(&sj->buf[ofs] + sj->bufsize, ck->data, n);''',
'''memcpy(&sj->buf[ofs + sj->bufsize], ck->data, n);''',
'''memcpy(&sj->buf[sj->bufsize + ofs], ck->data, n);''',
'''memcpy(sj->bufsize + (ofs + sj->buf), ck->data, n);''',
'''memcpy(sj->bufsize + (sj->buf + ofs), ck->data, n);''',
'''memcpy(ofs + sj->buf + sj->bufsize, ck->data, n);''',
]),
    'decl': ('''    s32 ofs;
    s32 end;
    s32 n;
''', ['''    s32 n;
    s32 ofs;
    s32 end;
''', '''    s32 end;
    s32 n;
    s32 ofs;
''', '''    s8 *buf;
    s32 ofs;
    s32 end;
    s32 n;
''']),
}
