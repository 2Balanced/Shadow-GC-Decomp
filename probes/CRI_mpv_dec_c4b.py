R = "        ret = err;\r\n        if (err != 0) {\r\n            return fn_803D7940(h, err);\r\n        }\r\n"
ALTS = {"r": (R, [
  "        ret = err;\r\n        if (ret != 0) {\r\n            return fn_803D7940(h, ret);\r\n        }\r\n",
  "        ret = err;\r\n        if (ret != 0) {\r\n            return fn_803D7940(h, err);\r\n        }\r\n",
  "        if ((ret = err) != 0) {\r\n            return fn_803D7940(h, err);\r\n        }\r\n",
  "        if (err != 0) {\r\n            return fn_803D7940(h, err);\r\n        }\r\n        ret = err;\r\n",
  "        if (err != 0) {\r\n            return fn_803D7940(h, err);\r\n        }\r\n        ret = 0;\r\n",
 ]),
 "m": ("    MpvHandle *h = (MpvHandle *)hn;\r\n    u32 mask = 0xFFFFFFFF;\r\n", ["    u32 mask = 0xFFFFFFFF;\r\n    MpvHandle *h = (MpvHandle *)hn;\r\n"]),
}
