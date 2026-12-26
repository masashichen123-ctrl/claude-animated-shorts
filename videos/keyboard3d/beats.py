# Times (film frames) shared by the scenes and the sound: key hits, layouts. No Blender needed.
N = 1187
QWERTY = ("QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"); ABC = ("ABCDEFGHIJ", "KLMNOPQRS", "TUVWXYZ")
EARLY = ("ABCDEFGHI", "JKLNMOPQR", "STUVWXZY")        # "almost in order": N/M and Z/Y are swapped
MIX1 = ("AEWCDFGHIP", "JKLSMOUQR", "TNVBXZY"); MIX2 = ("QEWRTFUGIP", "ASDLHJOKC", "NZVBXMY")      # on the way to QWERTY
NEW = ("XPMCHRTNSD", "GKQJBWVLF", "ZAEOUIY")           # the inventor's late idea (made up, every letter once)
for l_ in (QWERTY, ABC, EARLY, MIX1, MIX2, NEW): assert "".join(sorted("".join(l_))) == "ABCDEFGHIJKLMNOPQRSTUVWXYZ", l_
WORD = "TYPEWRITER"; assert all(c in QWERTY[0] for c in WORD)
# desk: the hero lands on these keys
HOPS0 = [(33, "A"), (42, "B"), (51, "C")]; ORDER = 65                                   # "ABC order?" 33-62, "used to be" 65
def _w():
    q = [QWERTY[0].index(c) for c in WORD]; d = [abs(a - b) for a, b in zip(q, q[1:])]; w = [4.3 + .72 * x for x in d]; k = 58 / sum(w); t = [1094.]
    for x in w: t.append(t[-1] + x * k)
    return [round(x) for x in t]
TYPE = list(zip(_w(), WORD))                                                             # ... the last R lands at 1152
# workshop: faster and faster, then the crash (only keys on the inventor's side)
W_SLOW = [(99, "A"), (109, "C"), (119, "B"), (129, "A"), (198, "C"), (208, "B"), (218, "A"), (241, "C")]
W_FAST = [(251, "B"), (258, "K"), (264, "T"), (269, "A"), (274, "L"), (278, "C"), (282, "J"), (285, "B"), (288, "S"), (291, "K"), (294, "A"), (296, "U"), (298, "L")]; CRASH = 300; JAMMED = "ABKLT"
W_NEW = [(421, "Q"), (426, "A"), (431, "E"), (436, "S"), (441, "W"), (446, "D")]
SHUF = 392
# telegraph office: L = left operator, R = right operator
O_T1 = [(574 + 7 * i, c) for i, c in enumerate("AIBHKQCGJ")]; O_SLOW = [(652, "S"), (672, "Y")]; O_SH = (709, 724, 738)
O_T2 = [(748 + round(3.6 * i), c) for i, c in enumerate("WOAPDIQL")]
BEEP = [(506, 1), (511, 0), (516, 1)] + [(534 + 6 * i, int("101101011010011010110100110"[i])) for i in range(27)]      # 1 = dash
STUCKB = 640                                                                            # beeps after this are not typed any more and pile up
