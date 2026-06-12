KEEP={0,3,10,12,15,19,21}
PAIRS=[("g0","aSMILE",4.0),("g1d","a1a",3.2),("g1a","a1sleepy",4.0),("g1b","aDAD",4.0),
("g1c","a1b",3.2),("g2HI","aSWIM",4.0),("g2must","a2must",4.0),("g2a","a2b",3.2),
("g2f","a2e",3.2),("g2b","a2c",3.2),("g2scene","aANNIV",4.0),("g2c","a2d",3.2),
("g3a","aSHOW",4.0),("g3b","a3f",3.2),("g2d_WOODY","a4a",4.0),("gGRAD","aYACHT",4.0),
("g5a","a5q",3.2),("g5b","aFLOOR",6.0),("g5e","a5r",3.2),("g5c_DRIVE","aSEAFLIP",4.0),
("g5d","a5s",3.2),("g8b_BASKET","aCOST_a",4.0),("g6a","aCOST_b",3.2),("g7a","aCOST_c",3.2)]
TDUR={"open":4.5,"mid":4.5,"c1":3.2,"c2":3.5,"c3":4.5}
beats=[("TEXT","open",TDUR["open"])]
for i,(g,a,d) in enumerate(PAIRS):
    if i==12: beats.append(("TEXT","mid",TDUR["mid"]))
    if i in KEEP or i%2==0: beats.append(("SPLIT",g,a,d))
    else:
        beats.append(("SOLO-L",g,max(2.6,d*0.85))); beats.append(("SOLO-R",a,max(2.6,d*0.85)))
beats.append(("SPLIT","g8c_GROOM","aBRIDE2",4.5))
for k in ("c1","c2","c3"): beats.append(("TEXT",k,TDUR[k]))
t=0.0
for b in beats:
    m,s=divmod(int(t),60)
    print(f"{m}:{s:02d}  {b[0]:8} {b[1:]}")
    t+=b[-1]
print(f"total {t:.0f}s")
