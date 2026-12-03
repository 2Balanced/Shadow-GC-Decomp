SCORE = ["fn_803F5858"]
OLD = """            tm->tcv.f = 0;
        }
        return;
    }
    if (on != 0) {"""
S1 = """            tm->tcv.f = 0;
            return;
        }
    } else if (on != 0) {"""
S2 = """            tm->tcv.f = 0;
        }
    } else if (on != 0) {"""
REPL = {"s1": [(OLD, S1)], "s2": [(OLD, S2)]}
S3 = """            tm->tcv.f = 0;
            return;
        }
        return;
    }
    if (on != 0) {"""
REPL["s3"] = [(OLD, S3)]
S4 = """            tm->tcv.f = 0;
            return;
        }
        return;
    } else if (on != 0) {"""
REPL["s4"] = [(OLD, S4)]
