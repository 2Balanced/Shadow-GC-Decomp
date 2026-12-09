#!/usr/bin/env python3
"""schedsim: GC/2.7's instruction scheduler re-run in Python for one function, block by block, with
the rule behind every placement, checked against the compiler, next to retail's code, and with
what-if input orders.

    python tools/schedsim.py -u Unit -s NAME [--src FILE] [--sym SYMBOL] [-b N] [-p 0|1] [-g RE]
                             [-v] [--move "A<B,..."] [--order "#i #j ..."] [--all-orders]

    e.g. python tools/schedsim.py -u CRI/mpv_idct -s fn_803DF3A0
         python tools/schedsim.py -u CRI/sfd_mpv -s fn_803F770C --src build/t/x.c -b 7 -p 0 --all-orders

-u is the unit as in configure.py (its own compiler command is read from build.ninja), -s the
function's name as the compiler sees it (as tools/schedtrace.py -s), --src a variant source compiled
in its place (nothing in src/ is touched), --sym the object symbol when it differs (C++).  -b / -p /
-g select blocks (block index, pass, a regex on an instruction's text); -v also lists the nodes
still waiting for their ready cycle.  What-ifs re-run the selected block (give -b and -p) with
another INPUT order, i.e. what a different statement order would hand the scheduler: --move "8<5"
(input #8 placed in front of input #5; several comma-separated), --order "#0 #2 #1 ..." (the whole
order), --all-orders (every input order that keeps each of the compiler's DAG edges pointing
forward, blocks of up to 9 instructions: the distinct output orders, how many inputs give each).
Output goes to stdout; the object is written to build/schedsim_<unit>.o.

WHAT IT DOES.  It compiles the unit once under tools/schedtrace.py's tracer, which records every
block the scheduler runs on, both passes: the instructions in the order they reached it (the pcode
list: opcode, flags, operands with their register class and use/def bits), the compiler's DAG
(latency, height, ALAP, predecessor count, edges) and its picks; it also reads the machine model
the compiler selected and the function's final instruction order.  For every block it then
  1. rebuilds the DAG from the instructions alone (rules below) and compares every edge, latency,
     height, ALAP and predecessor count with the compiler's ("dag: exact" or the differences);
  2. simulates the list scheduler with that machine model and compares the order with the
     compiler's ("sim: = compiler" or the first difference);
  3. prints each placement: cycle, input number #k, instruction, and why it was taken: "only ready
     one", or the rule it won by against each other ready candidate ("urgent (ALAP a <= cycle)",
     "frees N vs M", "height H vs h", "opcode class c vs C", "source order": it came first in the
     input and nothing beat it), the candidates the model refused that cycle with the reason
     ("IU1+IU2 busy", "IU2 holds #k, same register", "IU1 finished #k last cycle, same register",
     "LSU busy", "store behind store", "completion ring full"), and idle cycles with what waits;
  4. prints the block's instructions in their final (post-allocation, post-pass-1) order with the
     row each lands on in our object and retail's instruction on the same row, from
     build/GUPE8P/asm/<unit>.s, aligned by mnemonic ("~" registers differ, "*" the instruction
     differs, "(no retail row here)" an extra instruction of ours).

THE SCHEDULER (GC/2.7 mwcceppc.exe; tracer addresses in tools/schedtrace.py's docstring).  Pass 0
runs before register allocation on every block of more than two instructions except the entry and
exit blocks; pass 1 runs after allocation on the blocks whose "scheduled" flag (8) was cleared:
the entry and exit blocks, now with the prologue/epilogue, and blocks the allocator changed.
  DAG (edges from an earlier to a later input instruction, one per pair, the larger latency wins):
    register def -> later use: the def's latency; def -> later def and use -> later def: 0 for
    GPR/FPR/CR, the earlier instruction's latency for class 0 (XER, CTR, LR...); r2 and r13, and
    operands neither used nor defined (a call's argument list), are ignored, and an operand both
    used and defined (a call's r3) counts as a definition only;  load -> later store that may
    alias: load latency; store -> later load or store that may alias: store latency (alias is
    taken from the compiler's own edges, so a what-if keeps the compiler's alias answers);
    side-effect instructions (flag 0x80) chained (0);  a barrier (flag 0x100 or 0x1000000, or the
    model's serialise byte: mtctr, mtlr, sync ...) after every earlier and before every later
    instruction (0);  every instruction left without a successor -> the block's branch (MachineInfo
    +8 = 0).  Latency: the model table's byte +1, +2 for flag 0x20000000 without 1 or 8, lmw/stmw
    + operand count - 2.  Height = max(latency, edge + successor's height); critical path = the
    largest height; ALAP = critical path - height.
  List scheduling: for cycle 0, 1, ...: up to 2 picks (issue width), each the best READY node (all
    predecessors placed, ready cycle reached) that the model's can_issue accepts.  The input order
    is walked and a later node replaces the current best only when strictly better by the first
    rule that differs: urgent (ALAP <= cycle), frees more successors (it is their last unplaced
    predecessor), greater height, smaller opcode class (only where *(int *)0x5EA638 is set: every
    pass-0 block, no pass-1 block; class = opcode-info byte +9 at 0x5C0FA8 + 18 * opcode: 0 mr,
    1 stores/compares/mtctr, 2 arithmetic/shifts/rotates, 3 loads, 4 li/lis); otherwise the
    earlier input wins.  Placing a node raises each successor's ready cycle to cycle + edge
    latency; then the model's clock advances.
  The gekko machine model, MachineInfo 0x5D5B68, is what -proc gekko selects (scheduleinstructions
    0x507B90 switches on the -proc byte at 0x5EF096: 4 = gekko -> 0x5D5B68; 0x5D3988, the 750
    model, is taken for 2 and by default).  Issue width 2; opcode table at 0x5D5B90, 6 bytes per
    opcode: unit, latency, first-stage cycles, second-stage, third-stage, serialise.  can_issue
    0x57B180: refused while the six-entry completion ring is full; unit 2 (simple integer) goes to
    IU1 or IU2: refused when both are busy, and when one is busy refused if it has a GPR operand
    equal to the busy instruction's first operand when that operand is a GPR def, or to that of the
    instruction IU1/IU2 completed in the last clock advance; any other unit is refused while its
    slot is occupied (1 = IU1 only: mullw, divw...; 3 = load/store, then stage 4; 5 -> 6 -> 7 the
    FPU stages); a store is refused while stage 4 holds a store.  advance_clock 0x57AD60: busy
    counts go down; up to two finished instructions retire from the ring, in order; slots finish
    in the order 1, 4, 7, 8, 0, 2 (slot 5 directly only for opcodes 0xA8/0xA9); staged units move
    on when the next stage is free (3 -> 4, 5 -> 6 -> 7).  tools/schedtrace.py's docstring named
    the 750 model before wave 60; the compiler reads 0x5D5B68 (checked at run time through
    *(MachineInfo **)0x5E1858, printed in the first line), and only that model reproduces the
    traced choices.

Verified (wave 60, agent C1): DAG and order exact in every block of both passes for CRI/mpv_idct
fn_803DF3A0 (the matched source and ten probe variants, 5 blocks each), CRI/sfd_mpv fn_803F770C
(92 blocks, two sources) and CRI/sfd_time fn_803FC728 (21 blocks, single-precision FPU code).
Limits: only MachineInfo 0x5D5B68 is simulated (other -proc values are refused); units 9 and above
(not seen in this game's code) are treated as free; GC/2.7 only (other versions move the globals).
"""
import argparse
import difflib
import os
import re
import struct
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import alloctrace as A  # noqa: E402
import schedtrace as ST  # noqa: E402
import pprobe  # noqa: E402

