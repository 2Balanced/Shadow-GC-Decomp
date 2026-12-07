"""Wave 57 (C3): fn_803C4ADC: each new sample written straight into the history it replaces
(v1 into s2, v2 into s1), so no copies at the end of the inner loop."""
SCORE = ["fn_803C4ADC"]
OLD = """            v1L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(v1L);
            v1R = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(v1R);
            dstL[0] = v1L;
            dstR[0] = v1R;
            dL = lbl_80515A00[dL & 0xF];
            dR = lbl_80515A00[dR & 0xF];
            v2L = dL * scaleL + ((k0 * v1L + k1 * s1L) >> 12);
            CLIP16(v2L);
            v2R = dR * scaleR + ((k0 * v1R + k1 * s1R) >> 12);
            CLIP16(v2R);
            dstL[1] = v2L;
            dstR[1] = v2R;
            s2L = v1L;
            s1L = v2L;
            s2R = v1R;
            s1R = v2R;
            dstL += 2;
"""
D1 = """            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(s2L);
            s2R = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(s2R);
            dstL[0] = s2L;
            dstR[0] = s2R;
            dL = lbl_80515A00[dL & 0xF];
            dR = lbl_80515A00[dR & 0xF];
            s1L = dL * scaleL + ((k0 * s2L + k1 * s1L) >> 12);
            CLIP16(s1L);
            s1R = dR * scaleR + ((k0 * s2R + k1 * s1R) >> 12);
            CLIP16(s1R);
            dstL[1] = s1L;
            dstR[1] = s1R;
            dstL += 2;
"""
D2 = """            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(s2L);
            v1R = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(v1R);
            dstL[0] = s2L;
            dstR[0] = v1R;
            dL = lbl_80515A00[dL & 0xF];
            dR = lbl_80515A00[dR & 0xF];
            s1L = dL * scaleL + ((k0 * s2L + k1 * s1L) >> 12);
            CLIP16(s1L);
            s1R = dR * scaleR + ((k0 * v1R + k1 * s1R) >> 12);
            CLIP16(s1R);
            dstL[1] = s1L;
            dstR[1] = s1R;
            s2R = v1R;
            dstL += 2;
"""
REPL = {"base": [], "d1": [(OLD, D1)], "d2": [(OLD, D2)]}
