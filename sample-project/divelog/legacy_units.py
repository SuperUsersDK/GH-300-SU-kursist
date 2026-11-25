# Unit conversion from the old desktop app (2009). Ported to Python 3 in 2016.
# Used by the report module. Do not touch - it works.

def conv(v, t, r=1):
    # t: 1 = m->ft, 2 = ft->m, 3 = C->F, 4 = F->C, 5 = bar->psi
    if t == 1:
        x = v * 3.28084
    elif t == 2:
        x = v / 3.28084
    elif t == 3:
        x = (v * 9.0 / 5.0) + 32
    elif t == 4:
        x = (v - 32) * 5.0 / 9.0
    elif t == 5:
        x = v * 14.5038
    else:
        return None
    if r == 1:
        return round(x, 1)
    return x


def pressureAtDepth(d, salt=1):
    # absolute pressure in bar (ata) at depth d metres
    if salt == 1:
        p = d / 10.0 + 1
    else:
        p = d / 10.3 + 1
    return round(p, 2)


def fmtDepth(v, u):
    if u == "ft":
        return str(conv(v, 1)) + " ft"
    else:
        return str(round(v, 1)) + " m"
