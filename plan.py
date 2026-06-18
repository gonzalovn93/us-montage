G = [
 ("gonza_age0_a",0,"V1",0),
 ("gonza_age1_a",1,"V3",0),("gonza_age1_b",1,"V3",0),("gonza_age1_c",1,"V3",0),("gonza_age1_d",1,"V4",0),
 ("gonza_age2_HI_must",2,"V4",1),("gonza_age2_a",2,"V4",0),("gonza_age2_b",2,"V4",0),("gonza_age2_c",2,"V4",0),
 ("gonza_age2_d",2,"V4",0),("gonza_age2_e",2,"V4",0),("gonza_age2_must",2,"V5",1),("gonza_age2_f",2,"V6",0),
 ("gonza_age2_scene",2,"V6",0),("gonza_age2_g",2,"V7",0),("gonza_age2_h",2,"V8",0),("gonza_age2_i",2,"V8",0),
 ("gonza_age3_a",3,"V9",0),("gonza_age3_b",3,"V10",0),
 ("gonza_age4_laugh",4,"V12",1),("gonza_age4_party",4,"V12",0),
 ("gonza_age5_GRAD_must",5,"V16",1),("gonza_age5_a",5,"V14",0),("gonza_age5_b",5,"V15",0),
 ("gonza_age5_c",5,"V15",0),("gonza_age5_d",5,"V15",0),("gonza_age5_e",5,"V16",0),
 ("gonza_age6_GOOOOL",6,"V18",1),("gonza_age6_a",6,"V18",0),("gonza_age7_a",6,"V18",0),
]
A = [
 ("anita_age0_SMILE",0,"T16",1),("anita_age0_newborn",0,"T15",0),("anita_age0_baby1",0,"T16",0),
 ("anita_age0_baby2",0,"T16",0),("anita_age0_baby3",0,"T16",0),
 ("anita_age1_BRIDE_must",1,"T19",1),("anita_age1_with_DAD_scene",1,"T19",1),("anita_age1_sleepy",1,"T19",1),
 ("anita_age1_a",1,"T17",0),("anita_age1_b",1,"T17",0),("anita_age1_c",1,"T17",0),("anita_age1_d",1,"T17",0),
 ("anita_age1_e",1,"T17",0),("anita_age1_f",1,"T18",0),("anita_age1_g",1,"T18",0),("anita_age1_h",1,"T18",0),
 ("anita_age1_i",1,"T18",0),("anita_age1_j",1,"T18",0),("anita_age1_k",1,"T19",0),("anita_age1_l",1,"T19",0),
 ("anita_age2_swimming",2,"T20",1),("anita_age2_must",2,"T21",1),("anita_age2_b",2,"T20",0),
 ("anita_age2_c",2,"T20",0),("anita_age2_d",2,"T20",0),("anita_age2_e",2,"T21",0),("anita_age2_anniversary",2,"AN97",0),
 ("anita_age3_show",3,"SHOW",1),("anita_age3_f",3,"T21",0),("anita_age3_g",3,"T21",0),
 ("anita_age4_a",4,"T22",0),("anita_age4_scene1",4,"T23",0),("anita_age4_b",4,"T22",0),
 ("anita_age4_d",4,"T23",0),("anita_age4_c",4,"T22",0),("anita_age4_scene2",4,"T23",0),
 ("anita_age5_YACHT_dream",5,"T99",1),("anita_age5_q",5,"T00",0),("anita_age5_a",5,"T99",0),
 ("anita_age5_r",5,"T00",0),("anita_age5_c",5,"T99",0),("anita_age5_s",5,"T00",0),
 ("anita_age6_costume_a",6,"FST",0),("anita_age6_costume_b",6,"FST",0),("anita_age6_costume_c",6,"FST",0),
]
def order_age(clips):
    rem = sorted(clips, key=lambda c:(0 if c[3] else 1)); out=[]; prev=None
    while rem:
        i=next((j for j,c in enumerate(rem) if c[2]!=prev),0); c=rem.pop(i); out.append(c); prev=c[2]
    return out
pairs=[]
for age in range(7):
    g=order_age([c for c in G if c[1]==age]); a=order_age([c for c in A if c[1]==age])
    for gi,ai in zip(g,a):
        dur=4.0 if (gi[3] or ai[3] or "scene" in gi[0] or "scene" in ai[0]) else 3.2
        pairs.append((gi[0],ai[0],dur))
t=0.0
print(f"{'#':>2} {'start':>6} {'dur':>4}  {'GONZA(left)':<24} {'ANITA(right)'}")
for i,(g,a,d) in enumerate(pairs,1):
    m,s=divmod(int(t),60)
    print(f"{i:2d} {m:01d}:{s:02d}  {d:>4}  {g:<24} {a}")
    t+=d
print(f"total {t:.0f}s")
