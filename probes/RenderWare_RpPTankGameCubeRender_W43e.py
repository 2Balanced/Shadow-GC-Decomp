"""Wave 43, RenderWare/RpPTankGameCubeRender: fn_80448D04 ambient colour conversion."""
SCORE = ["fn_80448D04"]
C = """                const f32 *ambient = (const f32 *)node->lighting;
                color.r = (u8)(255.0f * ambient[0] + 0.5f);
                color.g = (u8)(255.0f * ambient[1] + 0.5f);
                color.b = (u8)(255.0f * ambient[2] + 0.5f);
                color.a = (u8)(255.0f * ambient[3] + 0.5f);
"""
V = {
 "s32": """                const f32 *ambient = (const f32 *)node->lighting;
                color.r = (u8)(s32)(255.0f * ambient[0] + 0.5f);
                color.g = (u8)(s32)(255.0f * ambient[1] + 0.5f);
                color.b = (u8)(s32)(255.0f * ambient[2] + 0.5f);
                color.a = (u8)(s32)(255.0f * ambient[3] + 0.5f);
""",
 "u32": """                const f32 *ambient = (const f32 *)node->lighting;
                color.r = (u8)(u32)(255.0f * ambient[0] + 0.5f);
                color.g = (u8)(u32)(255.0f * ambient[1] + 0.5f);
                color.b = (u8)(u32)(255.0f * ambient[2] + 0.5f);
                color.a = (u8)(u32)(255.0f * ambient[3] + 0.5f);
""",
 "nc": """                f32 *ambient = (f32 *)node->lighting;
                color.r = (u8)(255.0f * ambient[0] + 0.5f);
                color.g = (u8)(255.0f * ambient[1] + 0.5f);
                color.b = (u8)(255.0f * ambient[2] + 0.5f);
                color.a = (u8)(255.0f * ambient[3] + 0.5f);
""",
 "direct": """                color.r = (u8)(255.0f * ((f32 *)node->lighting)[0] + 0.5f);
                color.g = (u8)(255.0f * ((f32 *)node->lighting)[1] + 0.5f);
                color.b = (u8)(255.0f * ((f32 *)node->lighting)[2] + 0.5f);
                color.a = (u8)(255.0f * ((f32 *)node->lighting)[3] + 0.5f);
""",
}
REPL = {k: [(C, v), (C, v)] for k, v in V.items()}
