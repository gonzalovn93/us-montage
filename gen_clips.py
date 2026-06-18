def secs(t):
    p = [float(x) for x in t.split(":")]
    while len(p) < 3: p = [0] + p
    return p[0]*3600 + p[1]*60 + p[2]
def hms(s):
    s=int(round(s))
    return f"{s//3600:02d}:{(s%3600)//60:02d}:{s%60:02d}"

rows = [
 # ===== GONZA (his hand-picked anchors; 12s default, 16s specials) =====
 (r"Gonza\VIDEO 1 - 1993 Primeros meses.mp4","00:42:17",12,"gonza_age0_a"),
 (r"Gonza\VIDEO 3 - 1994.mp4","00:13:29",12,"gonza_age1_a"),
 (r"Gonza\VIDEO 9 - Sep 1995-Abril 1996.mp4","00:31:48",12,"gonza_age1_b"),
 (r"Gonza\VIDEO 3 - 1994.mp4","00:45:49",12,"gonza_age1_c"),
 (r"Gonza\VIDEO 4 - 1994-1995.mp4","00:56:11.6",12,"gonza_age1_d"),
 (r"Gonza\VIDEO 4 - 1994-1995.mp4","01:15:45",12,"gonza_age2_a"),
 (r"Gonza\VIDEO 4 - 1994-1995.mp4","01:33:01",12,"gonza_age2_b"),
 (r"Gonza\VIDEO 4 - 1994-1995.mp4","01:37:20",12,"gonza_age2_c"),
 (r"Gonza\VIDEO 4 - 1994-1995.mp4","01:40:38",12,"gonza_age2_d"),
 (r"Gonza\VIDEO 4 - 1994-1995.mp4","01:50:30",12,"gonza_age2_e"),
 (r"Gonza\VIDEO 4 - 1994-1995.mp4","01:50:45",16,"gonza_age2_HI_must"),
 (r"Gonza\VIDEO 5 - Feb 1995.mp4","00:06:20",16,"gonza_age2_must"),
 (r"Gonza\VIDEO 6 - Abril 1995.mp4","00:09:49",12,"gonza_age2_f"),
 (r"Gonza\VIDEO 6 - Abril 1995.mp4","00:22:14",16,"gonza_age2_scene"),
 (r"Gonza\VIDEO 7 - Mayo 1995.mp4","01:42:48.3",12,"gonza_age2_g"),
 (r"Gonza\VIDEO 8 - Junio 1995.mp4","00:08:44",12,"gonza_age2_h"),
 (r"Gonza\VIDEO 8 - Junio 1995.mp4","00:55:03",12,"gonza_age2_i"),
 (r"Gonza\VIDEO 9 - Sep 1995-Abril 1996.mp4","01:46:57",12,"gonza_age3_a"),
 (r"Gonza\VIDEO 10 - Junio 1996-Agosto 1996.mp4","00:12:09",12,"gonza_age3_b"),
 (r"Gonza\VIDEO 12 (Al final cumple + futbol Alex).mp4","01:16:42",12,"gonza_age4_party"),
 (r"Gonza\VIDEO 12 (Al final cumple + futbol Alex).mp4","01:19:24",12,"gonza_age4_laugh"),
 (r"Gonza\VIDEO 14 - 1998.mp4","01:34:48",10,"gonza_age5_a"),
 (r"Gonza\VIDEO 15 - Jul 1998.mp4","00:07:23",12,"gonza_age5_b"),
 (r"Gonza\VIDEO 15 - Jul 1998.mp4","00:49:58",12,"gonza_age5_c"),
 (r"Gonza\VIDEO 15 - Jul 1998.mp4","01:42:24",12,"gonza_age5_d"),
 (r"Gonza\VIDEO 16 - Dic 1998.mp4","00:40:00",16,"gonza_age5_GRAD_must"),
 (r"Gonza\VIDEO 16 - Dic 1998.mp4","00:47:09",10,"gonza_age5_e"),
 (r"Gonza\VIDEO 18 - 1999-2000.mp4","00:19:07",12,"gonza_age6_a"),
 (r"Gonza\VIDEO 18 - 1999-2000.mp4","00:53:00",16,"gonza_age6_GOOOOL"),
 (r"Gonza\VIDEO 18 - 1999-2000.mp4","01:37:08.5",12,"gonza_age7_a"),
 (r"Gonza\VIDEO 22 - 2001.mp4","00:43:26",12,"gonza_age8_a"),
 (r"Gonza\VIDEO 23.mp4","00:54:56",12,"gonza_age8_b"),
 (r"Gonza\VIDEO 23.mp4","00:59:34",12,"gonza_age8_c"),
 # ===== ANITA (her hand-picked anchors) =====
 (r"Anita\15 DICIEMBRE 1989 - DIC 1994 - ABRIL 1995.mp4","00:00:35",10,"anita_age0_newborn"),
 (r"Anita\16 ABRIL 1995 - SET 1995.mp4","00:12:46",10,"anita_age0_baby1"),
 (r"Anita\16 ABRIL 1995 - SET 1995.mp4","00:28:49",10,"anita_age0_baby2"),
 (r"Anita\16 ABRIL 1995 - SET 1995.mp4","01:10:00",10,"anita_age0_baby3"),
 (r"Anita\16 ABRIL 1995 - SET 1995.mp4","01:25:55",10,"anita_age0_SMILE"),
 (r"Anita\17 OCT - NOV 1995.mp4","00:00:00",10,"anita_age1_a"),
 (r"Anita\17 OCT - NOV 1995.mp4","00:02:06",10,"anita_age1_b"),
 (r"Anita\17 OCT - NOV 1995.mp4","00:45:22",10,"anita_age1_c"),
 (r"Anita\17 OCT - NOV 1995.mp4","00:45:55",10,"anita_age1_d"),
 (r"Anita\17 OCT - NOV 1995.mp4","01:01:50",10,"anita_age1_e"),
 (r"Anita\18 NOVIEMBRE 1995 - JULIO 1996.mp4","00:04:08",10,"anita_age1_f"),
 (r"Anita\18 NOVIEMBRE 1995 - JULIO 1996.mp4","00:10:19",10,"anita_age1_g"),
 (r"Anita\18 NOVIEMBRE 1995 - JULIO 1996.mp4","00:23:51",10,"anita_age1_h"),
 (r"Anita\18 NOVIEMBRE 1995 - JULIO 1996.mp4","00:42:14",10,"anita_age1_i"),
 (r"Anita\18 NOVIEMBRE 1995 - JULIO 1996.mp4","00:55:55",10,"anita_age1_j"),
 (r"Anita\19 NOVIEMBRE 1995 - JULIO 1996.0001.mp4","00:07:47",10,"anita_age1_k"),
 (r"Anita\19 NOVIEMBRE 1995 - JULIO 1996.0001.mp4","00:14:49",10,"anita_age1_l"),
 (r"Anita\19 NOVIEMBRE 1995 - JULIO 1996.0001.mp4","00:19:15",10,"anita_age1_m"),
 (r"Anita\19 NOVIEMBRE 1995 - JULIO 1996.0001.mp4","00:25:16",15,"anita_age1_BRIDE_must"),
 (r"Anita\19 NOVIEMBRE 1995 - JULIO 1996.0001.mp4","00:28:45",12,"anita_age1_with_DAD_scene"),
 (r"Anita\19 NOVIEMBRE 1995 - JULIO 1996.0001.mp4","00:40:15",10,"anita_age1_n"),
 (r"Anita\19 NOVIEMBRE 1995 - JULIO 1996.0001.mp4","00:48:28",10,"anita_age1_o"),
 (r"Anita\19 NOVIEMBRE 1995 - JULIO 1996.0001.mp4","01:00:25",10,"anita_age1_sleepy"),
 (r"Anita\20 JULIO 1996 - DICIEMBRE 1996.mp4","00:05:20",15,"anita_age2_swimming"),
 (r"Anita\20 JULIO 1996 - DICIEMBRE 1996.mp4","00:52:02",10,"anita_age2_b"),
 (r"Anita\20 JULIO 1996 - DICIEMBRE 1996.mp4","01:18:12",10,"anita_age2_c"),
 (r"Anita\20 JULIO 1996 - DICIEMBRE 1996.mp4","01:48:26",10,"anita_age2_d"),
 (r"Anita\21 FEBRERO 1997 - FEBRERO1998.mp4","00:10:00",10,"anita_age2_e"),
 (r"Anita\21 FEBRERO 1997 - FEBRERO1998.mp4","00:16:49",10,"anita_age2_must"),
 (r"Anita\21 FEBRERO 1997 - FEBRERO1998.mp4","00:46:26",10,"anita_age3_f"),
 (r"Anita\21 FEBRERO 1997 - FEBRERO1998.mp4","00:51:07",10,"anita_age3_g"),
 (r"Anita\1997 Aniversario Mike y Ana Maria.mp4","00:14:22",10,"anita_age2_anniversary"),
 (r"Anita\1997 Nov Show Anita.mp4","00:01:50",10,"anita_age3_show"),
 (r"Anita\22 JULIO 1998 - ABRIL 1999.mp4","00:41:41",10,"anita_age4_a"),
 (r"Anita\22 JULIO 1998 - ABRIL 1999.mp4","00:48:58",10,"anita_age4_b"),
 (r"Anita\22 JULIO 1998 - ABRIL 1999.mp4","00:55:30",10,"anita_age4_c"),
 (r"Anita\23 JULIO 1998 - ABRIL 1999.0001.mp4","00:05:14",15,"anita_age4_scene1"),
 (r"Anita\23 JULIO 1998 - ABRIL 1999.0001.mp4","00:15:36",10,"anita_age4_d"),
 (r"Anita\23 JULIO 1998 - ABRIL 1999.0001.mp4","00:49:58",15,"anita_age4_scene2"),
 (r"Anita\23 JULIO 1998 - ABRIL 1999.0001.mp4","01:09:46",10,"anita_age4_e"),
 (r"Anita\23 JULIO 1998 - ABRIL 1999.0001.mp4","01:10:16",15,"anita_age4_tv_scene"),
 (r"Anita\1999 Nov a Abril 2000.mp4","00:16:47",12,"anita_age5_a"),
 (r"Anita\1999 Nov a Abril 2000.mp4","00:17:29",10,"anita_age5_b"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:01:44",8,"anita_age5_c"),
 (r"Anita\1999 Nov a Abril 2000.mp4","00:25:50",10,"anita_age5_d"),
 (r"Anita\1999 Nov a Abril 2000.mp4","00:26:59",10,"anita_age5_e"),
 (r"Anita\1999 Nov a Abril 2000.mp4","00:31:35",10,"anita_age5_f"),
 (r"Anita\1999 Nov a Abril 2000.mp4","00:33:00",10,"anita_age5_g"),
 (r"Anita\1999 Nov a Abril 2000.mp4","00:39:40",10,"anita_age5_h"),
 (r"Anita\1999 Nov a Abril 2000.mp4","00:40:00",10,"anita_age5_i"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:01:42",10,"anita_age5_j"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:04:40.5",15,"anita_age5_YACHT_dream"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:11:29",10,"anita_age5_k"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:21:13",10,"anita_age5_l"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:30:13",10,"anita_age5_m"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:34:43",10,"anita_age5_n"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:48:44",10,"anita_age5_o"),
 (r"Anita\1999 Nov a Abril 2000.mp4","01:51:17",10,"anita_age5_p"),
 (r"Anita\2000 Abrial a Julio.mp4","00:17:50",10,"anita_age5_q"),
 (r"Anita\2000 Abrial a Julio.mp4","00:18:24",10,"anita_age5_r"),
 (r"Anita\2000 Abrial a Julio.mp4","00:22:16",10,"anita_age5_s"),
 (r"Anita\2000 Abrial a Julio.mp4","00:43:42",10,"anita_age5_t"),
 (r"Anita\Fiesta de Disfraces.mp4","00:08:16",10,"anita_age6_costume_a"),
 (r"Anita\Fiesta de Disfraces.mp4","00:44:02",10,"anita_age6_costume_b"),
 (r"Anita\Fiesta de Disfraces.mp4","00:57:20",10,"anita_age6_costume_c"),
]
out = "file,in,out,label\n"
for f,i,d,l in rows:
    out += f"{f},{i},{hms(secs(i)+d)},{l}\n"
with open(r"C:\Users\gonza\anniversary-montage\clips.csv","w",encoding="utf-8") as fh:
    fh.write(out)
g=sum(1 for r in rows if "gonza" in r[3]); a=sum(1 for r in rows if "anita" in r[3])
print(f"Wrote {len(rows)} rows: {g} gonza, {a} anita")



















