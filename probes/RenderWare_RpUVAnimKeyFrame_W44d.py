"""Wave 44, RenderWare/RpUVAnimKeyFrame: fn_8045345C, zero kept in a variable with a second (dead)
use: a test file shows `d != z` keeps (d, z) when z is used twice, while a constant is put first."""
import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RpUVAnimKeyFrame_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); w44 = importlib.util.module_from_spec(_s); _s.loader.exec_module(w44)
SYMBOLS = w44.SYMBOLS
D = w44.DECL
B = {}
B["z_inv"] = w44.body("determinant != zero", "inverse = zero;\n    determinant = from[2] * from[5] - from[3] * from[4];", D + "    float zero = 0.0f;\n")
B["z_first_inv"] = w44.body("determinant != zero", "inverse = zero;\n    determinant = from[2] * from[5] - from[3] * from[4];", "    float zero = 0.0f;\n" + D)
B["init_inv"] = w44.body("determinant != 0.0f", "inverse = 0.0f;\n    determinant = from[2] * from[5] - from[3] * from[4];")
B["init_all"] = w44.body(decl=D.replace(";\n", " = 0.0f;\n"))
B["init_det"] = w44.body(decl=D.replace("determinant;", "determinant = 0.0f;"))
B["z_lr"] = w44.body("determinant != zero", "lowerRight = zero;\n    determinant = from[2] * from[5] - from[3] * from[4];", D + "    float zero = 0.0f;\n")
B["z_ll"] = w44.body("determinant != zero", "lowerLeft = zero;\n    determinant = from[2] * from[5] - from[3] * from[4];", D + "    float zero = 0.0f;\n")
BODIES = {"fn_8045345C": B}
