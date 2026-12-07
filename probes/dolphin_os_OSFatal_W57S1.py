"""Wave 57 (agent S1): ScreenReport's clear loop - dead values the front end keeps.

The front end deletes a dead `d = 3 * (i / 8);` (wave 56), but a value that is only read by
another dead assignment, or only by itself, may survive its dead-assignment pass and reach
strength reduction, where a product of i / 8 processed before 24 * (i / 8) takes the first new
register (the one value numbering may rewrite as a copy)."""
SCORE = ['ScreenReport']
D0 = '    u32 i;\n    s32 xpos;\n    u8 *ptr;\n'
D1 = '    u8 *ptr;\n    u32 i;\n    s32 xpos;\n'
CL = '            j = 24 * (i / 8) + (i % 8);\n            image[j + 0] = 0;'
ST = '            image[j + 16] = 0;\n        }\n        string ='
NL = '    u32 n;\n'


def pre(stmt, decl=''):
    """ptr first, `stmt` before j in the clear loop, `decl` after n."""
    r = [(D0, D1), (CL, '            ' + stmt + '\n' + CL)]
    if decl:
        r.append((NL, NL + decl))
    return r


def post(stmt, decl=''):
    r = [(D0, D1), (ST, '            image[j + 16] = 0;\n            ' + stmt + '\n        }\n        string =')]
    if decl:
        r.append((NL, NL + decl))
    return r


REPL = {
    'pf': [(D0, D1)],
    'chain_de': pre('d = 3 * (i / 8);\n            e = d;', '    u32 d;\n    u32 e;\n'),
    'chain_kn': pre('k = 3 * (i / 8);\n            n = k;'),
    'chain_nt': pre('n = 3 * (i / 8);\n            texel = n;'),
    'acc_d': pre('d += 3 * (i / 8);', '    u32 d;\n'),
    'self_d': pre('d = 3 * (i / 8);\n            d = d;', '    u32 d;\n'),
    'chain3': pre('d = 3 * (i / 8);\n            e = d;\n            e = e;', '    u32 d;\n    u32 e;\n'),
    'chain_dd': pre('d = 3 * (i / 8);\n            e = d + 1;', '    u32 d;\n    u32 e;\n'),
}

# A named local holding the row i / 8: if the front end makes IT the induction (a named local's
# register is below value numbering's range), the product's start LI is not rewritten as a copy.
CJ = '            j = 24 * (i / 8) + (i % 8);\n            image[j + 0] = 0;'


def row(var, stmt=None, decl=None, where='last'):
    r = [(D0, D1)]
    r.append((CJ, (stmt or ('            %s = i / 8;\n            j = 24 * %s + (i %% 8);' % (var, var))) + '\n            image[j + 0] = 0;'))
    if decl:
        if where == 'last':
            r.append((NL, NL + decl))
        elif where == 'first':
            r.append((D1, decl + D1))
        elif where == 'afteri':
            r.append(('    u32 i;\n', '    u32 i;\n' + decl))
    return r


REPL.update({
    'row_r_last': row('r', decl='    u32 r;\n'),
    'row_r_first': row('r', decl='    u32 r;\n', where='first'),
    'row_r_afteri': row('r', decl='    u32 r;\n', where='afteri'),
    'row_k': row('k'),
    'row_n': row('n'),
    'row_texel': row('texel'),
    'row_j': row('j', stmt='            j = i / 8;\n            j = 24 * j + (i % 8);'),
    'row_r_sum': row('r', stmt='            r = i / 8;\n            j = (i % 8) + 24 * r;', decl='    u32 r;\n'),
})

# An expression statement that only computes a product: the front end keeps it (it has no
# dead-assignment to delete), strength reduction gives it the first new register, and the dead
# copy is then deleted - the clear loop's 24 * (i / 8) keeps its own `li` (micro harness: no MR).
REPL.update({
    'x3': pre('3 * (i / 8);'),
    'xv3': pre('(void)(3 * (i / 8));'),
    'x16': pre('16 * (i / 8);'),
    'xsh1': pre('(i / 8) << 1;'),
    'xi3': pre('i * 3;'),
    'xi2': pre('i * 2;'),
    'xif3': pre('if (3 * (i / 8)) {\n            }'),
    'x3_post': post('3 * (i / 8);'),
    'xi3_post': post('i * 3;'),
})
REPL.update({
    'xvi3': pre('(void)(i * 3);'),
    'xvi': pre('(void)i;'),
    'xish1': pre('i << 1;'),
    'xaddr': pre('(void)&image[i];'),
    'xcomma': [(D0, D1), ('            j = 24 * (i / 8) + (i % 8);\n            image[j + 0] = 0;',
                          '            j = (i * 3, 24 * (i / 8) + (i % 8));\n            image[j + 0] = 0;')],
})

# Results (wave 57, GC/1.2.5n, rows on ScreenReport against the wave 56 source; pf = pointer first):
#   pf 101; chain_de 108, chain_kn 101, chain_nt 101, chain3 113, chain_dd 108 (the front end deletes
#   every chain whole - the extra rows come from the new locals); acc_d 279 (267 instructions: the
#   accumulator stays); self_d 159; row_r_last 108, row_r_first 106, row_r_afteri 106, row_k 101,
#   row_n 101, row_texel 101, row_j 173, row_r_sum 108 (all keep the copy);
#   x3 152, xv3 152, x16 152, xsh1 152, x3_post 202 (a dead product of i / 8 in each of the eight
#   unrolled copies); xif3 101 (deleted); xvi3 101 ((void) makes i * 3 a step-24 induction);
#   xvi 101; xaddr 101;
#   xi3 0, xi2 0, xish1 0, xi3_post 0, xcomma 0 - a product of i itself as an expression statement
#   (or a comma operand): strength reduction gives it the first new register and 24 * (i / 8)
#   keeps its li. Kept: xi3 with the pointer first (main.dol: OK with the unit Matching).
