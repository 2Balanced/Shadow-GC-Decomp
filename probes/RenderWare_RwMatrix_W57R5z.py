"""Wave 57 (R5): baseline (the source as it stands) and H, scored on the whole unit's functions."""
SCORE = ["fn_8047E750", "fn_8047E7A8", "fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5d.py", encoding="utf-8").read().split("REPL = {")[0])
REPL = {"z_base": [(E704, E704)], "z_H": H}
