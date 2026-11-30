ALTS = {
    "c2": ("""        buf -= 2;
        len += 2;
        code = (buf[0] << 8) | buf[1];
        code <<= 8;
        code |= buf[2];
        code <<= 8;
        code |= buf[3];""", [
        """        code = (buf[-2] << 8) | buf[-1];
        len += 2;
        code <<= 8;
        buf -= 2;
        code |= buf[2];
        code <<= 8;
        code |= buf[3];""",
        """        len += 2;
        code = (buf[-2] << 8) | buf[-1];
        buf -= 2;
        code <<= 8;
        code |= buf[2];
        code <<= 8;
        code |= buf[3];""",
        """        code = (buf[-2] << 8) | buf[-1];
        code <<= 8;
        code |= buf[0];
        code <<= 8;
        code |= buf[1];
        buf -= 2;
        len += 2;""",
        """        len += 2;
        code = (*(buf -= 2) << 8) | buf[1];
        code <<= 8;
        code |= buf[2];
        code <<= 8;
        code |= buf[3];""",
    ]),
    "c1": ("""    buf -= 6;
    len += 6;
    code = (buf[0] << 8) | buf[1];""", [
        """    code = (*(buf -= 6) << 8) | buf[1];
    len += 6;""",
        """    len += 6;
    code = (*(buf -= 6) << 8) | buf[1];""",
        """    buf -= 6;
    code = (*buf << 8) | buf[1];
    len += 6;""",
    ]),
}
