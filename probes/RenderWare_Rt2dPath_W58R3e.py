"""Wave 58 (R3): fn_804754F4: shapes that may leave a copy in the halving block for the allocator
to delete (which schedules the block again after allocation, as retail's was)."""
SCORE = ["fn_804754F4"]
C1 = "            fn_804754F4(sub, left, depth);\n            fn_804754F4(sub, right, depth);\n"
H = "            RwV2d left[4];\n            RwV2d right[4];\n            RwV2d mid;\n"
L3 = "            left[0] = p[0];\n            right[0] = left[3];\n            right[3] = p[3];\n"
REPL = {
  "dcopy": [(H, H + "            s32 d = depth;\n"), (C1, C1.replace(", depth)", ", d)"))],
  "scopy": [(H, H + "            Rt2dPath *s = sub;\n"), (C1, C1.replace("(sub,", "(s,"))],
  "pcopy": [(H, H + "            const RwV2d *q = p;\n"), (L3, L3.replace("p[", "q["))],
  "mid_struct": [(L3, "            left[0] = p[0];\n            right[0] = left[3];\n            right[3] = p[3];\n            mid = right[0];\n")],
  "l3tmp": [(L3, "            left[0] = p[0];\n            {\n                RwV2d t = left[3];\n\n                right[0] = t;\n            }\n            right[3] = p[3];\n")],
  "l3first": [(L3, "            right[0] = left[3];\n            left[0] = p[0];\n            right[3] = p[3];\n")],
  "p3first": [(L3, "            right[3] = p[3];\n            left[0] = p[0];\n            right[0] = left[3];\n")],
  "depth_cast": [(C1, C1.replace(", depth)", ", (s32)depth)"))],
}
