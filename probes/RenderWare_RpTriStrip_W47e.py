"""Wave 47 (r3): fn_8045D3A8: `usable` assigned straight from the open-edge helpers (their result
locals then coalesce into it: two more never-pushed neighbours of the strip parameter)."""
SCORE = ["fn_8045D3A8"]
OLD = """            if (trial < 4) {
                usable = FALSE;
                if (TriStripEdgeOpenTest(alternate)) {
                    usable = TRUE;
                }
            } else {
                usable = FALSE;
                if (TriStripEdgeOpen(alternate)) {
                    usable = TRUE;
                }
            }
"""
NEW = """            if (trial < 4) {
                usable = TriStripEdgeOpenTest(alternate);
            } else {
                usable = TriStripEdgeOpen(alternate);
            }
"""
REPL = {"usable": [(OLD, NEW)]}
