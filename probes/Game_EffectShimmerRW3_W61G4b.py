"""Wave 61 (agent G4): Draw, relative to src at wave 61's start (98 rows). (1) case 1's grid offset:
retail creates its arithmetic before the vertex index's and colours count r5 (a later web, above
every declared local), so offset's final web must be numbered above count's. A dead initialiser
puts a variable's later webs above every uninitialised variable's (wave 60, X2); the two-statement
forms keep the offset at its statement (W60G4e off2b: `add rD,offset,column`, retail adds the column
first)."""

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

I20 = " " * 20
OFF = I20 + "int offset = column + count * (row + i);\n"
TOP = "    int count;\n    int vertex;\n"
def top(decl):
    return (TOP, "    int count;\n    " + decl + "\n    int vertex;\n")
REPL = {
    "o_col1": [(OFF, I20 + "int offset = column;\n" + I20 + "offset += count * (row + i);\n")],
    "o_ti_2b": [top("int offset = 0;"),
                (OFF, I20 + "offset = count * (row + i);\n" + I20 + "offset += column;\n")],
    "o_ti_col1": [top("int offset = 0;"),
                  (OFF, I20 + "offset = column;\n" + I20 + "offset += count * (row + i);\n")],
    "o_t_col1": [top("int offset;"),
                 (OFF, I20 + "offset = column;\n" + I20 + "offset += count * (row + i);\n")],
}

# Results (rows; @N unchanged in all four): o_col1 87 (case 1's offset block retail's: the copy of
# column is propagated into the add, which then takes the column first, and the second definition
# keeps the arithmetic at its statement, ahead of the vertex index), o_t_col1 87, o_ti_col1 87,
# o_ti_2b 92 (the block's registers right, the add's operands still offset-first).
