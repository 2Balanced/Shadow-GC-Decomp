"""Wave 44: fn_801E2878 unscheduled (to read the order GC/2.7 hands its scheduler)."""
SECTIONS = [".sbss"]
REPL = {"nosched": [("#include \"Effect/System/EffectSystem.h\"\n", "#pragma scheduling off\n#include \"Effect/System/EffectSystem.h\"\n")]}