GEKKO = 0x5D5B68
BRANCH_EXTRA = 0      # MachineInfo +8: the latency of the edge into the block's branch (0 for gekko)
NOPS = 0x200


class Tracer(ST.Tracer):
    """schedtrace's tracer plus the machine model and the function's final instruction order."""
    def __init__(self, want):
        super().__init__(want)
        self.model = None
        self.table = None
        self.classes = None
        self.final = []

    def on_bp(self, addr, ctx):
        if addr == ST.BP_SCHED_EXIT and self.inside and self.passno:
            seq = []
            b = self.u32(A.ADDRS[A.VERSION]["blocks"])
            while b:
                pc, last = self.u32(b + 0x14), self.u32(b + 0x18)
                while pc:
                    seq.append(pc)
                    if pc == last:
                        break
                    pc = self.u32(pc)
                b = self.u32(b)
            self.final = seq
        super().on_bp(addr, ctx)
        if addr == ST.BP_DAG and self.inside:
            mi = self.u32(ST.G["model"])
            self.blk["model"] = mi
            if self.table is None:
                self.model = mi
                self.mi = [self.u32(mi + 4 * k) for k in range(9)]
                tab = {GEKKO: 0x5D5B90}.get(mi)
                self.table = self.rd(tab, 6 * NOPS) if tab else None
                self.classes = self.rd(A.ADDRS[A.VERSION]["ops"], 18 * NOPS)


