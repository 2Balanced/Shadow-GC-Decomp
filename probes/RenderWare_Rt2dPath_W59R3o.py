"""Wave 59 (R3): what the written-out depth-limit line costs in @N numbers (diagnosis only)."""
SCORE = ["fn_804754F4"]
ST = "    if (stop) {\n"
REPL = {
    "no_one": [("            scale = 1.0f / (px * sumX + py * sumY);\n            node[-1].normal.x = sumX * scale;\n            node[-1].normal.y = sumY * scale;\n        } else {\n            node[-1].normal = node->normal;\n        }\n    } else {",
                "            scale = (px * sumX + py * sumY);\n            node[-1].normal.x = sumX * scale;\n            node[-1].normal.y = sumY * scale;\n        } else {\n            node[-1].normal = node->normal;\n        }\n    } else {")],
    "no_copy": [("        } else {\n            node[-1].normal = node->normal;\n        }\n    } else {", "        }\n    } else {")],
    "no_inner": [("        if (count > 1) {\n            f32 scale;\n", "        if (0) {\n            f32 scale;\n")],
    "p3": [("        node->pos.x = p[3].x;\n        node->pos.y = p[3].y;\n        dy = p[3].y", "        node->pos.x = p[3].x;\n        node->pos.y = p[3].y;\n        dy = node->pos.y")],
}
