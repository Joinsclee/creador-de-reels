#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODO C — UI / PRODUCT CLARO (tarjetas de producto/UI, cálido y didáctico).
Mismo copy y tokens que el MODO A. Emite render/C-1.html..C-4.html (1080x1350).
"""
import pathlib

HERE = pathlib.Path(__file__).parent
REN = HERE / "render"; REN.mkdir(exist_ok=True)
ASSET = "../assets/cristhian.jpg"

# ── TOKENS DE MARCA (idénticos al MODO A) ───────────────────────────────────
INK   = "#211B14"
PAPER = "#F1EBDE"
PAPER2= "#F4F0E8"
ACC   = "#E1522A"
ACC_D = "#B23C18"
LINE  = "#CEC5B3"
MUTE  = "#8B8168"

FONTS = ("https://fonts.googleapis.com/css2?"
  "family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&"
  "family=Archivo:wght@400;500;600;700;800;900&"
  "family=Anton&family=Oswald:wght@500;600;700&"
  "family=Inter:wght@400;500;600;700;800&"
  "family=JetBrains+Mono:wght@400;500;700&display=swap")

BASE = f"""
*{{margin:0;box-sizing:border-box;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;}}
:root{{--ink:{INK};--paper:{PAPER};--paper2:{PAPER2};--acc:{ACC};--accd:{ACC_D};--line:{LINE};--mute:{MUTE};
--serif:'Fraunces','Georgia',serif;--grot:'Archivo','Helvetica Neue',sans-serif;
--mono:'JetBrains Mono','Menlo',monospace;--cond:'Anton',sans-serif;--osw:'Oswald',sans-serif;--inter:'Inter',sans-serif;
--card:#FCFAF5;--soft:#33291D;}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--paper2);color:var(--ink);}}
.grain{{position:absolute;inset:0;z-index:8;pointer-events:none;mix-blend-mode:multiply;opacity:.05;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");background-size:250px;}}
"""

def doc(css, body):
    return (f"<!doctype html><html lang='es'><head><meta charset='utf-8'>"
            f"<style>@import url('{FONTS}');{BASE}{css}</style></head>"
            f"<body>{body}</body></html>")

# ── CSS MODO C ──────────────────────────────────────────────────────────────
C_CSS = r"""
.c{font-family:var(--inter);}
.c .cgrid{position:absolute;inset:0;z-index:0;opacity:.55;
 background-image:radial-gradient(circle, var(--line) 1.5px, transparent 1.7px);
 background-size:34px 34px;background-position:6px 6px;}
.c .wrap{position:relative;z-index:3;height:100%;padding:84px 84px 78px;display:flex;flex-direction:column;}

/* ── FURNITURE ── */
.c .head{display:flex;justify-content:space-between;align-items:center;}
.c .idchip{display:flex;align-items:center;gap:15px;background:var(--card);border:1.5px solid var(--line);
 border-radius:100px;padding:9px 22px 9px 9px;box-shadow:0 6px 18px rgba(33,27,20,.05);}
.c .idchip .av{width:52px;height:52px;border-radius:50%;overflow:hidden;flex:none;border:1.5px solid var(--line);background:var(--paper);}
.c .idchip .av img{width:100%;height:100%;object-fit:cover;object-position:47% 22%;transform:scale(1.5);}
.c .idchip .nm{font:800 23px/1 var(--grot);letter-spacing:.02em;color:var(--ink);}
.c .idchip .nm small{display:block;font:500 12px/1 var(--mono);letter-spacing:.13em;text-transform:uppercase;color:var(--mute);margin-top:6px;}
.c .tagchip{display:flex;align-items:center;gap:10px;font:600 15px/1 var(--mono);letter-spacing:.12em;
 color:var(--mute);background:var(--card);border:1.5px solid var(--line);border-radius:100px;padding:14px 20px;}
.c .tagchip .d{width:9px;height:9px;border-radius:50%;background:var(--acc);}

.c .foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;padding-top:34px;}
.c .count{font:700 19px/1 var(--mono);letter-spacing:.06em;color:var(--ink);}
.c .count i{font-style:normal;color:var(--mute);}
.c .prog{display:flex;gap:11px;align-items:center;}
.c .prog b{width:11px;height:11px;border-radius:50%;background:var(--line);display:block;}
.c .prog b.on{background:var(--acc);width:30px;border-radius:100px;}
.c .swipe{font:700 17px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mute);}

/* ── HEADINGS ── */
.c .eye{align-self:flex-start;display:inline-flex;align-items:center;gap:11px;font:600 17px/1 var(--mono);
 letter-spacing:.16em;text-transform:uppercase;color:var(--accd);background:rgba(225,82,42,.07);
 border:1.5px solid rgba(225,82,42,.30);border-radius:100px;padding:13px 20px;}
.c .eye .d{width:8px;height:8px;border-radius:50%;background:var(--acc);}
.c .h1{font:900 120px/0.95 var(--grot);letter-spacing:-.035em;color:var(--ink);}
.c .h1 .hl{color:var(--acc);}
.c .sub{font:400 32px/1.42 var(--inter);color:var(--soft);text-wrap:balance;}
.c .sub b{font-weight:700;color:var(--ink);}
.c .rem{font:700 35px/1.32 var(--grot);letter-spacing:-.01em;color:var(--ink);text-wrap:balance;}
.c .rem .hl{color:var(--acc);}

/* ── CARD BASE ── */
.c .card{background:var(--card);border:1.5px solid var(--line);border-radius:26px;box-shadow:0 12px 34px rgba(33,27,20,.06);}

/* ── C1 output stack ── */
.c .stack{display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px;}
.c .ocard{background:var(--card);border:1.5px solid var(--line);border-radius:24px;padding:18px 18px 20px;
 box-shadow:0 14px 32px rgba(33,27,20,.07);display:flex;flex-direction:column;gap:16px;}
.c .prev{height:196px;border-radius:16px;background:var(--paper);border:1px solid var(--line);
 position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;}
.c .olabel{display:flex;align-items:center;justify-content:space-between;}
.c .olabel .nm{font:800 27px/1 var(--grot);color:var(--ink);}
.c .otag{font:500 15px/1 var(--mono);letter-spacing:.04em;color:var(--mute);background:var(--paper);
 border:1px solid var(--line);border-radius:8px;padding:8px 11px;}
.c .reelframe{width:98px;height:154px;border-radius:14px;background:linear-gradient(158deg,#EBE4D6,#DCD3C1);
 border:1px solid var(--line);display:flex;align-items:center;justify-content:center;}
.c .playbtn{width:46px;height:46px;border-radius:50%;background:var(--acc);position:relative;box-shadow:0 5px 14px rgba(225,82,42,.4);}
.c .playbtn:after{content:'';position:absolute;left:53%;top:50%;transform:translate(-50%,-50%);
 border-left:15px solid #FCFAF5;border-top:9px solid transparent;border-bottom:9px solid transparent;}
.c .carframe{width:152px;height:152px;border-radius:14px;background:#EEE7D9;border:1px solid var(--line);
 padding:18px;display:flex;flex-direction:column;justify-content:space-between;}
.c .carframe .ln{height:12px;border-radius:100px;background:#D8CFBC;}
.c .carframe .cdots{display:flex;gap:7px;align-items:center;}
.c .carframe .cdots i{width:8px;height:8px;border-radius:50%;background:#CFC5B1;}
.c .carframe .cdots i.on{background:var(--acc);width:22px;border-radius:100px;}
.c .postframe{width:152px;height:152px;border-radius:14px;background:#EEE7D9;border:1px solid var(--line);
 padding:16px;display:flex;flex-direction:column;gap:12px;}
.c .postframe .prow{display:flex;align-items:center;gap:9px;}
.c .postframe .pav{width:26px;height:26px;border-radius:50%;background:var(--acc);flex:none;}
.c .postframe .pbar{height:9px;border-radius:100px;background:#D8CFBC;}
.c .postframe .pimg{flex:1;border-radius:10px;background:linear-gradient(158deg,#E4DCCC,#D6CCB8);}

/* ── C2 comparison ── */
.c .cmp{display:flex;flex-direction:column;gap:22px;}
.c .cmpcard{background:var(--card);border:1.5px solid var(--line);border-radius:24px;padding:30px 34px;
 box-shadow:0 14px 32px rgba(33,27,20,.06);}
.c .cmpcard.hot{border-color:rgba(225,82,42,.45);box-shadow:0 16px 38px rgba(225,82,42,.12);}
.c .cmphead{display:flex;align-items:flex-start;justify-content:space-between;gap:20px;margin-bottom:24px;}
.c .cmptitle{font:800 36px/1 var(--grot);color:var(--ink);}
.c .cmptitle small{display:block;font:500 21px/1.2 var(--inter);color:var(--mute);margin-top:9px;}
.c .schip{flex:none;font:600 15px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;padding:12px 17px;border-radius:100px;}
.c .schip.slow{color:var(--mute);background:var(--paper);border:1.5px solid var(--line);}
.c .schip.fast{color:#FCFAF5;background:var(--acc);}
.c .meter{position:relative;height:24px;border-radius:100px;background:var(--paper);border:1.5px solid var(--line);overflow:hidden;}
.c .mfill{position:absolute;left:0;top:0;bottom:0;border-radius:100px;}
.c .mfill.slow{width:22%;background:repeating-linear-gradient(90deg,#9E9179 0 10px,transparent 10px 17px);}
.c .mfill.fast{width:88%;background:var(--acc);}
.c .scale{display:flex;justify-content:space-between;font:500 15px/1 var(--mono);color:#6E6552;margin-top:14px;letter-spacing:.05em;}
.c .scale b{color:var(--ink);font-weight:700;}
.c .scale b.g{color:var(--acc);}

/* ── C3 pipeline ── */
.c .pipe{display:flex;align-items:center;gap:20px;}
.c .inwin{width:296px;flex:none;background:var(--card);border:1.5px solid var(--line);border-radius:20px;
 overflow:hidden;box-shadow:0 14px 34px rgba(33,27,20,.08);}
.c .winbar{display:flex;align-items:center;gap:9px;padding:14px 18px;border-bottom:1.5px solid var(--line);background:var(--paper);}
.c .winbar i{width:11px;height:11px;border-radius:50%;background:var(--line);}
.c .winbar i.a{background:var(--acc);}
.c .winbar span{margin-left:6px;font:500 14px/1 var(--mono);color:var(--mute);letter-spacing:.04em;}
.c .inbody{padding:26px 24px 24px;}
.c .inbody .big{font:900 48px/1 var(--grot);color:var(--ink);letter-spacing:-.02em;}
.c .inbody .plus{font:500 21px/1 var(--mono);color:var(--acc);margin-top:13px;}
.c .mtags{display:flex;gap:9px;margin-top:22px;}
.c .mtag{font:500 15px/1 var(--mono);letter-spacing:.02em;color:var(--soft);background:var(--paper);
 border:1.5px solid var(--line);border-radius:9px;padding:9px 13px;display:flex;align-items:center;gap:7px;}
.c .mtag i{width:8px;height:8px;border-radius:50%;background:var(--mute);}
.c .arrow{flex:none;width:52px;display:flex;align-items:center;justify-content:center;
 font:400 60px/1 var(--grot);color:var(--acc);}
.c .outs{flex:1;display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;}
.c .out{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:17px 17px 15px;
 box-shadow:0 8px 20px rgba(33,27,20,.05);}
.c .out .n{font:500 14px/1 var(--mono);color:var(--acc);letter-spacing:.1em;}
.c .out .t{font:800 27px/1 var(--grot);color:var(--ink);margin-top:12px;letter-spacing:-.01em;}
.c .out.more{border-style:dashed;background:transparent;box-shadow:none;display:flex;align-items:center;justify-content:center;}
.c .out.more .t{color:#6E6552;margin:0;}

/* ── C4 profile ── */
.c .quote{font:400 33px/1.42 var(--inter);color:var(--soft);}
.c .quote .hl{color:var(--acc);font-weight:600;}
.c .pcard{background:var(--card);border:1.5px solid var(--line);border-radius:30px;padding:38px 40px;
 box-shadow:0 22px 54px rgba(33,27,20,.09);}
.c .pcard .prow{display:flex;align-items:center;gap:28px;}
.c .pcard .pav{width:134px;height:134px;border-radius:50%;overflow:hidden;flex:none;border:2px solid var(--ink);
 box-shadow:0 8px 22px rgba(33,27,20,.14);background:var(--paper);}
.c .pcard .pav img{width:100%;height:100%;object-fit:cover;object-position:47% 24%;transform:scale(1.44);}
.c .pcard .pinfo{flex:1;}
.c .pcard .pnm{font:800 48px/1 var(--grot);color:var(--ink);letter-spacing:-.01em;}
.c .pcard .phandle{font:500 21px/1 var(--mono);color:var(--acc);margin-top:12px;}
.c .pcard .pbio{font:500 22px/1.3 var(--inter);color:var(--mute);margin-top:10px;}
.c .pcard .pbtns{display:flex;gap:16px;margin-top:32px;}
.c .pcard .pbtn{flex:1;text-align:center;font:800 27px/1 var(--grot);padding:27px;border-radius:16px;letter-spacing:.005em;}
.c .pcard .pbtn.ig{background:var(--acc);color:#FCFAF5;box-shadow:0 12px 26px rgba(225,82,42,.32);}
.c .pcard .pbtn.yt{background:transparent;border:2px solid var(--ink);color:var(--ink);}
.c .close{font:700 33px/1.32 var(--grot);letter-spacing:-.01em;color:var(--ink);text-align:center;text-wrap:balance;}
.c .close .hl{color:var(--acc);}
.c .sub .hl{color:var(--acc);font-weight:700;}

/* ── S4 · 80/20 split ── */
.c .split{display:grid;grid-template-columns:1.5fr 1fr;gap:22px;align-items:stretch;}
.c .wcard{background:var(--card);border:1.5px solid var(--line);border-radius:24px;padding:26px 30px;
 box-shadow:0 14px 32px rgba(33,27,20,.06);display:flex;flex-direction:column;}
.c .wcard.you{border-color:rgba(225,82,42,.42);background:linear-gradient(180deg,rgba(225,82,42,.06),var(--card) 62%);
 box-shadow:0 16px 40px rgba(225,82,42,.13);}
.c .wch{display:flex;align-items:center;justify-content:space-between;padding-bottom:16px;margin-bottom:8px;border-bottom:1.5px solid var(--line);}
.c .wcard.you .wch{border-color:rgba(225,82,42,.28);}
.c .wlab{font:800 25px/1 var(--grot);letter-spacing:.005em;color:var(--ink);}
.c .wpct{font:900 30px/1 var(--grot);color:var(--ink);letter-spacing:-.02em;}
.c .wpct.hot{color:var(--acc);}
.c .wrow{display:flex;align-items:center;gap:14px;padding:10.5px 0;}
.c .ck{width:29px;height:29px;border-radius:9px;flex:none;background:var(--acc);color:#FCFAF5;
 display:flex;align-items:center;justify-content:center;font:700 16px/1 var(--inter);box-shadow:0 4px 11px rgba(225,82,42,.3);}
.c .wtxt{font:600 20px/1.14 var(--inter);color:var(--ink);}
.c .yfill{flex:1;display:flex;flex-direction:column;justify-content:center;gap:30px;padding:6px 0;}
.c .yrow{display:flex;align-items:flex-start;gap:16px;}
.c .ydot{width:15px;height:15px;border-radius:50%;flex:none;background:var(--acc);margin-top:7px;box-shadow:0 0 0 5px rgba(225,82,42,.15);}
.c .ytxt{display:flex;flex-direction:column;}
.c .ytxt .yt{font:800 29px/1.04 var(--grot);color:var(--ink);letter-spacing:-.01em;}
.c .ytxt .yd{font:500 17px/1.25 var(--inter);color:var(--mute);margin-top:7px;}

/* ── S5 · flujo stepper ── */
.c .flow{position:relative;display:flex;flex-direction:column;}
.c .flow:before{content:'';position:absolute;left:25px;top:46px;bottom:46px;width:2.5px;background:var(--line);border-radius:2px;}
.c .step{position:relative;display:flex;align-items:center;gap:20px;padding:10px 0;}
.c .snode{width:52px;height:52px;border-radius:15px;flex:none;background:var(--card);border:1.5px solid var(--line);
 display:flex;align-items:center;justify-content:center;font:800 22px/1 var(--grot);color:var(--soft);
 box-shadow:0 6px 16px rgba(33,27,20,.06);z-index:1;}
.c .step.hot .snode{background:var(--acc);border-color:var(--acc);color:#FCFAF5;box-shadow:0 8px 22px rgba(225,82,42,.34);}
.c .slabel{flex:1;font:700 28px/1.05 var(--grot);color:var(--ink);letter-spacing:-.005em;}
.c .step.hot .slabel{color:var(--acc);}
.c .schp{flex:none;font:600 14px/1 var(--mono);letter-spacing:.13em;text-transform:uppercase;padding:10px 15px;border-radius:100px;}
.c .schp.ia{color:var(--mute);background:var(--paper);border:1.5px solid var(--line);}
.c .schp.you{color:#FCFAF5;background:var(--acc);box-shadow:0 6px 15px rgba(225,82,42,.3);}

/* ── S6 · 5 P list ── */
.c .plist{display:flex;flex-direction:column;gap:13px;}
.c .prow{display:flex;align-items:center;gap:22px;background:var(--card);border:1.5px solid var(--line);
 border-radius:20px;padding:17px 26px;box-shadow:0 10px 26px rgba(33,27,20,.05);}
.c .pbadge{width:60px;height:60px;border-radius:16px;flex:none;background:rgba(225,82,42,.09);
 border:1.5px solid rgba(225,82,42,.32);color:var(--acc);display:flex;align-items:center;justify-content:center;font:800 25px/1 var(--grot);}
.c .ptxt{display:flex;flex-direction:column;}
.c .ptxt .pt{font:800 27px/1 var(--grot);color:var(--ink);letter-spacing:-.005em;}
.c .ptxt .pd{font:500 19px/1.2 var(--inter);color:var(--mute);margin-top:7px;}

/* ── S7 · notificación ── */
.c .notif{display:flex;flex-direction:column;gap:14px;}
.c .ncard{display:flex;align-items:center;gap:20px;background:var(--card);border:1.5px solid var(--line);
 border-radius:24px;padding:24px 28px;box-shadow:0 18px 44px rgba(33,27,20,.1);}
.c .nicon{width:64px;height:64px;border-radius:18px;flex:none;background:var(--acc);
 display:flex;align-items:center;justify-content:center;color:#FCFAF5;font:700 32px/1 var(--inter);box-shadow:0 8px 20px rgba(225,82,42,.32);}
.c .nbody{flex:1;}
.c .ntop{display:flex;justify-content:space-between;align-items:center;}
.c .napp{font:600 14px/1 var(--mono);letter-spacing:.13em;text-transform:uppercase;color:var(--mute);}
.c .ntime{font:500 14px/1 var(--mono);color:var(--mute);}
.c .ntitle{font:800 28px/1.08 var(--grot);color:var(--ink);margin-top:9px;letter-spacing:-.005em;}
.c .nsub{font:500 19px/1.2 var(--inter);color:var(--soft);margin-top:5px;}
.c .ncard.mini{padding:18px 24px;box-shadow:0 10px 26px rgba(33,27,20,.05);opacity:.94;}
.c .ncard.mini .nicon{width:48px;height:48px;border-radius:14px;background:var(--paper);border:1.5px solid rgba(225,82,42,.42);color:var(--acc);font-size:24px;box-shadow:none;}
.c .ncard.mini .ntitle{font-size:23px;margin-top:0;}

/* ── S8 · quote ── */
.c .qcard{position:relative;background:var(--card);border:1.5px solid var(--line);border-radius:26px;
 padding:46px 46px 38px;box-shadow:0 16px 40px rgba(33,27,20,.07);overflow:hidden;}
.c .qmark{position:absolute;top:2px;left:30px;font:700 150px/1 var(--serif);color:rgba(225,82,42,.16);pointer-events:none;}
.c .qtext{position:relative;font:italic 500 34px/1.42 var(--serif);color:var(--ink);}
.c .qtext .hl{color:var(--acc);}
.c .qauth{display:flex;align-items:center;gap:11px;margin-top:24px;font:600 16px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mute);}
.c .qauth .d{width:8px;height:8px;border-radius:50%;background:var(--acc);}
"""

# ── FURNITURE HELPERS ────────────────────────────────────────────────────────
def head(tag="@cristhianfonseca.jc"):
    return (f"<div class='head'>"
            f"<div class='idchip'><span class='av'><img src='{ASSET}'></span>"
            f"<span class='nm'>CRISTHIAN FONSECA<small>Sistemas de contenido · IA</small></span></div>"
            f"<div class='tagchip'><span class='d'></span>{tag}</div></div>")

def foot(n, swipe="Desliza →"):
    dots = "".join(f"<b class='on'></b>" if i == n else "<b></b>" for i in range(1, 10))
    return (f"<div class='foot'><span class='count'>0{n} <i>/ 09</i></span>"
            f"<span class='prog'>{dots}</span>"
            f"<span class='swipe'>{swipe}</span></div>")

def slide(n, inner, tag="@cristhianfonseca.jc", swipe="Desliza →"):
    return (f"<div class='slide c'><div class='cgrid'></div><div class='grain'></div>"
            f"<div class='wrap'>{head(tag)}{inner}{foot(n, swipe)}</div></div>")

# ── SLIDES ───────────────────────────────────────────────────────────────────
C = {}

# C-1 COVER
C[1] = slide(1,
  "<div class='eye' style='margin-top:70px'><span class='d'></span>Automatización de contenido con IA</div>"
  "<div class='h1' style='margin-top:26px'>Un video.<br><span class='hl'>Un mes</span> de<br>contenido.</div>"
  "<div class='sub' style='margin-top:34px;max-width:88%'>Cómo convertimos <b>1 video</b> en semanas de reels, "
  "carruseles y posts — casi todo automatizado con IA.</div>"
  "<div class='stack' style='margin-top:52px'>"
    "<div class='ocard'><div class='prev'><div class='reelframe'><div class='playbtn'></div></div></div>"
      "<div class='olabel'><span class='nm'>Reel</span><span class='otag'>0:30</span></div></div>"
    "<div class='ocard'><div class='prev'><div class='carframe'>"
        "<div class='ln' style='width:82%'></div><div class='ln' style='width:58%'></div>"
        "<div class='cdots'><i class='on'></i><i></i><i></i></div></div></div>"
      "<div class='olabel'><span class='nm'>Carrusel</span><span class='otag'>1/8</span></div></div>"
    "<div class='ocard'><div class='prev'><div class='postframe'>"
        "<div class='prow'><span class='pav'></span><span class='pbar' style='flex:1'></span></div>"
        "<div class='pimg'></div><div class='pbar' style='width:70%'></div></div></div>"
      "<div class='olabel'><span class='nm'>Post</span><span class='otag'>IG</span></div></div>"
  "</div>")

# C-2 · 7 HORAS
C[2] = slide(2,
  "<div class='eye' style='margin-top:60px'><span class='d'></span>La regla de las 7 horas</div>"
  "<div class='h1' style='margin-top:24px;font-size:152px'>7 <span class='hl'>horas</span>.</div>"
  "<div class='sub' style='margin-top:22px;max-width:90%'>Una persona necesita pasar <b>~7 horas</b> contigo "
  "antes de confiar y comprarte.</div>"
  "<div class='cmp' style='margin-top:44px'>"
    "<div class='cmpcard'><div class='cmphead'>"
        "<div class='cmptitle'>Reels de 30s<small>tardas una eternidad</small></div>"
        "<div class='schip slow'>Lento</div></div>"
      "<div class='meter'><div class='mfill slow'></div></div>"
      "<div class='scale'><span>0h</span><span>meta&nbsp;·&nbsp;<b>7h</b></span></div></div>"
    "<div class='cmpcard hot'><div class='cmphead'>"
        "<div class='cmptitle'>YouTube 20–30 min<small>llegas antes a las 7h</small></div>"
        "<div class='schip fast'>Rápido</div></div>"
      "<div class='meter'><div class='mfill fast'></div></div>"
      "<div class='scale'><span>0h</span><span>meta&nbsp;·&nbsp;<b class='g'>7h ✓</b></span></div></div>"
  "</div>"
  "<div class='rem' style='margin-top:44px;max-width:96%'>No vendes más por publicar más. Vendes más por "
  "<span class='hl'>generar más confianza</span>.</div>")

# C-3 · 1 VIDEO, 5 PIEZAS
C[3] = slide(3,
  "<div class='eye' style='margin-top:60px'><span class='d'></span>El motor del sistema</div>"
  "<div class='h1' style='margin-top:24px'>1 video,<br><span class='hl'>5 piezas</span>.</div>"
  "<div class='sub' style='margin-top:24px;max-width:92%'>De la <b>transcripción</b> de un solo video salen "
  "cinco formatos. La IA investiga, guioniza y diseña.</div>"
  "<div class='pipe' style='margin-top:48px'>"
    "<div class='inwin'><div class='winbar'><i class='a'></i><i></i><i></i><span>input.mp4</span></div>"
      "<div class='inbody'><div class='big'>1 video</div><div class='plus'>+ transcripción</div>"
        "<div class='mtags'><span class='mtag'><i></i>Whisper</span><span class='mtag'><i></i>Claude</span></div>"
      "</div></div>"
    "<div class='arrow'>→</div>"
    "<div class='outs'>"
      "<div class='out'><div class='n'>01</div><div class='t'>Reels</div></div>"
      "<div class='out'><div class='n'>02</div><div class='t'>Carruseles</div></div>"
      "<div class='out'><div class='n'>03</div><div class='t'>Posts</div></div>"
      "<div class='out'><div class='n'>04</div><div class='t'>Guiones</div></div>"
      "<div class='out'><div class='n'>05</div><div class='t'>Emails</div></div>"
      "<div class='out more'><div class='t'>+ más</div></div>"
    "</div>"
  "</div>"
  "<div class='rem' style='margin-top:46px;max-width:96%'>La transcripción es <span class='hl'>el combustible</span>. "
  "Se la pasas a la IA y arma todo el sistema.</div>")

# C-4 · 80 / 20 — QUIÉN HACE QUÉ
C[4] = slide(4,
  "<div class='eye' style='margin-top:52px'><span class='d'></span>Quién hace qué</div>"
  "<div class='h1' style='margin-top:22px;font-size:104px'>La IA hace<br>el <span class='hl'>80%</span>.</div>"
  "<div class='split' style='margin-top:38px'>"
    "<div class='wcard'>"
      "<div class='wch'><span class='wlab'>La IA</span><span class='wpct'>80%</span></div>"
      "<div class='wrow'><span class='ck'>✓</span><span class='wtxt'>Investiga los ganadores</span></div>"
      "<div class='wrow'><span class='ck'>✓</span><span class='wtxt'>Guion base</span></div>"
      "<div class='wrow'><span class='ck'>✓</span><span class='wtxt'>Miniaturas</span></div>"
      "<div class='wrow'><span class='ck'>✓</span><span class='wtxt'>Edición + animaciones + subtítulos</span></div>"
      "<div class='wrow'><span class='ck'>✓</span><span class='wtxt'>Descripciones</span></div>"
      "<div class='wrow'><span class='ck'>✓</span><span class='wtxt'>Distribución</span></div>"
      "<div class='wrow'><span class='ck'>✓</span><span class='wtxt'>Diseña los carruseles</span></div>"
    "</div>"
    "<div class='wcard you'>"
      "<div class='wch'><span class='wlab'>Solo tú</span><span class='wpct hot'>20%</span></div>"
      "<div class='yfill'>"
        "<div class='yrow'><span class='ydot'></span><span class='ytxt'><span class='yt'>Grabar</span>"
          "<span class='yd'>ponerte frente a la cámara</span></span></div>"
        "<div class='yrow'><span class='ydot'></span><span class='ytxt'><span class='yt'>Tu criterio y tu esencia</span>"
          "<span class='yd'>lo que te hace tú</span></span></div>"
      "</div>"
    "</div>"
  "</div>"
  "<div class='rem' style='margin-top:36px;max-width:97%'>Lo que genera confianza <span class='hl'>no se automatiza</span>: "
  "tu cara y tu voz.</div>")

# C-5 · EL FLUJO
C[5] = slide(5,
  "<div class='eye' style='margin-top:52px'><span class='d'></span>De la idea a publicar</div>"
  "<div class='h1' style='margin-top:22px;font-size:86px;letter-spacing:-.008em;word-spacing:.05em'>El flujo,<br>de punta a punta.</div>"
  "<div class='flow' style='margin-top:38px'>"
    "<div class='step'><span class='snode'>1</span><span class='slabel'>Investigar ganadores</span><span class='schp ia'>IA</span></div>"
    "<div class='step'><span class='snode'>2</span><span class='slabel'>Guionizar (intro + CTA)</span><span class='schp ia'>IA</span></div>"
    "<div class='step hot'><span class='snode'>3</span><span class='slabel'>Grabar</span><span class='schp you'>Tú</span></div>"
    "<div class='step'><span class='snode'>4</span><span class='slabel'>Editar con IA</span><span class='schp ia'>IA</span></div>"
    "<div class='step'><span class='snode'>5</span><span class='slabel'>Título + miniatura</span><span class='schp ia'>IA</span></div>"
    "<div class='step'><span class='snode'>6</span><span class='slabel'>Distribuir</span><span class='schp ia'>IA</span></div>"
    "<div class='step'><span class='snode'>7</span><span class='slabel'>Publicar</span><span class='schp ia'>IA</span></div>"
  "</div>"
  "<div class='rem' style='margin-top:34px;max-width:97%'><span class='hl'>Un solo paso</span> es tuyo. El resto corre solo.</div>")

# C-6 · LAS 5 P
C[6] = slide(6,
  "<div class='eye' style='margin-top:52px'><span class='d'></span>El gancho que retiene</div>"
  "<div class='h1' style='margin-top:22px;font-size:96px'>La intro: <span class='hl'>5 P</span>.</div>"
  "<div class='plist' style='margin-top:36px'>"
    "<div class='prow'><span class='pbadge'>P1</span><span class='ptxt'><span class='pt'>Promesa</span>"
      "<span class='pd'>qué va a conseguir</span></span></div>"
    "<div class='prow'><span class='pbadge'>P2</span><span class='ptxt'><span class='pt'>Prueba</span>"
      "<span class='pd'>por qué creerte</span></span></div>"
    "<div class='prow'><span class='pbadge'>P3</span><span class='ptxt'><span class='pt'>Plan</span>"
      "<span class='pd'>cómo lo vas a lograr</span></span></div>"
    "<div class='prow'><span class='pbadge'>P4</span><span class='ptxt'><span class='pt'>Picture</span>"
      "<span class='pd'>píntale el resultado</span></span></div>"
    "<div class='prow'><span class='pbadge'>P5</span><span class='ptxt'><span class='pt'>Pain</span>"
      "<span class='pd'>el dolor real</span></span></div>"
  "</div>"
  "<div class='rem' style='margin-top:32px;max-width:97%'>Sin gancho no hay sistema: si no se quedan, no hay 7 horas.</div>")

# C-7 · EL RESULTADO
C[7] = slide(7,
  "<div class='eye' style='margin-top:52px'><span class='d'></span>El resultado</div>"
  "<div class='h1' style='margin-top:22px;font-size:96px'>Te levantas y<br><span class='hl'>ya está hecho</span>.</div>"
  "<div class='sub' style='margin-top:26px;max-width:96%'>Por la mañana ya tienes <b>2–3 carruseles</b> y los guiones listos. "
  "Tú solo grabas, subes al Drive, y la IA edita, subtitula y publica.</div>"
  "<div class='notif' style='margin-top:44px'>"
    "<div class='ncard'><span class='nicon'>✓</span><div class='nbody'>"
      "<div class='ntop'><span class='napp'>Contenido IA</span><span class='ntime'>ahora</span></div>"
      "<div class='ntitle'>2–3 carruseles listos</div>"
      "<div class='nsub'>Listos para revisar y publicar</div></div></div>"
    "<div class='ncard mini'><span class='nicon'>✓</span><div class='nbody'>"
      "<div class='ntitle'>Guiones y edición del día, listos</div></div></div>"
  "</div>"
  "<div class='rem' style='margin-top:44px;max-width:97%'>Más contenido. Mejor. En menos tiempo.</div>")

# C-8 · POR QUÉ AHORA
C[8] = slide(8,
  "<div class='eye' style='margin-top:52px'><span class='d'></span>Por qué ahora</div>"
  "<div class='h1' style='margin-top:22px;font-size:100px'>Adáptate o<br><span class='hl'>desaparece</span>.</div>"
  "<div class='qcard' style='margin-top:44px'>"
    "<span class='qmark'>“</span>"
    "<div class='qtext'>No sobrevive el más fuerte, sino el que mejor <span class='hl'>se adapta</span>.</div>"
    "<div class='qauth'><span class='d'></span>Charles Darwin · adaptado</div>"
  "</div>"
  "<div class='sub' style='margin-top:32px;max-width:95%'>Si no te adaptas a la IA <b>ahora</b>, en menos de un año "
  "estás fuera del mercado.</div>"
  "<div class='rem' style='margin-top:40px;max-width:97%'>El que aparece en todos lados, con calidad, gana.</div>")

# C-9 · CTA (sin Darwin)
C[9] = slide(9,
  "<div class='eye' style='margin-top:58px'><span class='d'></span>El sistema completo</div>"
  "<div class='h1' style='margin-top:22px;font-size:150px'>Sígueme.</div>"
  "<div class='sub' style='margin-top:26px;max-width:94%'>Cada semana desgloso el <span class='hl'>sistema completo</span> — "
  "guiones, prompts, edición con IA y distribución — paso a paso.</div>"
  "<div style='margin-top:auto'></div>"
  "<div class='pcard'>"
    "<div class='prow'><span class='pav'><img src='" + ASSET + "'></span>"
      "<div class='pinfo'><div class='pnm'>Cristhian Fonseca</div><div class='phandle'>@cristhianfonseca.jc</div>"
      "<div class='pbio'>Sistemas de contenido · IA</div></div></div>"
    "<div class='pbtns'><div class='pbtn ig'>Seguir en Instagram</div>"
      "<div class='pbtn yt'>Suscribirte en YouTube</div></div>"
  "</div>"
  "<div class='close' style='margin-top:28px'>No lo montes solo. <span class='hl'>Te muestro cómo</span>.</div>",
  tag="@cristhianfonseca.jc", swipe="FIN · 09")

for n, html in C.items():
    (REN / f"C-{n}.html").write_text(doc(C_CSS, html), encoding="utf-8")

print("OK: escritos", sorted(str(p.name) for p in REN.glob("C-*.html")))