class Ins:
    def __init__(self, k, pc, op, opn, flags, args, row):
        self.k, self.pc, self.op, self.opn, self.flags, self.args = k, pc, op, opn, flags, args
        self.defs, self.uses = set(), set()
        for kind, c, fl, v, x in args:
            if kind != 0:
                continue
            if c == 4 and v in (2, 13):
                continue
            if not fl & 3:                      # neither used nor defined (a call's argument list)
                continue
            if fl & 2:                          # used and defined (a call's r3): a definition only
                self.defs.add((c, v))
            elif fl & 1:
                self.uses.add((c, v))
        a0 = args[0] if args else None
        self.first_def = a0[3] if a0 and a0[0] == 0 and a0[1] == 4 and a0[2] & 2 else None
        self.regs4 = set(v for kind, c, fl, v, x in args if kind == 0 and c == 4 and fl & 3)
        self.load, self.store = bool(flags & 2), bool(flags & 4)
        self.row = row

    def text(self):
        return "%-7s %s" % (self.op, ST.fmt_args({"op": self.op, "args": self.args}))


def model_info(t, ins):
    tab = t.table
    for it in ins:
        e = tab[6 * it.opn:6 * it.opn + 6]
        it.unit, lat, it.busy, it.st2, it.st3, ser = e[0], struct.unpack("b", e[1:2])[0], e[2], e[3], e[4], e[5]
        if it.flags & 0x20000000 and not it.flags & 9:
            lat += 2
        if it.opn in (0x27, 0x36):
            lat += len(it.args) - 2
        it.lat = lat
        it.barrier = bool(ser) or bool(it.flags & 0x100) or bool(it.flags & 0x1000000)
        it.side = bool(it.flags & 0x80)
        it.cls = t.classes[18 * it.opn + 9]


def build_dag(ins, alias):
    """alias(i, j) -> bool for two memory instructions (input indices into the original order)."""
    n = len(ins)
    succ = [dict() for _ in range(n)]

    def link(a, b, lat):
        if succ[a].get(b, -1) < lat:
            succ[a][b] = lat
    for i in range(n):
        a = ins[i]
        for j in range(i + 1, n):
            b = ins[j]
            for r in a.defs:
                if r in b.uses:
                    link(i, j, a.lat)
                if r in b.defs:
                    link(i, j, a.lat if r[0] == 0 else 0)
            for r in a.uses:
                if r in b.defs and r not in a.defs:
                    link(i, j, a.lat if r[0] == 0 else 0)
            if a.load and b.store and alias(a.k, b.k):
                link(i, j, a.lat)
            if a.store and (b.load or b.store) and alias(a.k, b.k):
                link(i, j, a.lat)
            if a.side and b.side:
                link(i, j, 0)
            if a.barrier or b.barrier:
                link(i, j, 0)
    if n and ins[-1].flags & 1:                 # left without successors: an edge to the branch
        for i in range(n - 1):
            if not succ[i]:
                link(i, n - 1, BRANCH_EXTRA)
    h = [0] * n
    for i in range(n - 1, -1, -1):
        h[i] = max([ins[i].lat] + [e + h[j] for j, e in succ[i].items()])
    crit = max(h) if h else 0
    preds = [0] * n
    for i in range(n):
        for j in succ[i]:
            preds[j] += 1
    return succ, h, [crit - x for x in h], preds


