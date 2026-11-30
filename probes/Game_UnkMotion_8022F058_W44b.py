"""Wave 44: ProcessEvents with the const copy of this used in some places and this itself in the
others. Measured in a test unit first: when both this and its const copy live through the loop,
this keeps a parameter move of its own ahead of the copy, the move is as "high" as the hoisted
0xD004's lis in the scheduler's eyes, the pass before register colouring leaves it first, and the
lis temporary can take r3 (retail: mr r30,r3; lis r3,1; mr r28,r4; addi r31,r3,-12284)."""
import itertools
P = "ProcessEvents__Q218UnkMotion_8022F0584ImplFP14_stMtnPlayWork"
SCORE = [P]
USES = [
    ("fn_801D54F4(fn_80053164(), s_sounds[index].m_sound, self->m_owner, 0, 1);", "self->m_owner, 0, 1", "m_owner, 0, 1"),
    ("!self->m_owner->GetRider().expired()", "!self->m_owner", "!m_owner"),
    ("self->m_owner->GetRider().lock()", "self->m_owner->GetRider().lock()", "m_owner->GetRider().lock()"),
    ("0, self, 2, 0, 5", "0, self, 2", "0, this, 2"),
    ("self->m_callback.IsSet()", "self->m_callback.IsSet()", "m_callback.IsSet()"),
    ("self->m_callback.Call(args)", "self->m_callback.Call(args)", "m_callback.Call(args)"),
]
REPL = {}
for bits in itertools.product("st", repeat=6):
    if "s" not in bits or "t" not in bits:
        continue
    pairs = []
    for b, (anchor, old, new) in zip(bits, USES):
        if b == "t":
            pairs.append((anchor, anchor.replace(old, new)))
    REPL["mix_" + "".join(bits)] = pairs
