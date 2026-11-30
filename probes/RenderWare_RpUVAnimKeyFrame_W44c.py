"""Wave 44, RenderWare/RpUVAnimKeyFrame: fn_8045345C, the determinant assigned inside the test."""
import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RpUVAnimKeyFrame_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); w44 = importlib.util.module_from_spec(_s); _s.loader.exec_module(w44)
SYMBOLS = w44.SYMBOLS
B = {}
B["asg"] = w44.body("(determinant = from[2] * from[5] - from[3] * from[4]) != 0.0f", "")
B["asg_rev"] = w44.body("0.0f != (determinant = from[2] * from[5] - from[3] * from[4])", "")
B["asg_m01"] = w44.body("(determinant = from[2] * from[5] - from[3] * from[4]) != 0.0f", "", w44.DECL.replace("    float m11;\n    float m01;\n", "    float m01;\n    float m11;\n"))
BODIES = {"fn_8045345C": B}