class Gekko:
    """MachineInfo 0x5D5B68: slots 0..8 (1 IU1, 2 IU2, 3/4 load-store stages, 5/6/7 the staged
    unit, 8, 0), six-entry completion ring retiring two a cycle in order."""
    def __init__(self):
        self.slot = [[None, 0] for _ in range(9)]
        self.ring = [[None, 0] for _ in range(6)]
        self.head = self.tail = self.used = 0
        self.free = 6
        self.last1 = self.last2 = None

    @staticmethod
    def dep(it, other):
        return other is not None and other.first_def is not None and other.first_def in it.regs4

    def refuse(self, it):
        """None when can_issue accepts it, else the reason."""
        if self.free == 0:
            return "completion ring full"
        u = it.unit
        if u == 2:
            a, b = self.slot[1][0] is None, self.slot[2][0] is None
            if not a and not b:
                return "IU1+IU2 busy"
            if not (a and b):
                occ, nm = (self.slot[2][0], "IU2") if a else (self.slot[1][0], "IU1")
                if self.dep(it, occ):
                    return "%s holds #%d, same register" % (nm, occ.k)
                if self.dep(it, self.last1):
                    return "IU1 finished #%d last cycle, same register" % self.last1.k
                if self.dep(it, self.last2):
                    return "IU2 finished #%d last cycle, same register" % self.last2.k
        elif u < 9 and self.slot[u][0] is not None:
            nm = {1: "IU1", 3: "LSU", 4: "LSU stage 2", 5: "unit 5"}.get(u, "unit %d" % u)
            return "%s busy (#%d)" % (nm, self.slot[u][0].k)
        if it.store and self.slot[4][0] is not None and self.slot[4][0].store:
            return "store behind store #%d" % self.slot[4][0].k
        return None

    def issue(self, it):
        u = it.unit
        self.used += 1
        self.free -= 1
        self.ring[self.tail] = [it, 0]
        self.tail = (self.tail + 1) % 6
        if u == 2 and self.slot[1][0] is None:
            u = 1
        if u < 9:
            self.slot[u] = [it, it.busy]

    def _done(self, k):
        it = self.slot[k][0]
        for e in self.ring:
            if e[0] is it:
                e[1] = 1
                break
        self.slot[k] = [None, 0]
        return it

    def advance(self):
        self.last1 = self.last2 = None
        for s in self.slot:
            if s[0] is not None and s[1]:
                s[1] -= 1
        for _ in range(2):
            if self.used and self.ring[self.head][1]:
                self.ring[self.head] = [None, 0]
                self.used -= 1
                self.free += 1
                self.head = (self.head + 1) % 6
            else:
                break
        for k in (1, 4, 7, 8, 0, 2):
            if self.slot[k][0] is not None and self.slot[k][1] == 0:
                it = self._done(k)
                if k == 1:
                    self.last1 = it
                elif k == 2:
                    self.last2 = it
        s5 = self.slot[5]
        if s5[0] is not None and s5[1] == 0 and s5[0].opn in (0xA8, 0xA9):
            self._done(5)
        for a, b, st in ((6, 7, "st3"), (5, 6, "st2"), (3, 4, "st2")):
            if self.slot[a][0] is not None and self.slot[a][1] == 0 and self.slot[b][0] is None:
                it = self.slot[a][0]
                self.slot[b] = [it, getattr(it, st)]
                self.slot[a] = [None, 0]


