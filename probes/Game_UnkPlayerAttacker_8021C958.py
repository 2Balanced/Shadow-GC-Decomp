B = "        s32 kind = info->GetKind();\r\n        if (kind == 1 || kind == 2 || kind == 3) {\r\n            return true;\r\n        }\r\n"
ALTS = {
    'body': (B, [
        "        switch (info->GetKind()) {\r\n        case 1:\r\n        case 2:\r\n        case 3:\r\n            return true;\r\n        }\r\n",
        "        s32 kind = info->GetKind();\r\n        if (kind == 1) {\r\n            return true;\r\n        }\r\n        if (kind == 2) {\r\n            return true;\r\n        }\r\n        if (kind == 3) {\r\n            return true;\r\n        }\r\n",
        "        if (info->GetKind() == 1 || info->GetKind() == 2 || info->GetKind() == 3) {\r\n            return true;\r\n        }\r\n",
        "        switch (info->GetKind()) {\r\n        case 1:\r\n            return true;\r\n        case 2:\r\n            return true;\r\n        case 3:\r\n            return true;\r\n        }\r\n",
        "        s32 kind = info->GetKind();\r\n        if (kind == 1 || kind == 2 || kind == 3) {\r\n            return true;\r\n        }\r\n        return false;\r\n",
        "        s32 kind = info->GetKind();\r\n        return kind == 1 || kind == 2 || kind == 3;\r\n",
        "        switch (info->GetKind()) {\r\n        case 1:\r\n        case 2:\r\n        case 3:\r\n            return true;\r\n        default:\r\n            return false;\r\n        }\r\n",
    ]),
}
