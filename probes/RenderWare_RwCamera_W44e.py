# Wave 44: the perspective frustum (fn_804842C8) with copy propagation off, as its parallel twin
# fn_80484C10 has it: which part of the function still matches (regions: head, loop, planes).
REPL = {"asis": [], "prop": [("void fn_804842C8(RwCamera *camera) {", "#pragma opt_propagation off\nvoid fn_804842C8(RwCamera *camera) {"),
                             ("/* The view matrix of a perspective camera", "#pragma opt_propagation reset\n/* The view matrix of a perspective camera")]}
SCORE = ["fn_804842C8"]