def schedule(ins, D, flag638, width=2):
    succ, h, alap, preds0 = D
    preds = preds0[:]
    ready = [0] * len(ins)
    unplaced = list(range(len(ins)))
    M = Gekko()
    out, log = [], []
    cycle = 0

    def frees(i):
        return sum(1 for j in succ[i] if preds[j] == 1)

    def better(c, b):
        bu, cu = alap[b] <= cycle, alap[c] <= cycle
        if bu != cu:
            return cu, "urgent (ALAP %d <= %d)" % (alap[c] if cu else alap[b], cycle)
        fc, fb = frees(c), frees(b)
        if fc != fb:
            return fc > fb, "frees %d vs %d" % (max(fc, fb), min(fc, fb))
        if h[c] != h[b]:
            return h[c] > h[b], "height %d vs %d" % (max(h[c], h[b]), min(h[c], h[b]))
        if flag638 and ins[c].cls != ins[b].cls:
            return ins[c].cls < ins[b].cls, "opcode class %d vs %d" % (min(ins[c].cls, ins[b].cls), max(ins[c].cls, ins[b].cls))
        return False, "source order"
    guard = 0
    while unplaced:
        for _ in range(width):
            best, refused, cands = None, [], []
            for i in unplaced:
                if preds[i] or ready[i] > cycle:
                    continue
                why = M.refuse(ins[i])
                if why:
                    refused.append((i, why))
                    continue
                cands.append(i)
                if best is None or better(i, best)[0]:
                    best = i
            waiting = [(i, ready[i]) for i in unplaced if not preds[i] and ready[i] > cycle]
            if best is None:
                log.append((cycle, None, [], refused, waiting))
                break
            beat = [(i, better(i, best)[1]) for i in cands if i != best]
            log.append((cycle, best, beat, refused, waiting))
            for j, e in succ[best].items():
                preds[j] -= 1
                ready[j] = max(ready[j], cycle + e)
            unplaced.remove(best)
            out.append(best)
            M.issue(ins[best])
        M.advance()
        cycle += 1
        guard += 1
        if guard > 20000:
            raise RuntimeError("no progress")
    return out, log


def canon(s):
    """One instruction (our objdump line or a retail asm line): numbers in decimal, symbols and
    branch targets as SYM, no blanks after commas."""
    s = s.strip()
    s = re.sub(r"\b[0-9a-f]+ <[^>]*>", "SYM", s)
    s = re.sub(r"[A-Za-z_.@$][\w.@$]*@(ha|h|l|sda21)\b", "SYM", s)
    s = re.sub(r"(?<![\w.])(lbl_|fn_|func_|\.L_|L_)[\w.]+", "SYM", s)
    s = re.sub(r"-?0x[0-9a-fA-F]+", lambda m: str(int(m.group(0), 16)), s)
    s = re.sub(r"\s*,\s*", ",", s)
    s = re.sub(r"\s+", " ", s)
    p = s.split(" ", 1)
    if len(p) == 2:                     # rotate-and-mask and subtract-immediate spellings as one form
        op, a = p[0], p[1].split(",")
        try:
            n = [int(x) for x in a[2:]]
        except ValueError:
            return s
        rl = lambda sh, mb, me: "rlwinm%s %s,%s,%d,%d,%d" % (op[len(op.rstrip(".")):], a[0], a[1], sh, mb, me)
        o = op.rstrip(".")
        if o == "slwi" and len(n) == 1:
            return rl(n[0], 0, 31 - n[0])
        if o == "srwi" and len(n) == 1:
            return rl((32 - n[0]) % 32, n[0], 31)
        if o == "clrlwi" and len(n) == 1:
            return rl(0, n[0], 31)
        if o == "clrrwi" and len(n) == 1:
            return rl(0, 0, 31 - n[0])
        if o == "rotlwi" and len(n) == 1:
            return rl(n[0], 0, 31)
        if o == "clrlslwi" and len(n) == 2:
            return rl(n[1], n[0] - n[1], 31 - n[1])
        if o == "extlwi" and len(n) == 2:
            return rl(n[1], 0, n[0] - 1)
        if o == "extrwi" and len(n) == 2:
            return rl((n[1] + n[0]) % 32, 32 - n[0], 31)
        if o == "subi" and len(n) == 1:
            return "addi %s,%s,%d" % (a[0], a[1], -n[0])
        if o in ("lis", "addis", "ori", "oris", "xori", "xoris", "andi", "andis") and a[-1].lstrip("-").isdigit():
            return "%s %s" % (op, ",".join(a[:-1] + [str(int(a[-1]) & 0xFFFF)]))
    return s


def norm(s):
    """Register-blind form of one instruction."""
    s = re.sub(r"\b[rf]\d+\b", "r", canon(s))
    return re.sub(r"\bcr\d\b", "cr", s)


def retail_rows(unit, sym):
    path = os.path.join(ROOT, "build", "GUPE8P", "asm", unit + ".s")
    if not os.path.exists(path):
        return None
    txt = open(path, encoding="utf-8").read()
    if ".fn %s," % sym not in txt:
        return None
    body = txt.split(".fn %s," % sym, 1)[1].split(".endfn", 1)[0]
    out = []
    for l in body.split("\n"):
        m = re.match(r"\s*/\*[^*]*\*/\s*(.*)$", l)
        if m:
            out.append(m.group(1).strip())
    return out


def our_rows(obj, sym):
    od = os.path.join(ROOT, "build", "binutils", "powerpc-eabi-objdump.exe")
    if not os.path.exists(od):
        return None
    dis = subprocess.run([od, "-dr", "--no-show-raw-insn", "--disassemble=" + sym, obj],
                         capture_output=True, text=True).stdout
    out = []
    for l in dis.splitlines():
        m = re.match(r"\s+[0-9a-f]+:\s+(R_PPC_\w+)\s+(\S+)", l)
        if m and out:                       # a relocation: the instruction's last operand is a symbol
            reloc = {"R_PPC_ADDR16_HA": "@ha", "R_PPC_ADDR16_LO": "@l", "R_PPC_ADDR16_HI": "@h",
                     "R_PPC_EMB_SDA21": "@sda21"}.get(m.group(1), "")
            ins = out[-1]
            if reloc:
                ins = re.sub(r"(-?\d+)(\(r\d+\))?$", lambda q: m.group(2) + reloc + (q.group(2) or ""), ins)
            elif m.group(1) in ("R_PPC_REL24", "R_PPC_REL14"):
                ins = ins.split()[0] + " " + m.group(2)
            else:
                ins = re.sub(r"\S+$", m.group(2), ins)
            out[-1] = ins
            continue
        m = re.match(r"\s+[0-9a-f]+:\s+(.*)$", l)
        if m:
            out.append(m.group(1).split("#")[0].strip())
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("-u", "--unit", required=True)
    ap.add_argument("-s", "--symbol", required=True)
    ap.add_argument("--sym", default="", help="object symbol when it differs from -s (C++)")
    ap.add_argument("--src", default="")
    ap.add_argument("-b", "--block", type=int, default=-1)
    ap.add_argument("-p", "--passno", type=int, default=-1)
    ap.add_argument("-g", "--grep", default="")
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--move", default="", help='what-if: "A<B,..." input #A placed before input #B')
    ap.add_argument("--order", default="", help='what-if: the whole input order, "#3 #0 #1 ..."')
    ap.add_argument("--all-orders", action="store_true",
                    help="what-if: schedule every input order that keeps the DAG (blocks of up to 9)")
    a = ap.parse_args()
    sym = a.sym or a.symbol
    cmd = pprobe.unit_cmd(a.unit)
    k = 2 if "sjiswrap" in cmd[0].lower() else 1
    ver = A.compiler_version(cmd[k - 1])
    if ver != "2.7":
        sys.exit("%s is built with %s; schedsim knows GC/2.7's scheduler only" % (a.unit, cmd[k - 1]))
    ST.use_version(ver)
    src = a.src
    if src and not os.path.exists(src):
        sys.exit("--src %s: no such file" % src)
    for ext in ("" if src else ".cpp", ".c", ".cp"):
        if not src or not os.path.exists(src):
            src = os.path.join(ROOT, "src", a.unit + ext)
    obj = os.path.join(ROOT, "build", "schedsim_" + os.path.basename(a.unit) + ".o")
    t = Tracer(lambda n: n == a.symbol)
    t.skip = ()
    code = t.run(cmd[k - 1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(a.unit), "-w", "off", "-c", src, "-o", obj], ROOT)
    if not t.blocks:
        sys.exit("no scheduled block of %s (compiler exit %s)" % (a.symbol, code))
    print("%s %s: machine model 0x%X (%s), %d scheduled blocks" % (a.unit, a.symbol, t.model or 0,
          "gekko" if t.model == GEKKO else "NOT SIMULATED", len(t.blocks)))
    if t.model != GEKKO:
        sys.exit("only MachineInfo 0x%X is simulated" % GEKKO)
    # rows: final pcode order -> our object rows -> retail rows
    row_of = {pc: r for r, pc in enumerate(t.final)}
    ours, retail = our_rows(obj, sym), retail_rows(a.unit, sym)
    rmap = {}
    if ours and retail:
        if len(ours) != len(t.final):
            print("note: %d instructions in the object, %d at the end of pass 1; rows are approximate" % (len(ours), len(t.final)))
        sm = difflib.SequenceMatcher(None, [norm(x).split()[0] for x in ours], [norm(x).split()[0] for x in retail], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag in ("equal", "replace") and i2 - i1 == j2 - j1:
                for d in range(i2 - i1):
                    rmap[i1 + d] = j1 + d
    elif not retail:
        print("note: no retail asm for %s in build/GUPE8P/asm/%s.s" % (sym, a.unit))
    whatif = a.move or a.order
    for blk in t.blocks:
        if a.block >= 0 and blk["index"] != a.block:
            continue
        if a.passno >= 0 and blk["pass"] != a.passno:
            continue
        N, order = blk.get("nodes", {}), blk.get("order", [])
        if not order:
            continue
        ins = []
        for kk, n in enumerate(order):
            pc = N[n]["pc"]
            p = blk["pre"][pc]
            ins.append(Ins(kk, pc, p["op"], p["opn"], p["flags"], p["args"], row_of.get(pc)))
        if a.grep and not any(re.search(a.grep, it.text(), re.I) for it in ins):
            continue
        model_info(t, ins)
        num = {n: kk for kk, n in enumerate(order)}
        tedge = {}
        for n in order:
            for s, l in N[n]["succ"]:
                if s in num:
                    tedge[(num[n], num[s])] = l
        alias = lambda i, j: (min(i, j), max(i, j)) in tedge
        D = build_dag(ins, alias)
        succ, h, alap, preds = D
        ours_e = {(i, j): l for i in range(len(ins)) for j, l in succ[i].items()}
        dag_bad = []
        for kk in range(len(ins)):
            x = N[order[kk]]
            if (ins[kk].lat, h[kk], alap[kk], preds[kk]) != (x["lat"], x["height"], x["alap"], x["preds"]):
                dag_bad.append("#%d lat/height/alap/preds ours %s compiler %s" % (kk, (ins[kk].lat, h[kk], alap[kk], preds[kk]), (x["lat"], x["height"], x["alap"], x["preds"])))
        for e in sorted(set(ours_e) | set(tedge)):
            if ours_e.get(e) != tedge.get(e):
                dag_bad.append("edge #%d->#%d ours %s compiler %s" % (e[0], e[1], ours_e.get(e), tedge.get(e)))
        flag638 = bool(blk.get("flag638"))
        out, log = schedule(ins, D, flag638)
        comp = [num[fb["pick"]] for fb in blk["picks"] if fb.get("pick")]
        print()
        print("block %d  pass %d (%s)  %d instructions  critical path %d%s  dag: %s  sim: %s"
              % (blk["index"], blk["pass"], "before allocation" if blk["pass"] == 0 else "after allocation",
                 len(ins), max(h) if h else 0, "  [opcode-class tiebreak on]" if flag638 else "",
                 "exact" if not dag_bad else "%d differences" % len(dag_bad),
                 "= compiler" if out == comp else "DIFFERS from the compiler"))
        for d in dag_bad[:12]:
            print("    dag: " + d)
        for it in ins:
            print("  #%-3d %-40s lat %d height %-3d alap %-3d preds %d" % (it.k, it.text()[:40], it.lat, h[it.k], alap[it.k], preds[it.k]))
        if out != comp:
            kd = next((i for i in range(min(len(out), len(comp))) if out[i] != comp[i]), min(len(out), len(comp)))
            print("    first difference at placement %d: sim #%s, compiler #%s" % (kd, out[kd] if kd < len(out) else "-", comp[kd] if kd < len(comp) else "-"))
        print("  schedule:")
        for cyc, best, beat, refused, waiting in log:
            notes = []
            if best is not None:
                groups = {}
                for i, why in beat:
                    groups.setdefault(why, []).append("#%d" % i)
                notes += ["over %s: %s" % (",".join(v), w) for w, v in groups.items()]
                if not beat:
                    notes.append("only ready one" if not refused else "")
            for i, why in refused:
                notes.append("#%d refused: %s" % (i, why))
            if (best is None or a.verbose) and waiting:
                notes.append("waiting: " + ",".join("#%d@%d" % w for w in waiting))
            notes = [x for x in notes if x]
            if best is None and not notes:
                continue
            line = "    cycle %-3d %s" % (cyc, ("#%-3d %-34s" % (best, ins[best].text()[:34])) if best is not None else "     %-34s" % "(nothing issued)")
            print(line + ("  " + "; ".join(notes) if notes else ""))
        # final order with retail
        fin = sorted([it for it in ins if it.row is not None], key=lambda it: it.row)
        if fin and ours:
            print("  final rows (after pass 1), ours | retail:")
            for it in fin:
                r = it.row
                o = ours[r] if r < len(ours) else "?"
                rr = rmap.get(r)
                rt = retail[rr] if (retail and rr is not None) else "(no retail row here)"
                mark = " " if canon(o) == canon(rt) else "~" if norm(o) == norm(rt) else "*"
                print("    row %-4d #%-3d %-30s %s %s" % (r, it.k, o[:30], mark, rt))
        if whatif:
            n = len(ins)
            perm = list(range(n))
            if a.order:
                perm = [int(x.strip().lstrip("#")) for x in a.order.replace(",", " ").split()]
                assert sorted(perm) == list(range(n)), "--order must list every input #0..#%d once" % (n - 1)
            for mv in [x for x in a.move.split(",") if x.strip()]:
                x, y = [int(v.strip().lstrip("#")) for v in mv.split("<")]
                perm.remove(x)
                perm.insert(perm.index(y), x)
            alt = [ins[i] for i in perm]
            orig_k = [it.k for it in alt]
            D2 = build_dag(alt, lambda i, j: (min(i, j), max(i, j)) in tedge)
            # a what-if must keep every true (def -> use) dependence of the original order
            broken = [(i, j) for (i, j), l in tedge.items() if perm.index(i) > perm.index(j)
                      and (ins[i].defs & ins[j].uses)]
            out2, log2 = schedule(alt, D2, flag638)
            print("  WHAT-IF input order: %s" % " ".join("#%d" % x for x in orig_k))
            if broken:
                print("    (changes the meaning: %s)" % ", ".join("#%d before #%d" % (j, i) for i, j in broken))
            print("    predicted output: %s" % " ".join("#%d" % orig_k[x] for x in out2))
            for cyc, best, beat, refused, waiting in log2:
                if best is None:
                    continue
                groups = {}
                for i, why in beat:
                    groups.setdefault(why, []).append("#%d" % orig_k[i])
                notes = ["over %s: %s" % (",".join(v), w) for w, v in groups.items()]
                notes += ["#%d refused: %s" % (orig_k[i], why) for i, why in refused]
                print("    cycle %-3d #%-3d %-34s %s" % (cyc, orig_k[best], alt[best].text()[:34], "; ".join(notes)))
        if a.all_orders:
            all_orders(ins, tedge, flag638)


def all_orders(ins, tedge, flag638, limit=9):
    """Every input order that keeps each of the compiler's DAG edges pointing forward (the orders a
    reordering of independent statements could hand the scheduler), scheduled; the distinct
    output orders with how many inputs give each and one example."""
    n = len(ins)
    if n > limit:
        print("  ALL ORDERS: %d instructions, more than %d; use -b on a smaller block" % (n, limit))
        return
    before = {j: set() for j in range(n)}
    for (i, j) in tedge:
        before[j].add(i)
    res = {}

    def walk(seq, left):
        if not left:
            alt = [ins[i] for i in seq]
            D2 = build_dag(alt, lambda i, j: (min(i, j), max(i, j)) in tedge)
            out2, _ = schedule(alt, D2, flag638)
            key = tuple(alt[x].k for x in out2)
            if key not in res:
                res[key] = [0, list(seq)]
            res[key][0] += 1
            return
        for i in sorted(left):
            if before[i] <= set(seq):
                walk(seq + [i], left - {i})
    walk([], set(range(n)))
    total = sum(v[0] for v in res.values())
    print("  ALL ORDERS: %d legal input orders give %d distinct schedules" % (total, len(res)))
    for key, (cnt, ex) in sorted(res.items(), key=lambda kv: -kv[1][0]):
        print("    %5d x  output %s   (e.g. input %s)" % (cnt, " ".join("#%d" % x for x in key),
                                                       " ".join("#%d" % x for x in ex)))


if __name__ == "__main__":
    main()
