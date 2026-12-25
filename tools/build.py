"""Génère svg/*.svg et index.html. Usage : python3 tools/build.py
Fichier allégé : python3 tools/build.py --seulement attendre,dormir,alarme  ->  svg/robot-leger.svg"""
import math, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
os.makedirs("svg", exist_ok=True)
STATES={'attendre':'Robot qui attend','dormir':'Robot qui dort','interpeller':'Robot qui interpelle','travailler':'Robot qui travaille'}
def gear(cx,cy,r1,r2,n=8):
    p=[]
    for i in range(n):
        a=2*math.pi*i/n; s=2*math.pi/n
        for r,d in((r1,-.32),(r2,-.18),(r2,.18),(r1,.32)):
            p.append(f'{cx+r*math.cos(a+d*s):.1f} {cy+r*math.sin(a+d*s):.1f}')
    return 'M'+'L'.join(p)+'Z'
BASE='''
.rbt{--shell:var(--rbt-shell,#FFB43D);--shade:var(--rbt-shade,#EE9328);--limb:var(--rbt-limb,#5B6A97);--screen:var(--rbt-screen,#1E2943);--glow:var(--rbt-glow,#7DF3E1);--accent:var(--rbt-accent,#FF6B5E);--prop:var(--rbt-prop,#7F8FD0);overflow:visible}
.rbt g,.rbt path,.rbt rect,.rbt circle,.rbt ellipse{transform-box:view-box}
.rbt-shell{fill:var(--shell)}.rbt-shade{fill:var(--shade)}.rbt-limb{fill:var(--limb)}.rbt-screen{fill:var(--screen)}.rbt-glow{fill:var(--glow)}.rbt-accent{fill:var(--accent)}.rbt-prop-f{fill:var(--prop)}.rbt-light{fill:#FFF6E3}
.rbt-l{fill:none;stroke-linecap:round;stroke-linejoin:round}
.rbt-l-limb{stroke:var(--limb)}.rbt-l-glow{stroke:var(--glow)}.rbt-l-prop{stroke:var(--prop)}.rbt-l-accent{stroke:var(--accent)}
.rbt-pose,.rbt-sw{transition:transform .45s cubic-bezier(.3,1.4,.5,1),opacity .25s}
.rbt-sw{opacity:0}
.rbt-a-hop,.rbt-shadow{transition:transform .45s}
.rbt-hand{fill:var(--shell);stroke:var(--shade);stroke-width:2}.rbt-o-fr{transform-origin:148px 214px}
.rbt-o-torso,.rbt-p-torso{transform-origin:120px 198px}.rbt-o-head{transform-origin:120px 134px}.rbt-o-ant{transform-origin:120px 56px}
.rbt-o-al{transform-origin:84px 150px}.rbt-o-ar{transform-origin:156px 150px}.rbt-o-eyes{transform-origin:120px 93px}
.rbt-o-fl{transform-origin:92px 214px}.rbt-o-shadow{transform-origin:120px 217px}.rbt-o-bulb{transform-origin:130px 27px}
.rbt-o-mouth{transform-origin:120px 111px}.rbt-o-gear{transform-origin:38px 62px}.rbt-o-bubble{transform-origin:192px 70px}
@media (prefers-reduced-motion:reduce){.rbt *{animation:none!important;transition:none!important}}
'''
S={}
S['attendre']='''
@ .rbt-e-open,@ .rbt-m-smile{opacity:1}
@ .rbt-a-torso{animation:rbt-breathe 3s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-wait-head 6s ease-in-out infinite}
@ .rbt-a-look{animation:rbt-wait-look 6s ease-in-out infinite}
@ .rbt-a-blink{animation:rbt-blink 3s linear infinite}
@ .rbt-a-ant{animation:rbt-sway 3s ease-in-out infinite}
@ .rbt-a-al{animation:rbt-arm 3s ease-in-out infinite}
@ .rbt-a-ar{animation:rbt-arm 3s ease-in-out infinite reverse}
@ .rbt-a-fl{animation:rbt-tap 6s ease-in-out infinite}
@keyframes rbt-breathe{50%{transform:scale(1.015,.98)}}
@keyframes rbt-wait-head{0%,18%,82%,to{transform:none}26%,44%{transform:rotate(-4deg)}54%,74%{transform:rotate(4deg)}}
@keyframes rbt-wait-look{0%,16%,84%,to{transform:none}24%,44%{transform:translateX(-9px)}54%,74%{transform:translateX(9px)}}
@keyframes rbt-blink{0%,91%,to{transform:none}95%{transform:scaleY(.08)}}
@keyframes rbt-sway{0%,to{transform:rotate(-4deg)}50%{transform:rotate(5deg)}}
@keyframes rbt-arm{0%,to{transform:rotate(-3deg)}50%{transform:rotate(4deg)}}
@keyframes rbt-tap{0%,50%,56%,62%,68%,to{transform:none}53%,59%,65%{transform:rotate(-16deg)}}
'''
S['dormir']='''
@ .rbt-e-closed,@ .rbt-m-o,@ .rbt-pr-sleep{opacity:1}
@ .rbt-p-torso{transform:translateY(11px)}
@ .rbt-p-head{transform:translateY(5px) rotate(9deg)}
@ .rbt-p-ant{transform:rotate(34deg)}
@ .rbt-p-fl{transform:translateX(-9px)}@ .rbt-p-fr{transform:translateX(9px)}
@ .rbt-p-al{transform:rotate(-8deg)}@ .rbt-p-ar{transform:rotate(8deg)}
@ .rbt-bulb{opacity:.45}
@ .rbt-a-torso{animation:rbt-snore 4s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-nod 4s ease-in-out infinite}
@ .rbt-a-mouth{animation:rbt-puff 4s ease-in-out infinite}
@ .rbt-led{animation:rbt-dim 4s ease-in-out infinite}
@ .rbt-z{animation:rbt-z 4s linear infinite both}
@ .rbt-z2{animation-delay:-2.67s}@ .rbt-z3{animation-delay:-1.33s}
@keyframes rbt-snore{0%,to{transform:none}45%{transform:scale(1.035,1.03)}}
@keyframes rbt-nod{0%,to{transform:rotate(2deg)}45%{transform:rotate(-2deg)}}
@keyframes rbt-puff{0%,to{transform:scale(.7)}45%{transform:scale(1.25)}}
@keyframes rbt-dim{0%,to{opacity:.25}45%{opacity:1}}
@keyframes rbt-z{0%{transform:translate(172px,62px) scale(.4) rotate(-8deg);opacity:0}15%{opacity:1}70%{opacity:1}to{transform:translate(206px,8px) scale(1.25) rotate(12deg);opacity:0}}
'''
S['interpeller']='''
@ .rbt-e-open,@ .rbt-m-open,@ .rbt-pr-call{opacity:1}
@ .rbt-p-eyes{transform:scale(1.14)}
@ .rbt-p-ar{transform:translate(3px,-3px) rotate(-92deg)}
@ .rbt-p-al{transform:rotate(14deg)}
@ .rbt-a-hop{animation:rbt-hop 1.6s ease-in-out infinite}
@ .rbt-shadow{animation:rbt-hop-shadow 1.6s ease-in-out infinite}
@ .rbt-a-torso{animation:rbt-squash 1.6s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-call-head 1.6s ease-in-out infinite}
@ .rbt-a-ar{animation:rbt-wave .4s ease-in-out infinite alternate}
@ .rbt-a-al{animation:rbt-arm-up 1.6s ease-in-out infinite}
@ .rbt-a-mouth{animation:rbt-talk .4s ease-in-out infinite alternate}
@ .rbt-a-blink{animation:rbt-blink 3.2s linear infinite}
@ .rbt-bulb{animation:rbt-flash .8s ease-in-out infinite}
@ .rbt-a-bubble{animation:rbt-pop 1.6s ease-in-out infinite}
@ .rbt-w1{animation:rbt-ping .8s ease-out infinite}@ .rbt-w2{animation:rbt-ping .8s .15s ease-out infinite}
@keyframes rbt-hop{0%,12%,38%,64%,to{transform:none}25%{transform:translateY(-12px)}51%{transform:translateY(-6px)}}
@keyframes rbt-hop-shadow{0%,12%,38%,64%,to{transform:none}25%{transform:scale(.78)}51%{transform:scale(.88)}}
@keyframes rbt-squash{0%,64%,to{transform:none}10%,40%{transform:scale(1.05,.94)}25%{transform:scale(.97,1.03)}}
@keyframes rbt-call-head{0%,to{transform:rotate(-3deg)}50%{transform:rotate(4deg)}}
@keyframes rbt-wave{from{transform:rotate(-16deg)}to{transform:rotate(18deg)}}
@keyframes rbt-arm-up{0%,64%,to{transform:none}25%{transform:rotate(26deg)}}
@keyframes rbt-talk{from{transform:scale(.9,.55)}to{transform:scale(1.08,1.1)}}
@keyframes rbt-blink{0%,91%,to{transform:none}95%{transform:scaleY(.08)}}
@keyframes rbt-flash{0%,to{transform:none}50%{transform:scale(1.3)}}
@keyframes rbt-pop{0%,to{transform:rotate(-3deg)}20%{transform:scale(1.14) rotate(5deg)}45%{transform:scale(1) rotate(-4deg)}}
@keyframes rbt-ping{0%{opacity:0}40%{opacity:1}to{opacity:0}}
'''
S['travailler']='''
@ .rbt-e-open,@ .rbt-m-flat,@ .rbt-pr-work{opacity:1}
@ .rbt-p-head{transform:translateY(5px)}
@ .rbt-p-eyes{transform:translateY(6px) scaleY(.68)}
@ .rbt-p-ar{transform:rotate(84deg) scale(.76)}
@ .rbt-p-al{transform:rotate(-84deg) scale(.76)}
@ .rbt-a-head{animation:rbt-focus 4s ease-in-out infinite}
@ .rbt-a-look{animation:rbt-read 2s linear infinite}
@ .rbt-a-blink{animation:rbt-blink 4s linear infinite}
@ .rbt-a-ar{animation:rbt-type-r .32s ease-in-out infinite alternate}
@ .rbt-a-al{animation:rbt-type-l .32s ease-in-out infinite alternate}
@ .rbt-a-ant{animation:rbt-buzz .32s ease-in-out infinite alternate}
@ .rbt-bulb,@ .rbt-led{animation:rbt-think 1s ease-in-out infinite}
@ .rbt-gear{animation:rbt-spin 4s linear infinite}
@ .rbt-c{animation:rbt-line 4s ease-out infinite both}
@ .rbt-c2{animation-name:rbt-line2}@ .rbt-c3{animation-name:rbt-line3}
@keyframes rbt-focus{0%,to{transform:rotate(-1.5deg)}50%{transform:translateY(1.5px) rotate(1.5deg)}}
@keyframes rbt-read{0%{transform:translateX(-7px)}80%{transform:translateX(7px)}to{transform:translateX(-7px)}}
@keyframes rbt-blink{0%,91%,to{transform:none}95%{transform:scaleY(.08)}}
@keyframes rbt-type-r{from{transform:rotate(-5deg)}to{transform:rotate(13deg)}}
@keyframes rbt-type-l{from{transform:rotate(-13deg)}to{transform:rotate(5deg)}}
@keyframes rbt-buzz{from{transform:rotate(-1.5deg)}to{transform:rotate(1.5deg)}}
@keyframes rbt-think{0%,to{opacity:1}50%{opacity:.45}}
@keyframes rbt-spin{to{transform:rotate(360deg)}}
@keyframes rbt-line{0%{transform:scaleX(0)}20%,92%{transform:scaleX(1);opacity:1}to{transform:scaleX(1);opacity:0}}
@keyframes rbt-line2{0%,22%{transform:scaleX(0)}45%,92%{transform:scaleX(1);opacity:1}to{transform:scaleX(1);opacity:0}}
@keyframes rbt-line3{0%,48%{transform:scaleX(0)}70%,92%{transform:scaleX(1);opacity:1}to{transform:scaleX(1);opacity:0}}
'''
EYES={'open':'<g class="rbt-sw rbt-e-open rbt-glow"><rect x="93" y="82" width="14" height="22" rx="7"/><rect x="133" y="82" width="14" height="22" rx="7"/></g>',
'closed':'<path class="rbt-sw rbt-e-closed rbt-l rbt-l-glow" stroke-width="4.5" d="M91 92q9 8 18 0M131 92q9 8 18 0"/>'}
M={'smile':'<path class="rbt-sw rbt-m-smile rbt-l rbt-l-glow" stroke-width="3.5" d="M114 109q6 5 12 0"/>',
'o':'<circle class="rbt-sw rbt-m-o rbt-glow" cx="120" cy="110" r="4"/>',
'open':'<path class="rbt-sw rbt-m-open rbt-accent" d="M111 106h18a9 9 0 0 1-18 0z"/>',
'flat':'<path class="rbt-sw rbt-m-flat rbt-l rbt-l-glow" stroke-width="3.5" d="M115 113h10"/>'}
Z='d="M-7 -8H7L-7 8H7"'
P={'dormir':f'''<g class="rbt-sw rbt-pr-sleep rbt-l rbt-l-prop" stroke-width="4.5"><path class="rbt-z" transform="translate(178 52) scale(.55)" {Z}/><path class="rbt-z rbt-z2" transform="translate(190 34) scale(.8)" {Z}/><path class="rbt-z rbt-z3" transform="translate(206 12) scale(1.1)" {Z}/></g>''',
'interpeller':'''<g class="rbt-sw rbt-pr-call"><g class="rbt-l rbt-l-accent" stroke-width="4"><path class="rbt-w1" d="M115 17q-6 9-2 19M145 17q6 9 2 19"/><path class="rbt-w2" d="M105 11q-10 15-3 31M155 11q10 15 3 31"/></g><g class="rbt-a-bubble rbt-o-bubble"><path class="rbt-accent" d="M192 20h22a14 14 0 0 1 14 14v18a14 14 0 0 1-14 14h-9l-13 11v-11a14 14 0 0 1-14-14V34a14 14 0 0 1 14-14z"/><path class="rbt-light" d="M199 28h8l-1.6 18h-4.8z"/><circle class="rbt-light" cx="203" cy="54" r="4"/></g></g>''',
'travailler':f'''<g class="rbt-sw rbt-pr-work"><path class="rbt-prop-f rbt-gear rbt-o-gear" fill-rule="evenodd" d="{gear(38,62,14,20)}M44.5 62a6.5 6.5 0 1 0-13 0a6.5 6.5 0 1 0 13 0Z"/><rect class="rbt-screen" x="190" y="38" width="44" height="42" rx="10"/><g><rect class="rbt-c rbt-glow" style="transform-origin:197px 49px" x="197" y="46.5" width="22" height="5" rx="2.5"/><rect class="rbt-c rbt-c2 rbt-accent" style="transform-origin:202px 59px" x="202" y="56.5" width="24" height="5" rx="2.5"/><rect class="rbt-c rbt-c3 rbt-glow" style="transform-origin:197px 69px" x="197" y="66.5" width="17" height="5" rx="2.5"/></g><rect fill="#A9B5DA" x="80" y="170" width="80" height="40" rx="7"/><circle class="rbt-light" cx="120" cy="189" r="6"/><rect fill="#8794C2" x="72" y="207" width="96" height="8" rx="4"/></g>'''}
USE={'attendre':('open','smile'),'dormir':('closed','o'),'interpeller':('open','open'),'travailler':('open','flat')}
# --- Actions ajoutées -------------------------------------------------------
STATES.update({'saluer':'Robot qui salue','feter':'Robot qui fait la fête','reflechir':'Robot qui réfléchit','ecouter':'Robot qui écoute','parler':'Robot qui parle','chercher':'Robot qui cherche','danser':'Robot qui danse','pause-cafe':'Robot en pause café','aimer':'Robot amoureux','erreur':'Robot en erreur'})
LABELS={'feter':'Fêter','reflechir':'Réfléchir','ecouter':'Écouter','pause-cafe':'Pause café'}
BLINK='@keyframes rbt-blink{0%,91%,to{transform:none}95%{transform:scaleY(.08)}}'
BREATHE='@keyframes rbt-breathe{50%{transform:scale(1.015,.98)}}'
SWAY='@keyframes rbt-sway{0%,to{transform:rotate(-4deg)}50%{transform:rotate(5deg)}}'
RISE='@keyframes rbt-rise{0%{transform:translate(0,14px) scale(.3);opacity:0}20%,65%{opacity:1}to{transform:translate(5px,-34px) scale(1.15) rotate(12deg);opacity:0}}'
S['saluer']=f'''
@ .rbt-e-happy,@ .rbt-m-smile,@ .rbt-pr-hello{{opacity:1}}
@ .rbt-p-head{{transform:rotate(6deg)}}
@ .rbt-p-ar{{transform:translate(3px,-2px) rotate(-104deg)}}
@ .rbt-p-al{{transform:rotate(-6deg)}}
@ .rbt-a-torso{{animation:rbt-breathe 2.4s ease-in-out infinite}}
@ .rbt-a-head{{animation:rbt-hello-head 2.4s ease-in-out infinite}}
@ .rbt-a-ant{{animation:rbt-sway 2.4s ease-in-out infinite}}
@ .rbt-a-ar{{animation:rbt-hello 2.4s ease-in-out infinite}}
@ .rbt-hi{{animation:rbt-hi 2.4s ease-out infinite}}
{BREATHE}
@keyframes rbt-hello-head{{0%,to{{transform:none}}35%{{transform:rotate(-5deg)}}}}
{SWAY}
@keyframes rbt-hello{{0%,64%,to{{transform:none}}10%,34%,56%{{transform:rotate(22deg)}}22%,45%{{transform:rotate(-8deg)}}}}
@keyframes rbt-hi{{0%,70%,to{{opacity:0}}15%,55%{{opacity:1}}}}
'''
S['feter']='''
@ .rbt-e-happy,@ .rbt-m-grin,@ .rbt-pr-party{opacity:1}
@ .rbt-p-ar{transform:translate(5px,-3px) rotate(-114deg)}
@ .rbt-p-al{transform:translate(-5px,-3px) rotate(114deg)}
@ .rbt-a-hop{animation:rbt-jump .8s ease-in-out infinite}
@ .rbt-shadow{animation:rbt-jump-shadow .8s ease-in-out infinite}
@ .rbt-a-torso{animation:rbt-jump-squash .8s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-party-head 1.6s ease-in-out infinite}
@ .rbt-a-ar{animation:rbt-cheer-r .4s ease-in-out infinite alternate}
@ .rbt-a-al{animation:rbt-cheer-l .4s ease-in-out infinite alternate}
@ .rbt-cf{animation:rbt-confetti 2.4s linear infinite both}
@keyframes rbt-jump{0%,to{transform:none}50%{transform:translateY(-14px)}}
@keyframes rbt-jump-shadow{0%,to{transform:none}50%{transform:scale(.74)}}
@keyframes rbt-jump-squash{0%,to{transform:scale(1.05,.93)}50%{transform:scale(.98,1.03)}}
@keyframes rbt-party-head{0%,to{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
@keyframes rbt-cheer-r{from{transform:rotate(-8deg)}to{transform:rotate(12deg)}}
@keyframes rbt-cheer-l{from{transform:rotate(8deg)}to{transform:rotate(-12deg)}}
@keyframes rbt-confetti{0%{transform:translateY(-8px);opacity:0}8%,82%{opacity:1}to{transform:translate(8px,205px) rotate(560deg);opacity:0}}
'''
S['reflechir']=f'''
@ .rbt-e-open,@ .rbt-m-side,@ .rbt-pr-think{{opacity:1}}
@ .rbt-p-head{{transform:rotate(-6deg)}}
@ .rbt-p-eyes{{transform:translate(6px,-5px)}}
@ .rbt-p-ar{{transform:rotate(160deg) scale(.76)}}
@ .rbt-p-al{{transform:rotate(-80deg)}}
@ .rbt-a-torso{{animation:rbt-breathe 3.6s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 3.6s linear infinite}}
@ .rbt-a-ant{{animation:rbt-sway 3.6s ease-in-out infinite}}
@ .rbt-a-ar{{animation:rbt-chin 1.2s ease-in-out infinite}}
@ .rbt-a-fl{{animation:rbt-tap-slow 1.2s ease-in-out infinite}}
@ .rbt-a-cloud{{animation:rbt-float 3.6s ease-in-out infinite}}
@ .rbt-d{{animation:rbt-dot 1.2s ease-in-out infinite both}}
@ .rbt-d2{{animation-delay:-1s}}@ .rbt-d3{{animation-delay:-.8s}}
{BREATHE}
{BLINK}
{SWAY}
@keyframes rbt-chin{{0%,60%,to{{transform:none}}30%{{transform:rotate(-7deg)}}}}
@keyframes rbt-tap-slow{{0%,50%,to{{transform:none}}25%{{transform:rotate(-14deg)}}}}
@keyframes rbt-float{{0%,to{{transform:none}}50%{{transform:translateY(-4px)}}}}
@keyframes rbt-dot{{0%,60%,to{{opacity:.3}}30%{{opacity:1}}}}
'''
S['ecouter']=f'''
@ .rbt-e-open,@ .rbt-m-smile,@ .rbt-pr-listen{{opacity:1}}
@ .rbt-p-torso{{transform:rotate(3deg)}}
@ .rbt-p-head{{transform:rotate(11deg)}}
@ .rbt-p-eyes{{transform:translateX(7px)}}
@ .rbt-p-ar{{transform:translate(5px,-5px) rotate(-110deg)}}
@ .rbt-p-al{{transform:rotate(-10deg)}}
@ .rbt-a-head{{animation:rbt-hear 1.8s ease-in-out infinite}}
@ .rbt-a-ar{{animation:rbt-hear-arm 1.8s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 3.6s linear infinite}}
@ .rbt-a-ant{{animation:rbt-sway 1.8s ease-in-out infinite}}
@ .rbt-led{{animation:rbt-rec 1.8s ease-in-out infinite}}
@ .rbt-s{{animation:rbt-incoming 1.8s linear infinite both}}
@ .rbt-s2{{animation-delay:-1.2s}}@ .rbt-s3{{animation-delay:-.6s}}
@keyframes rbt-hear{{0%,to{{transform:none}}50%{{transform:rotate(3deg)}}}}
@keyframes rbt-hear-arm{{0%,to{{transform:none}}50%{{transform:rotate(5deg)}}}}
{BLINK}
{SWAY}
@keyframes rbt-rec{{0%,to{{opacity:1}}50%{{opacity:.35}}}}
@keyframes rbt-incoming{{0%{{transform:translateX(9px) scale(1.1);opacity:0}}30%{{opacity:1}}75%{{opacity:1}}to{{transform:none;opacity:0}}}}
'''
S['parler']=f'''
@ .rbt-e-open,@ .rbt-m-voice,@ .rbt-pr-talk{{opacity:1}}
@ .rbt-p-eyes{{transform:translateY(-4px) scaleY(.9)}}
@ .rbt-p-ar{{transform:rotate(-66deg)}}
@ .rbt-p-al{{transform:rotate(28deg)}}
@ .rbt-a-torso{{animation:rbt-breathe 1.2s ease-in-out infinite}}
@ .rbt-a-head{{animation:rbt-chat 2.4s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 3.2s linear infinite}}
@ .rbt-a-ar{{animation:rbt-gest-r 1.2s ease-in-out infinite}}
@ .rbt-a-al{{animation:rbt-gest-l 2.4s ease-in-out infinite}}
@ .rbt-v{{animation:rbt-voice .5s ease-in-out infinite alternate}}
@ .rbt-v2{{animation-duration:.34s}}@ .rbt-v3{{animation-duration:.42s;animation-delay:-.2s}}@ .rbt-v4{{animation-duration:.3s;animation-delay:-.1s}}
@ .rbt-t{{animation:rbt-text 2.4s ease-out infinite both}}
@ .rbt-t2{{animation-name:rbt-text2}}
{BREATHE}
{BLINK}
@keyframes rbt-chat{{0%,to{{transform:rotate(-3deg)}}30%{{transform:rotate(3deg)}}60%{{transform:rotate(-1deg)}}80%{{transform:rotate(3deg)}}}}
@keyframes rbt-gest-r{{0%,to{{transform:rotate(-8deg)}}50%{{transform:rotate(18deg)}}}}
@keyframes rbt-gest-l{{0%,to{{transform:rotate(-14deg)}}50%{{transform:rotate(16deg)}}}}
@keyframes rbt-voice{{from{{transform:scaleY(.35)}}to{{transform:scaleY(1.15)}}}}
@keyframes rbt-text{{0%{{transform:scaleX(0)}}35%,92%{{transform:scaleX(1);opacity:1}}to{{transform:scaleX(1);opacity:0}}}}
@keyframes rbt-text2{{0%,35%{{transform:scaleX(0)}}65%,92%{{transform:scaleX(1);opacity:1}}to{{transform:scaleX(1);opacity:0}}}}
'''
S['chercher']=f'''
@ .rbt-e-open,@ .rbt-m-side,@ .rbt-pr-lens{{opacity:1}}
@ .rbt-p-ar{{transform:rotate(-136deg) scale(.86)}}
@ .rbt-p-al{{transform:rotate(12deg)}}
@ .rbt-a-torso{{animation:rbt-scan 5s ease-in-out infinite}}
@ .rbt-a-look{{animation:rbt-scan-look 5s ease-in-out infinite}}
@ .rbt-lens-eye{{animation:rbt-scan-lens 5s ease-in-out infinite}}
@ .rbt-a-ant{{animation:rbt-sway 1.6s ease-in-out infinite}}
@ .rbt-a-al{{animation:rbt-scan-arm 5s ease-in-out infinite}}
@keyframes rbt-scan{{0%,to{{transform:none}}20%,38%{{transform:rotate(-7deg)}}58%,80%{{transform:rotate(8deg)}}}}
@keyframes rbt-scan-look{{0%,to{{transform:none}}18%,38%{{transform:translateX(-7px)}}56%,80%{{transform:translateX(5px)}}}}
@keyframes rbt-scan-lens{{0%,to{{transform:none}}18%,38%{{transform:translateX(-6px)}}46%,49%{{transform:scaleY(1)}}56%,80%{{transform:translateX(6px)}}}}
@keyframes rbt-scan-arm{{0%,to{{transform:none}}30%{{transform:rotate(12deg)}}70%{{transform:rotate(-14deg)}}}}
{SWAY}
'''
S['danser']='''
@ .rbt-e-happy,@ .rbt-m-smile,@ .rbt-pr-music{opacity:1}
@ .rbt-p-ar{transform:rotate(-62deg)}
@ .rbt-p-al{transform:rotate(62deg)}
@ .rbt-a-hop{animation:rbt-groove .5s ease-in-out infinite}
@ .rbt-a-torso{animation:rbt-swing 1s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-swing-head 1s ease-in-out infinite}
@ .rbt-a-ant{animation:rbt-swing-ant 1s ease-in-out infinite}
@ .rbt-a-ar,@ .rbt-a-al{animation:rbt-swing-arm 1s ease-in-out infinite}
@ .rbt-a-fl{animation:rbt-step 1s ease-in-out infinite}
@ .rbt-a-fr{animation:rbt-step 1s -.5s ease-in-out infinite}
@ .rbt-r{animation:rbt-rise 2s linear infinite both}
@ .rbt-r2{animation-delay:-1s}@ .rbt-r3{animation-delay:-1.5s}
@keyframes rbt-groove{0%,to{transform:none}50%{transform:translateY(-5px)}}
@keyframes rbt-swing{0%,to{transform:translateX(-6px) rotate(-7deg)}50%{transform:translateX(6px) rotate(7deg)}}
@keyframes rbt-swing-head{0%,to{transform:rotate(12deg)}50%{transform:rotate(-12deg)}}
@keyframes rbt-swing-ant{0%,to{transform:rotate(-14deg)}50%{transform:rotate(14deg)}}
@keyframes rbt-swing-arm{0%,to{transform:rotate(-34deg)}50%{transform:rotate(34deg)}}
@keyframes rbt-step{0%,50%,to{transform:none}25%{transform:translateY(-6px) rotate(-8deg)}}
'''+RISE+'\n'
S['pause-cafe']=f'''
@ .rbt-e-open,@ .rbt-m-smile,@ .rbt-pr-mug{{opacity:1}}
@ .rbt-p-ar{{transform:rotate(68deg) scale(.8)}}
@ .rbt-p-al{{transform:rotate(-8deg)}}
@ .rbt-a-torso{{animation:rbt-breathe 2.5s ease-in-out infinite}}
@ .rbt-a-head{{animation:rbt-sip-head 5s ease-in-out infinite}}
@ .rbt-a-ar{{animation:rbt-sip 5s ease-in-out infinite}}
@ .rbt-mug{{animation:rbt-sip-mug 5s ease-in-out infinite}}
@ .rbt-e-open{{animation:rbt-sip-open 5s linear infinite}}
@ .rbt-e-happy{{animation:rbt-sip-happy 5s linear infinite}}
@ .rbt-steam{{animation:rbt-steam 5s ease-in-out infinite}}
@ .rbt-a-ant{{animation:rbt-sway 5s ease-in-out infinite}}
{BREATHE}
{SWAY}
@keyframes rbt-sip-head{{0%,34%,78%,to{{transform:none}}46%,66%{{transform:translateY(4px) rotate(4deg)}}}}
@keyframes rbt-sip{{0%,34%,78%,to{{transform:none}}46%,66%{{transform:rotate(85deg)}}}}
@keyframes rbt-sip-mug{{0%,34%,78%,to{{transform:none}}46%,66%{{transform:rotate(-107deg)}}}}
@keyframes rbt-sip-open{{0%,40%,94%,to{{opacity:1}}42%,92%{{opacity:0}}}}
@keyframes rbt-sip-happy{{0%,40%,94%,to{{opacity:0}}42%,92%{{opacity:1}}}}
@keyframes rbt-steam{{0%,30%,84%,to{{opacity:.9}}15%{{opacity:.45}}38%,78%{{opacity:0}}}}
'''
S['aimer']='''
@ .rbt-e-heart,@ .rbt-m-smile,@ .rbt-pr-love{opacity:1}
@ .rbt-p-ar{transform:rotate(100deg) scale(.8)}
@ .rbt-p-al{transform:rotate(-100deg) scale(.8)}
@ .rbt-a-torso{animation:rbt-swoon 2.4s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-swoon-head 2.4s ease-in-out infinite}
@ .rbt-a-ant{animation:rbt-swoon-head 2.4s ease-in-out infinite reverse}
@ .rbt-he{animation:rbt-beat .8s ease-in-out infinite}
@ .rbt-bulb{animation:rbt-beat .8s ease-in-out infinite}
@ .rbt-r{animation:rbt-rise 2.4s linear infinite both}
@ .rbt-r2{animation-delay:-1.2s}@ .rbt-r3{animation-delay:-1.8s}
@keyframes rbt-swoon{0%,to{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@keyframes rbt-swoon-head{0%,to{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
@keyframes rbt-beat{0%,55%,to{transform:none}25%{transform:scale(1.25)}}
'''+RISE+'\n'
S['erreur']='''
@ .rbt-e-x,@ .rbt-m-zig,@ .rbt-pr-error{opacity:1}
@ .rbt-p-head{transform:translateY(3px) rotate(-8deg)}
@ .rbt-p-ant{transform:rotate(-62deg)}
@ .rbt-p-ar{transform:rotate(22deg)}
@ .rbt-p-al{transform:rotate(-22deg)}
@ .rbt-a-head{animation:rbt-glitch 2s linear infinite}
@ .rbt-a-look{animation:rbt-flicker 2s steps(1) infinite}
@ .rbt-a-ar,@ .rbt-a-al{animation:rbt-dangle 2s ease-in-out infinite}
@ .rbt-bulb,@ .rbt-led{animation:rbt-alarm .5s steps(1) infinite}
@ .rbt-warn{animation:rbt-warn 1s ease-in-out infinite}
@ .rbt-sm{animation:rbt-smoke 2s ease-out infinite both}
@ .rbt-sm2{animation-delay:-.67s}@ .rbt-sm3{animation-delay:-1.33s}
@keyframes rbt-glitch{0%,24%,60%,to{transform:none}4%,12%,20%{transform:translateX(-3px) rotate(-2deg)}8%,16%{transform:translateX(3px) rotate(2deg)}64%{transform:translateX(3px)}68%{transform:translateX(-3px)}}
@keyframes rbt-flicker{0%,14%,to{opacity:1}8%,62%{opacity:.25}66%{opacity:1}}
@keyframes rbt-dangle{0%,to{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
@keyframes rbt-alarm{0%,to{opacity:1}50%{opacity:.25}}
@keyframes rbt-warn{0%,to{transform:none}50%{transform:scale(1.12)}}
@keyframes rbt-smoke{0%{transform:scale(.3);opacity:0}25%{opacity:.75}to{transform:translate(10px,-40px) scale(1.5);opacity:0}}
'''
HEART='M0 10C-15 0 -10 -10 -5 -10C-2 -10 0 -8 0 -6C0 -8 2 -10 5 -10C10 -10 15 0 0 10Z'
EYES.update({'happy':'<path class="rbt-sw rbt-e-happy rbt-l rbt-l-glow" stroke-width="5.5" d="M91 98q9 -14 18 0M131 98q9 -14 18 0"/>',
'heart':f'<g class="rbt-sw rbt-e-heart rbt-accent"><g transform="translate(99 93)"><path class="rbt-he" d="{HEART}"/></g><g transform="translate(141 93)"><path class="rbt-he" d="{HEART}"/></g></g>',
'x':'<path class="rbt-sw rbt-e-x rbt-l rbt-l-glow" stroke-width="5" d="M93 86l14 14M107 86l-14 14M133 86l14 14M147 86l-14 14"/>'})
M.update({'grin':'<path class="rbt-sw rbt-m-grin rbt-accent" d="M109 104h22a11 11 0 0 1-22 0z"/>',
'side':'<path class="rbt-sw rbt-m-side rbt-l rbt-l-glow" stroke-width="3.5" d="M114 111q6 1 11 -3"/>',
'zig':'<path class="rbt-sw rbt-m-zig rbt-l rbt-l-glow" stroke-width="3" d="M108 112l5 -4l5 4l5 -4l5 4l4 -4"/>',
'voice':'<g class="rbt-sw rbt-m-voice rbt-glow">'+''.join(f'<rect class="rbt-v rbt-v{i%4+1}" style="transform-origin:120px 109px" x="{105.5+i*6}" y="{109-h/2}" width="4" height="{h}" rx="2"/>' for i,h in enumerate((7,12,15,11,7)))+'</g>'})
NOTE='<path class="rbt-l rbt-l-prop" stroke-width="3" d="M-4 7V-9L9 -12V4"/><circle class="rbt-prop-f" cx="-7.5" cy="7.5" r="4.5"/><circle class="rbt-prop-f" cx="5.5" cy="4.5" r="4.5"/>'
def rising(kind,inner):
    pts=((26,72,1),(214,64,.9),(44,34,.7),(202,112,.75))
    return f'<g class="rbt-sw rbt-pr-{kind}">'+''.join(f'<g transform="translate({x} {y}) scale({k})"><g class="rbt-r rbt-r{i+1}">{inner}</g></g>' for i,(x,y,k) in enumerate(pts))+'</g>'
CONF=((14,40,'accent',0),(34,120,'glow',-.9),(52,14,'prop-f',-1.6),(24,170,'shell',-2.1),(188,20,'glow',-.4),(206,90,'accent',-1.3),(222,150,'prop-f',-1.9),(226,46,'shell',-.7),(74,8,'shell',-1.1),(166,8,'accent',-2.2))
P.update({'saluer':'<g class="rbt-sw rbt-pr-hello"><path class="rbt-hi rbt-l rbt-l-prop" stroke-width="4" d="M203 104q7 7 8 17M213 95q11 10 12 25"/></g>',
'feter':'<g class="rbt-sw rbt-pr-party">'+''.join(f'<g transform="translate({x} 0)"><rect class="rbt-cf rbt-{c}" style="animation-delay:{d}s" transform="translate(0 {y}) rotate({y*3%180})" x="-4" y="-2.5" width="8" height="5" rx="1.5"/></g>' for x,y,c,d in CONF)+'</g>',
'reflechir':'<g class="rbt-sw rbt-pr-think"><g class="rbt-a-cloud"><circle class="rbt-prop-f" cx="181" cy="55" r="3.5"/><circle class="rbt-prop-f" cx="188" cy="44" r="5.5"/><rect class="rbt-prop-f" x="180" y="2" width="54" height="34" rx="17"/><circle class="rbt-d rbt-light" cx="194" cy="19" r="4"/><circle class="rbt-d rbt-d2 rbt-light" cx="207" cy="19" r="4"/><circle class="rbt-d rbt-d3 rbt-light" cx="220" cy="19" r="4"/></g></g>',
'ecouter':'<g class="rbt-sw rbt-pr-listen rbt-l rbt-l-prop" stroke-width="4">'+''.join(f'<path class="rbt-s rbt-s{i+1}" style="transform-origin:206px 84px" d="M{206+i*8} {74-i*3}q-7 {10+i*3} 0 {20+i*6}"/>' for i in range(3))+'</g>',
'parler':'<g class="rbt-sw rbt-pr-talk"><path class="rbt-prop-f" d="M196 14h26a12 12 0 0 1 12 12v18a12 12 0 0 1-12 12h-20l-13 10v-13a12 12 0 0 1-5-9V26a12 12 0 0 1 12-12z"/><rect class="rbt-t rbt-light" style="transform-origin:194px 29px" x="194" y="26.5" width="30" height="5" rx="2.5"/><rect class="rbt-t rbt-t2 rbt-light" style="transform-origin:194px 41px" x="194" y="38.5" width="20" height="5" rx="2.5"/></g>',
'danser':rising('music',NOTE),'aimer':rising('love',f'<path class="rbt-accent" d="{HEART}"/>'),
'erreur':'<g class="rbt-sw rbt-pr-error"><g fill="#8E97B3">'+''.join(f'<g transform="translate({x} {y})"><circle class="rbt-sm rbt-sm{i+1}" r="8" opacity=".6"/></g>' for i,(x,y) in enumerate(((112,44),(122,40),(116,34))))+'</g><g class="rbt-warn" style="transform-origin:206px 40px"><path class="rbt-accent rbt-l-accent" stroke-width="8" stroke-linejoin="round" d="M206 22l19 32h-38z"/><path class="rbt-light" d="M202.5 28h7l-1.4 15h-4.2z"/><circle class="rbt-light" cx="206" cy="49.5" r="3.4"/></g></g>'})
# Objets tenus dans la main droite (main au repos : 174,184), redressés selon l'angle du bras.
HELD={'chercher':'<g class="rbt-sw rbt-pr-lens"><g transform="rotate(136 174 184)"><path class="rbt-l" stroke="#8794C2" stroke-width="8" d="M174 184L164 173"/><circle class="rbt-screen" cx="147" cy="155" r="23" stroke="#A9B5DA" stroke-width="6"/><rect class="rbt-lens-eye rbt-glow" x="138" y="138" width="18" height="32" rx="9"/><path class="rbt-l" stroke="#fff" stroke-opacity=".5" stroke-width="3" d="M132 148q3 -8 10 -10"/></g></g>',
'pause-cafe':'<g class="rbt-sw rbt-pr-mug"><g class="rbt-mug" style="transform-origin:174px 184px"><g transform="rotate(-68 174 184)"><path class="rbt-steam rbt-l rbt-l-prop" stroke-width="3.5" d="M157 158q-5 -6 0 -12t0 -12M169 158q-5 -6 0 -12t0 -12"/><path class="rbt-l" stroke="#5B6A97" stroke-width="5" d="M176 171q10 0 8 9q-2 7 -9 7"/><path class="rbt-prop-f" d="M149 164h28v22a8 8 0 0 1-8 8h-12a8 8 0 0 1-8-8z"/><path class="rbt-light" d="M149 173h28v7h-28z"/></g></g></g>'}
USE.update({'saluer':('happy','smile'),'feter':('happy','grin'),'reflechir':('open','side'),'ecouter':('open','smile'),'parler':('open','voice'),'chercher':('open','side'),'danser':('happy','smile'),'pause-cafe':(('open','happy'),'smile'),'aimer':('heart','smile'),'erreur':('x','zig')})
# --- Émotions et activités --------------------------------------------------
STATES.update({'triste':'Robot triste','colere':'Robot en colère','surpris':'Robot surpris','valider':'Robot qui valide','refuser':'Robot qui refuse','lire':'Robot qui lit','jouer':'Robot qui joue','recharger':'Robot qui se recharge','courir':'Robot qui court','mediter':'Robot qui médite'})
LABELS.update({'colere':'Colère','mediter':'Méditer'})
S['triste']=f'''
@ .rbt-e-sad,@ .rbt-m-frown,@ .rbt-pr-rain{{opacity:1}}
@ .rbt-p-head{{transform:translateY(5px) rotate(-7deg)}}
@ .rbt-p-ant{{transform:rotate(-48deg)}}
@ .rbt-p-ar{{transform:rotate(20deg)}}
@ .rbt-p-al{{transform:rotate(-20deg)}}
@ .rbt-bulb{{opacity:.55}}
@ .rbt-a-torso{{animation:rbt-sigh 4s ease-in-out infinite}}
@ .rbt-a-head{{animation:rbt-sad-head 4s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 4s linear infinite}}
@ .rbt-tear{{animation:rbt-tear 2s ease-in infinite both}}
@ .rbt-drop{{animation:rbt-drop 1.2s linear infinite both}}
@ .rbt-drop2{{animation-delay:-.4s}}@ .rbt-drop3{{animation-delay:-.8s}}
{BLINK}
@keyframes rbt-sigh{{0%,50%,to{{transform:none}}20%{{transform:scale(1.02,1.03)}}38%{{transform:scale(1.02,.95)}}}}
@keyframes rbt-sad-head{{0%,to{{transform:none}}50%{{transform:translateY(2px) rotate(-3deg)}}}}
@keyframes rbt-tear{{0%{{transform:scale(.2);opacity:0}}25%{{transform:none;opacity:1}}85%{{opacity:1}}to{{transform:translateY(30px);opacity:0}}}}
@keyframes rbt-drop{{0%{{transform:none;opacity:0}}20%,70%{{opacity:1}}to{{transform:translateY(26px);opacity:0}}}}
'''
S['colere']='''
@ .rbt-e-angry,@ .rbt-m-frown,@ .rbt-pr-steam{opacity:1}
@ .rbt-p-head{transform:translateY(3px)}
@ .rbt-p-ar{transform:rotate(-24deg)}
@ .rbt-p-al{transform:rotate(24deg)}
@ .rbt-a-torso{animation:rbt-fume 1.2s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-shake .16s linear infinite alternate}
@ .rbt-a-ar{animation:rbt-fist-r .3s ease-in-out infinite alternate}
@ .rbt-a-al{animation:rbt-fist-l .3s ease-in-out infinite alternate}
@ .rbt-a-fl{animation:rbt-stomp .6s ease-in infinite}
@ .rbt-a-fr{animation:rbt-stomp .6s -.3s ease-in infinite}
@ .rbt-bulb{animation:rbt-rage .6s ease-in-out infinite}
@ .rbt-pl{animation:rbt-puff-l 1.2s ease-out infinite both}
@ .rbt-pr{animation:rbt-puff-r 1.2s ease-out infinite both}
@ .rbt-pb{animation-delay:-.6s}
@keyframes rbt-fume{0%,to{transform:none}50%{transform:scale(1.04,1.03)}}
@keyframes rbt-shake{from{transform:translateX(-1.5px) rotate(-1deg)}to{transform:translateX(1.5px) rotate(1deg)}}
@keyframes rbt-fist-r{from{transform:rotate(-5deg)}to{transform:rotate(9deg)}}
@keyframes rbt-fist-l{from{transform:rotate(5deg)}to{transform:rotate(-9deg)}}
@keyframes rbt-stomp{0%,55%,to{transform:none}30%{transform:translateY(-8px)}}
@keyframes rbt-rage{0%,to{transform:none}50%{transform:scale(1.35)}}
@keyframes rbt-puff-l{0%{transform:scale(.3);opacity:0}20%{opacity:.9}to{transform:translate(-26px,-20px) scale(1.3);opacity:0}}
@keyframes rbt-puff-r{0%{transform:scale(.3);opacity:0}20%{opacity:.9}to{transform:translate(26px,-20px) scale(1.3);opacity:0}}
'''
S['surpris']='''
@ .rbt-e-open,@ .rbt-m-wow,@ .rbt-pr-shock{opacity:1}
@ .rbt-p-eyes{transform:translateY(-3px) scale(1.2)}
@ .rbt-p-ar{transform:rotate(-78deg)}
@ .rbt-p-al{transform:rotate(78deg)}
@ .rbt-a-hop{animation:rbt-startle 2.4s ease-out infinite}
@ .rbt-shadow{animation:rbt-startle-shadow 2.4s ease-out infinite}
@ .rbt-a-torso{animation:rbt-startle-body 2.4s ease-out infinite}
@ .rbt-a-ar{animation:rbt-startle-r 2.4s ease-out infinite}
@ .rbt-a-al{animation:rbt-startle-l 2.4s ease-out infinite}
@ .rbt-a-ant{animation:rbt-boing 2.4s ease-out infinite}
@ .rbt-a-mouth{animation:rbt-gasp 2.4s ease-out infinite}
@ .rbt-a-blink{animation:rbt-double-blink 2.4s linear infinite}
@ .rbt-pr-shock path{animation:rbt-burst 2.4s ease-out infinite}
@keyframes rbt-startle{0%,18%,to{transform:none}8%{transform:translateY(-14px)}}
@keyframes rbt-startle-shadow{0%,18%,to{transform:none}8%{transform:scale(.75)}}
@keyframes rbt-startle-body{0%,30%,to{transform:none}8%{transform:scale(.95,1.06)}20%{transform:scale(1.05,.94)}}
@keyframes rbt-startle-r{0%,to{transform:rotate(34deg)}8%,70%{transform:rotate(-12deg)}}
@keyframes rbt-startle-l{0%,to{transform:rotate(-34deg)}8%,70%{transform:rotate(12deg)}}
@keyframes rbt-boing{0%,45%,to{transform:none}8%{transform:rotate(-20deg)}16%{transform:rotate(16deg)}24%{transform:rotate(-10deg)}33%{transform:rotate(6deg)}}
@keyframes rbt-gasp{0%,to{transform:scale(.5)}8%,70%{transform:scale(1.1)}}
@keyframes rbt-double-blink{0%,50%,58%,66%,to{transform:none}54%,62%{transform:scaleY(.08)}}
@keyframes rbt-burst{0%,to{opacity:0}8%,60%{opacity:1}85%{opacity:0}}
'''
S['valider']=f'''
@ .rbt-e-wink,@ .rbt-m-smile,@ .rbt-pr-ok{{opacity:1}}
@ .rbt-p-head{{transform:rotate(5deg)}}
@ .rbt-p-ar{{transform:rotate(-66deg)}}
@ .rbt-p-al{{transform:rotate(-6deg)}}
@ .rbt-a-torso{{animation:rbt-breathe 2.4s ease-in-out infinite}}
@ .rbt-a-head{{animation:rbt-yes 2.4s ease-in-out infinite}}
@ .rbt-a-ar{{animation:rbt-thumb 2.4s ease-in-out infinite}}
@ .rbt-a-ant{{animation:rbt-sway 2.4s ease-in-out infinite}}
@ .rbt-badge{{animation:rbt-stamp 2.4s ease-out infinite}}
@ .rbt-check{{animation:rbt-draw 2.4s ease-out infinite}}
{BREATHE}
{SWAY}
@keyframes rbt-yes{{0%,40%,to{{transform:none}}10%,28%{{transform:translateY(5px)}}19%{{transform:translateY(-1px)}}}}
@keyframes rbt-thumb{{0%,45%,to{{transform:none}}15%{{transform:rotate(-16deg)}}28%{{transform:rotate(5deg)}}}}
@keyframes rbt-stamp{{0%{{transform:scale(0)}}14%{{transform:scale(1.18)}}22%,94%{{transform:scale(1)}}to{{transform:scale(0)}}}}
@keyframes rbt-draw{{0%,14%{{stroke-dashoffset:1;opacity:0}}16%{{opacity:1}}34%,to{{stroke-dashoffset:0;opacity:1}}}}
'''
S['refuser']='''
@ .rbt-e-open,@ .rbt-m-frown,@ .rbt-pr-no{opacity:1}
@ .rbt-p-eyes{transform:scaleY(.72)}
@ .rbt-p-ar{transform:rotate(91deg)}
@ .rbt-p-al{transform:rotate(-78deg)}
@ .rbt-a-head{animation:rbt-no-head 2.4s ease-in-out infinite}
@ .rbt-a-look,@ .rbt-a-mouth{animation:rbt-no 2.4s ease-in-out infinite}
@ .rbt-a-ant{animation:rbt-no-ant 2.4s ease-in-out infinite}
@ .rbt-a-fr{animation:rbt-impatient .6s ease-in-out infinite}
@ .rbt-badge{animation:rbt-stamp 2.4s ease-out infinite}
@keyframes rbt-no-head{0%,60%,to{transform:none}10%,34%{transform:rotate(-2.5deg)}22%,46%{transform:rotate(2.5deg)}}
@keyframes rbt-no{0%,60%,to{transform:none}10%,34%{transform:translateX(-11px)}22%,46%{transform:translateX(11px)}}
@keyframes rbt-no-ant{0%,68%,to{transform:none}10%,34%{transform:rotate(9deg)}22%,46%{transform:rotate(-9deg)}}
@keyframes rbt-impatient{0%,60%,to{transform:none}30%{transform:rotate(14deg)}}
@keyframes rbt-stamp{0%{transform:scale(0)}14%{transform:scale(1.18)}22%,94%{transform:scale(1)}to{transform:scale(0)}}
'''
S['lire']=f'''
@ .rbt-e-open,@ .rbt-m-read,@ .rbt-pr-book{{opacity:1}}
@ .rbt-p-head{{transform:translateY(3px)}}
@ .rbt-p-eyes{{transform:translateY(5px) scaleY(.75)}}
@ .rbt-p-ar{{transform:rotate(18deg) scale(.84)}}
@ .rbt-p-al{{transform:rotate(-18deg) scale(.84)}}
@ .rbt-a-head{{animation:rbt-read-head 6s ease-in-out infinite}}
@ .rbt-a-look{{animation:rbt-read-lines 6s linear infinite}}
@ .rbt-a-ant{{animation:rbt-sway 3s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 6s linear infinite}}
@ .rbt-page{{animation:rbt-page 6s ease-in-out infinite}}
@ .rbt-a-book{{animation:rbt-book 3s ease-in-out infinite}}
{SWAY}
{BLINK}
@keyframes rbt-read-head{{0%,to{{transform:rotate(-2.5deg)}}50%{{transform:rotate(2.5deg)}}}}
@keyframes rbt-read-lines{{0%,28%,56%,84%{{transform:translateX(-5px)}}24%,52%,80%{{transform:translateX(5px)}}to{{transform:translateX(-5px)}}}}
@keyframes rbt-page{{0%,82%{{transform:scaleX(1)}}94%,to{{transform:scaleX(-1)}}}}
@keyframes rbt-book{{0%,to{{transform:none}}50%{{transform:translateY(-1.5px)}}}}
'''
S['jouer']='''
@ .rbt-e-open,@ .rbt-m-grin,@ .rbt-pr-game{opacity:1}
@ .rbt-p-eyes{transform:translateY(3px)}
@ .rbt-p-ar{transform:rotate(22deg) scale(.8)}
@ .rbt-p-al{transform:rotate(-22deg) scale(.8)}
@ .rbt-a-torso{animation:rbt-play 1.6s ease-in-out infinite}
@ .rbt-a-pad{animation:rbt-play 1.6s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-play-head 1.6s ease-in-out infinite}
@ .rbt-a-look{animation:rbt-play-look 1.6s steps(1) infinite}
@ .rbt-a-blink{animation:rbt-blink 3.2s linear infinite}
@ .rbt-a-ar{animation:rbt-mash .2s ease-in-out infinite alternate}
@ .rbt-a-al{animation:rbt-mash .26s ease-in-out infinite alternate-reverse}
@ .rbt-btn{animation:rbt-press .4s steps(1) infinite}
@ .rbt-btn2{animation-delay:-.2s}
@ .rbt-r{animation:rbt-rise 1.6s linear infinite both}
@ .rbt-r2{animation-delay:-.8s}@ .rbt-r3{animation-delay:-1.2s}
@keyframes rbt-play{0%,to{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
@keyframes rbt-play-head{0%,to{transform:rotate(-3deg)}50%{transform:rotate(5deg)}}
@keyframes rbt-play-look{0%,to{transform:translateX(-5px)}25%{transform:translate(4px,-3px)}50%{transform:translateX(6px)}75%{transform:translate(-2px,2px)}}
@keyframes rbt-mash{from{transform:rotate(-4deg)}to{transform:rotate(5deg)}}
@keyframes rbt-press{0%,to{opacity:1}50%{opacity:.35}}
'''+BLINK+'\n'+RISE+'\n'
S['recharger']='''
@ .rbt-e-closed,@ .rbt-m-smile,@ .rbt-pr-charge{opacity:1}
@ .rbt-p-torso{transform:translateY(11px)}
@ .rbt-p-head{transform:translateY(3px)}
@ .rbt-p-fl{transform:translateX(-9px)}@ .rbt-p-fr{transform:translateX(9px)}
@ .rbt-p-al{transform:rotate(-8deg)}@ .rbt-p-ar{transform:rotate(8deg)}
@ .rbt-a-head{animation:rbt-cosy 4s ease-in-out infinite}
@ .rbt-bulb,@ .rbt-led{animation:rbt-charge-led 1s ease-in-out infinite}
@ .rbt-flow{animation:rbt-flow 1s linear infinite}
@ .rbt-b{animation:rbt-bar1 4s steps(1) infinite}
@ .rbt-b2{animation-name:rbt-bar2}@ .rbt-b3{animation-name:rbt-bar3}@ .rbt-b4{animation-name:rbt-bar4}
@ .rbt-bolt{animation:rbt-bolt 1s ease-in-out infinite}
@keyframes rbt-cosy{0%,to{transform:rotate(-3deg)}50%{transform:translateY(2px) rotate(3deg)}}
@keyframes rbt-charge-led{0%,to{opacity:.35}50%{opacity:1}}
@keyframes rbt-flow{to{stroke-dashoffset:-24}}
@keyframes rbt-bar1{0%{opacity:0}12%,to{opacity:1}}
@keyframes rbt-bar2{0%{opacity:0}32%,to{opacity:1}}
@keyframes rbt-bar3{0%{opacity:0}52%,to{opacity:1}}
@keyframes rbt-bar4{0%{opacity:0}72%,to{opacity:1}}
@keyframes rbt-bolt{0%,to{transform:none}50%{transform:scale(1.18)}}
'''
S['courir']='''
@ .rbt-e-open,@ .rbt-m-open,@ .rbt-pr-speed{opacity:1}
@ .rbt-p-torso{transform:translateY(-9px) rotate(7deg)}
@ .rbt-p-eyes{transform:translateX(7px)}
@ .rbt-p-ant{transform:rotate(-30deg)}
@ .rbt-p-ar{transform:rotate(-20deg)}
@ .rbt-p-al{transform:rotate(20deg)}
@ .rbt-a-hop{animation:rbt-bound .3s ease-in-out infinite}
@ .rbt-shadow{animation:rbt-bound-shadow .3s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-run-head .6s ease-in-out infinite}
@ .rbt-a-ant{animation:rbt-run-ant .3s ease-in-out infinite}
@ .rbt-a-blink{animation:rbt-blink 3s linear infinite}
@ .rbt-a-ar,@ .rbt-a-al{animation:rbt-run-arm .6s ease-in-out infinite}
@ .rbt-a-ll,@ .rbt-a-fl{transform-origin:105px 184px;animation:rbt-run-leg .6s ease-in-out infinite}
@ .rbt-a-lr,@ .rbt-a-fr{transform-origin:135px 184px;animation:rbt-run-leg .6s -.3s ease-in-out infinite}
@ .rbt-sp{animation:rbt-speed .6s linear infinite both}
@ .rbt-sp2{animation-delay:-.2s}@ .rbt-sp3{animation-delay:-.4s}
@ .rbt-du{animation:rbt-dust .6s ease-out infinite both}
@ .rbt-du2{animation-delay:-.3s}
@keyframes rbt-bound{0%,to{transform:none}50%{transform:translateY(-7px)}}
@keyframes rbt-bound-shadow{0%,to{transform:none}50%{transform:scale(.85)}}
@keyframes rbt-run-head{0%,to{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}
@keyframes rbt-run-ant{0%,to{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes rbt-run-arm{0%,to{transform:rotate(-38deg)}50%{transform:rotate(38deg)}}
@keyframes rbt-run-leg{0%,to{transform:rotate(-34deg)}25%{transform:translateY(-3px)}50%{transform:rotate(34deg)}75%{transform:none}}
@keyframes rbt-speed{0%{transform:translateX(18px);opacity:0}30%{opacity:1}to{transform:translateX(-14px);opacity:0}}
@keyframes rbt-dust{0%{transform:scale(.4);opacity:.7}to{transform:translate(-26px,-8px) scale(1.4);opacity:0}}
'''+BLINK+'\n'
S['mediter']='''
@ .rbt-e-closed,@ .rbt-m-smile,@ .rbt-bk-aura{opacity:1}
@ .rbt-p-torso{transform:translateY(11px)}
@ .rbt-p-fl{transform:translate(9px,-4px)}@ .rbt-p-fr{transform:translate(-9px,-1px)}
@ .rbt-p-ar{transform:rotate(-26deg) scale(.88)}
@ .rbt-p-al{transform:rotate(26deg) scale(.88)}
@ .rbt-a-hop{animation:rbt-levitate 5s ease-in-out infinite}
@ .rbt-shadow{animation:rbt-levitate-shadow 5s ease-in-out infinite}
@ .rbt-a-torso{animation:rbt-zen 5s ease-in-out infinite}
@ .rbt-led,@ .rbt-bulb{animation:rbt-zen-led 5s ease-in-out infinite}
@ .rbt-au{animation:rbt-aura 5s linear infinite both}
@ .rbt-au2{animation-delay:-1.67s}@ .rbt-au3{animation-delay:-3.33s}
@keyframes rbt-levitate{0%,to{transform:translateY(-10px)}50%{transform:translateY(-20px)}}
@keyframes rbt-levitate-shadow{0%,to{transform:scale(.8)}50%{transform:scale(.6)}}
@keyframes rbt-zen{0%,to{transform:none}50%{transform:scale(1.02,1.025)}}
@keyframes rbt-zen-led{0%,to{opacity:.4}50%{opacity:1}}
@keyframes rbt-aura{0%{transform:scale(.55);opacity:0}30%{opacity:.75}to{transform:scale(1);opacity:0}}
'''
LID='<path class="rbt-screen" d="{}"/>'
PAIR='<rect x="92" y="83" width="16" height="21" rx="7"/><rect x="132" y="83" width="16" height="21" rx="7"/>'
EYES.update({'sad':f'<g class="rbt-sw rbt-e-sad rbt-glow">{PAIR}'+LID.format('M88 80H111V83L88 97ZM152 80H129V83L152 97Z')+'<path class="rbt-tear" style="transform-origin:97px 108px" fill="#BDE6FF" d="M97 104q6 8 0 11q-6 -3 0 -11z"/></g>',
'angry':f'<g class="rbt-sw rbt-e-angry rbt-glow">{PAIR}'+LID.format('M88 80H111V97L88 83ZM152 80H129V97L152 83Z')+'</g>',
'wink':'<g class="rbt-sw rbt-e-wink"><rect class="rbt-glow" x="93" y="82" width="14" height="22" rx="7"/><path class="rbt-l rbt-l-glow" stroke-width="5.5" d="M131 97q9 -13 18 0"/></g>'})
M.update({'frown':'<path class="rbt-sw rbt-m-frown rbt-l rbt-l-glow" stroke-width="3.5" d="M112 114q8 -7 16 0"/>',
'wow':'<ellipse class="rbt-sw rbt-m-wow rbt-accent" cx="120" cy="110" rx="6" ry="7"/>',
'read':'<g class="rbt-sw rbt-m-read rbt-l"><path class="rbt-l-glow" stroke-width="3" d="M116 114q4 3 8 0"/><path stroke="#FFF6E3" stroke-width="3" d="M116 98a16 15 0 1 0-32 0a16 15 0 1 0 32 0ZM156 98a16 15 0 1 0-32 0a16 15 0 1 0 32 0ZM116 97q4 -4 8 0"/></g>'})
def puffs(cls,x,y): return ''.join(f'<g transform="translate({x} {y})"><circle class="{cls}{e}" r="8" opacity=".6"/></g>' for e in ('',' rbt-pb'))
PLUS='<path class="rbt-prop-f" d="M-3 -9h6v6h6v6h-6v6h-6v-6h-6v-6h6z"/>'
P.update({'triste':'<g class="rbt-sw rbt-pr-rain"><path class="rbt-prop-f" d="M188 34a11 11 0 0 1 3-21a15 15 0 0 1 28 1a10 10 0 0 1 3 20z"/><g class="rbt-l rbt-l-prop" stroke-width="3.5">'+''.join(f'<path class="rbt-drop rbt-drop{i+1}" d="M{193+i*12} {42+i%2*4}v6"/>' for i in range(3))+'</g></g>',
'colere':'<g class="rbt-sw rbt-pr-steam" fill="#9AA3BF">'+puffs('rbt-pl',46,84)+puffs('rbt-pr',194,84)+'</g>',
'surpris':'<g class="rbt-sw rbt-pr-shock rbt-l rbt-l-accent" stroke-width="5"><path d="M46 58L34 48M64 36L56 22M38 82L23 79"/><path d="M194 58L206 48M176 36L184 22M202 82L217 79"/></g>',
'valider':'<g class="rbt-sw rbt-pr-ok"><g class="rbt-badge" style="transform-origin:208px 36px"><circle fill="#2FBF8A" cx="208" cy="36" r="20"/><path class="rbt-check rbt-l" stroke="#fff" stroke-width="6" pathLength="1" stroke-dasharray="1 1.2" d="M199 37l7 7l12 -14"/></g></g>',
'refuser':'<g class="rbt-sw rbt-pr-no"><g class="rbt-badge" style="transform-origin:208px 36px"><circle class="rbt-accent" cx="208" cy="36" r="20"/><path class="rbt-l" stroke="#fff" stroke-width="6" d="M200.5 28.5l15 15m0 -15l-15 15"/></g></g>',
'lire':'<g class="rbt-sw rbt-pr-book"><g class="rbt-a-book"><path class="rbt-light" d="M120 162q-16 -9 -36 -4v32h72v-32q-20 -5 -36 4z"/><path class="rbt-page" style="transform-origin:120px 170px" fill="#E9DCC0" d="M120 162q14 -13 32 -10v30h-32z"/><path class="rbt-accent" d="M120 168q-18 -9 -40 -4v34q22 -5 40 4q18 -9 40 -4v-34q-22 -5 -40 4z"/><path class="rbt-l" stroke="#1E2943" stroke-opacity=".25" stroke-width="3" d="M120 169v31"/><path class="rbt-l" stroke="#FFF6E3" stroke-width="3.5" d="M133 177q8 -3 15 -2M133 185q5 -2 10 -2"/></g></g>',
'jouer':'<g class="rbt-sw rbt-pr-game"><g class="rbt-a-pad rbt-o-torso"><path class="rbt-prop-f" d="M100 163h40q12 0 15 16q3 17 -7 17q-6 0 -11 -9h-34q-5 9 -11 9q-10 0 -7 -17q3 -16 15 -16z"/><path class="rbt-light" d="M99 168h5v4h4v5h-4v4h-5v-4h-4v-5h4z"/><circle class="rbt-btn rbt-accent" cx="135" cy="178" r="3.6"/><circle class="rbt-btn rbt-btn2 rbt-glow" cx="142" cy="171" r="3.6"/></g></g>'+rising('game',PLUS),
'recharger':'<g class="rbt-sw rbt-pr-charge"><path class="rbt-l rbt-l-limb" stroke-width="6" d="M84 194C62 194 66 170 44 176S30 214 6 210"/><path class="rbt-flow rbt-l rbt-l-glow" stroke-width="2.5" stroke-dasharray="6 18" d="M6 210C30 214 22 182 44 176S62 194 84 194"/><rect class="rbt-limb" x="74" y="185" width="16" height="18" rx="5"/><rect class="rbt-screen" x="176" y="20" width="50" height="28" rx="8"/><rect class="rbt-screen" x="228" y="28" width="5" height="12" rx="2.5"/>'+''.join(f'<rect class="rbt-b rbt-b{i+1} rbt-glow" x="{182+i*10}" y="26" width="7.5" height="16" rx="2.5"/>' for i in range(4))+'<path class="rbt-bolt" style="transform-origin:206px 68px" fill="#FFC93D" stroke="#EE9328" stroke-width="2" stroke-linejoin="round" d="M209 54l-12 16h8l-3 13l13 -17h-8z"/></g>'})
HELD['valider']='<g class="rbt-sw rbt-pr-ok"><rect class="rbt-hand" transform="rotate(66 174 184)" x="169" y="165" width="10" height="20" rx="5"/></g>'
# Décors placés derrière le robot.
BACK={'courir':'<g class="rbt-sw rbt-pr-speed"><g class="rbt-l rbt-l-prop" stroke-width="4.5"><path class="rbt-sp" d="M20 84h24"/><path class="rbt-sp rbt-sp2" d="M14 128h34"/><path class="rbt-sp rbt-sp3" d="M24 168h22"/></g><g fill="#9AA3BF"><g transform="translate(76 212)"><circle class="rbt-du" r="6" opacity=".5"/></g><g transform="translate(84 208)"><circle class="rbt-du rbt-du2" r="5" opacity=".5"/></g></g></g>',
'mediter':'<g class="rbt-sw rbt-bk-aura rbt-l rbt-l-prop" stroke-width="4">'+''.join(f'<circle class="rbt-au rbt-au{i+1}" style="transform-origin:120px 108px" cx="120" cy="108" r="{108-i*14}"/>' for i in range(3))+'</g>'}
USE.update({'triste':('sad','frown'),'colere':('angry','frown'),'surpris':('open','wow'),'valider':('wink','smile'),'refuser':('open','frown'),'lire':('open','read'),'jouer':('open','grin'),'recharger':('closed','smile'),'courir':('open','open'),'mediter':('closed','smile')})
# --- Accessoires et métiers -------------------------------------------------
STATES.update({'courrier':'Robot qui apporte un message','telephoner':'Robot au téléphone','photographier':'Robot qui prend une photo','reparer':'Robot qui répare','montrer':'Robot qui montre du doigt','magie':'Robot magicien','voler':'Robot qui vole en jetpack','noel':'Robot de Noël','muscler':'Robot qui fait des haltères','rire':'Robot qui rit'})
LABELS.update({'telephoner':'Téléphoner','photographier':'Photo','reparer':'Réparer','noel':'Noël'})
S['courrier']=f'''
@ .rbt-e-open,@ .rbt-m-grin,@ .rbt-pr-mail{{opacity:1}}
@ .rbt-p-ar{{transform:rotate(18deg) scale(.84)}}
@ .rbt-p-al{{transform:rotate(-18deg) scale(.84)}}
@ .rbt-a-head{{animation:rbt-mail-head 2.4s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 2.4s linear infinite}}
@ .rbt-a-ant{{animation:rbt-sway 2.4s ease-in-out infinite}}
@ .rbt-a-mail{{animation:rbt-mail 2.4s ease-in-out infinite}}
@ .rbt-new{{animation:rbt-new 1.2s ease-in-out infinite}}
@ .rbt-new-ring{{animation:rbt-new-ring 1.2s ease-out infinite}}
{BLINK}
{SWAY}
@keyframes rbt-mail-head{{0%,to{{transform:rotate(-4deg)}}50%{{transform:rotate(4deg)}}}}
@keyframes rbt-mail{{0%,40%,to{{transform:none}}12%{{transform:translateY(-6px) rotate(-3deg)}}26%{{transform:translateY(-3px) rotate(3deg)}}}}
@keyframes rbt-new{{0%,60%,to{{transform:none}}30%{{transform:scale(1.2)}}}}
@keyframes rbt-new-ring{{0%{{transform:scale(1);opacity:.8}}to{{transform:scale(2);opacity:0}}}}
'''
S['telephoner']=f'''
@ .rbt-e-open,@ .rbt-m-voice,@ .rbt-pr-phone{{opacity:1}}
@ .rbt-p-head{{transform:rotate(11deg)}}
@ .rbt-p-eyes{{transform:translateY(-4px) scaleY(.9)}}
@ .rbt-p-ar{{transform:translate(5px,-5px) rotate(-110deg)}}
@ .rbt-p-al{{transform:rotate(20deg)}}
@ .rbt-a-torso{{animation:rbt-breathe 2.4s ease-in-out infinite}}
@ .rbt-a-look{{animation:rbt-call-look 4.8s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 3.2s linear infinite}}
@ .rbt-a-al{{animation:rbt-call-hand 1.6s ease-in-out infinite}}
@ .rbt-v{{animation:rbt-voice .5s ease-in-out infinite alternate}}
@ .rbt-v2{{animation-duration:.34s}}@ .rbt-v3{{animation-duration:.42s;animation-delay:-.2s}}@ .rbt-v4{{animation-duration:.3s;animation-delay:-.1s}}
@ .rbt-ph{{animation:rbt-signal 1.2s ease-out infinite}}
@ .rbt-ph2{{animation-delay:.2s}}
{BREATHE}
{BLINK}
@keyframes rbt-call-look{{0%,40%,to{{transform:translateX(-5px)}}50%,90%{{transform:translateX(5px)}}}}
@keyframes rbt-call-hand{{0%,to{{transform:rotate(-12deg)}}50%{{transform:rotate(24deg)}}}}
@keyframes rbt-voice{{from{{transform:scaleY(.35)}}to{{transform:scaleY(1.15)}}}}
@keyframes rbt-signal{{0%,to{{opacity:0}}40%,60%{{opacity:1}}}}
'''
S['photographier']='''
@ .rbt-e-wink,@ .rbt-hd-cam,@ .rbt-pr-flash{opacity:1}
@ .rbt-p-eyes{transform:translateY(-10px) scaleY(.85)}
@ .rbt-p-ar{transform:rotate(-150deg)}
@ .rbt-p-al{transform:rotate(150deg)}
@ .rbt-a-torso{animation:rbt-aim 3s ease-in-out infinite}
@ .rbt-lens{animation:rbt-zoom 3s ease-in-out infinite}
@ .rbt-flash{animation:rbt-flash-pop 3s ease-out infinite}
@ .rbt-a-ant{animation:rbt-aim-ant 3s ease-in-out infinite}
@keyframes rbt-aim{0%,to{transform:rotate(-4deg)}35%,62%{transform:rotate(3deg)}66%{transform:rotate(3deg) translateY(2px)}}
@keyframes rbt-zoom{0%,20%,to{transform:none}32%{transform:scale(1.14)}44%,75%{transform:scale(1.06)}}
@keyframes rbt-flash-pop{0%,60%,80%,to{transform:scale(0);opacity:0}65%{transform:scale(1.25);opacity:1}72%{transform:scale(1);opacity:.9}}
@keyframes rbt-aim-ant{0%,to{transform:rotate(5deg)}35%,62%{transform:rotate(-4deg)}68%{transform:rotate(8deg)}}
'''
S['reparer']='''
@ .rbt-e-open,@ .rbt-m-side,@ .rbt-hd-helmet,@ .rbt-pr-fix{opacity:1}
@ .rbt-p-head{transform:rotate(7deg)}
@ .rbt-p-eyes{transform:translate(7px,4px) scaleY(.85)}
@ .rbt-p-ar{transform:rotate(-20deg)}
@ .rbt-p-al{transform:rotate(8deg)}
@ .rbt-a-ar{animation:rbt-hammer .9s infinite}
@ .rbt-a-torso{animation:rbt-hammer-body .9s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-hammer-head .9s ease-in-out infinite}
@ .rbt-nail{animation:rbt-nail .9s ease-out infinite}
@ .rbt-spark{animation:rbt-spark .9s ease-out infinite both}
@keyframes rbt-hammer{0%,to{transform:none;animation-timing-function:ease-out}50%{transform:rotate(-62deg);animation-timing-function:ease-in}}
@keyframes rbt-hammer-body{0%,to{transform:rotate(2deg)}50%{transform:rotate(-2deg)}}
@keyframes rbt-hammer-head{0%,to{transform:translateY(2px)}50%{transform:rotate(-3deg)}}
@keyframes rbt-nail{0%{transform:translateY(3px)}20%,to{transform:none}}
@keyframes rbt-spark{0%{transform:scale(.5);opacity:1}30%,to{transform:scale(1.25);opacity:0}}
'''
S['montrer']=f'''
@ .rbt-e-open,@ .rbt-m-smile,@ .rbt-pr-point{{opacity:1}}
@ .rbt-p-torso{{transform:translateX(-7px)}}
@ .rbt-p-eyes{{transform:translateX(9px)}}
@ .rbt-p-ar{{transform:rotate(-66deg)}}
@ .rbt-p-al{{transform:rotate(-8deg)}}
@ .rbt-a-ar{{animation:rbt-jab 1.2s ease-in-out infinite}}
@ .rbt-a-head{{animation:rbt-point-head 2.4s ease-in-out infinite}}
@ .rbt-a-look{{animation:rbt-point-look 4.8s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 2.4s linear infinite}}
@ .rbt-a-ant{{animation:rbt-sway 2.4s ease-in-out infinite}}
@ .rbt-ch{{animation:rbt-chevron 1.2s ease-in-out infinite both}}
@ .rbt-ch2{{animation-delay:.15s}}
{BLINK}
{SWAY}
@keyframes rbt-jab{{0%,60%,to{{transform:none}}30%{{transform:translateX(7px)}}}}
@keyframes rbt-point-head{{0%,to{{transform:none}}50%{{transform:rotate(4deg)}}}}
@keyframes rbt-point-look{{0%,55%,85%,to{{transform:none}}60%,80%{{transform:translateX(-9px)}}}}
@keyframes rbt-chevron{{0%,to{{opacity:.15}}40%{{opacity:1}}}}
'''
S['magie']='''
@ .rbt-e-wink,@ .rbt-m-smile,@ .rbt-hd-tophat,@ .rbt-pr-magic{opacity:1}
@ .rbt-p-ant{opacity:0}
@ .rbt-p-ar{transform:translate(3px,-2px) rotate(-96deg)}
@ .rbt-p-al{transform:rotate(40deg)}
@ .rbt-a-ar{animation:rbt-wand 2s ease-in-out infinite}
@ .rbt-a-al{animation:rbt-flourish 2s ease-in-out infinite}
@ .rbt-a-torso{animation:rbt-abra 2s ease-in-out infinite}
@ .rbt-hd-tophat g{animation:rbt-hat-tip 2s ease-in-out infinite}
@ .rbt-tip{animation:rbt-tip 1s ease-in-out infinite}
@ .rbt-r{animation:rbt-rise 2s linear infinite both}
@ .rbt-r2{animation-delay:-1s}@ .rbt-r3{animation-delay:-1.5s}
@keyframes rbt-wand{0%,to{transform:rotate(-12deg)}25%{transform:rotate(20deg)}50%{transform:rotate(-4deg)}75%{transform:rotate(24deg)}}
@keyframes rbt-flourish{0%,to{transform:none}50%{transform:rotate(16deg)}}
@keyframes rbt-abra{0%,to{transform:rotate(-2deg)}50%{transform:rotate(3deg)}}
@keyframes rbt-hat-tip{0%,50%,to{transform:none}25%{transform:translateY(-5px) rotate(-5deg)}}
@keyframes rbt-tip{0%,to{transform:scale(.8)}50%{transform:scale(1.4)}}
'''+RISE+'\n'
S['voler']=f'''
@ .rbt-e-open,@ .rbt-m-grin,@ .rbt-tb-jet,@ .rbt-pr-sky{{opacity:1}}
@ .rbt-p-torso{{transform:rotate(5deg)}}
@ .rbt-p-eyes{{transform:translate(3px,-4px)}}
@ .rbt-p-ar{{transform:translate(5px,-3px) rotate(-116deg)}}
@ .rbt-p-al{{transform:rotate(10deg)}}
@ .rbt-p-ant{{transform:rotate(-16deg)}}
@ .rbt-a-hop{{animation:rbt-fly 2.4s ease-in-out infinite}}
@ .rbt-shadow{{animation:rbt-fly-shadow 2.4s ease-in-out infinite}}
@ .rbt-a-torso{{animation:rbt-fly-body 2.4s ease-in-out infinite}}
@ .rbt-a-al{{animation:rbt-fly-arm 1.2s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 3.6s linear infinite}}
@ .rbt-a-fl{{animation:rbt-dangle-foot 1.2s ease-in-out infinite}}
@ .rbt-a-fr{{animation:rbt-dangle-foot 1.2s -.6s ease-in-out infinite}}
@ .rbt-flame{{animation:rbt-flame .16s linear infinite alternate}}
@ .rbt-cl{{animation:rbt-cloud 2.4s linear infinite both}}
@ .rbt-cl2{{animation-delay:-.8s}}@ .rbt-cl3{{animation-delay:-1.6s}}
{BLINK}
@keyframes rbt-fly{{0%,to{{transform:translateY(-16px)}}50%{{transform:translateY(-26px)}}}}
@keyframes rbt-fly-shadow{{0%,to{{transform:scale(.65)}}50%{{transform:scale(.5)}}}}
@keyframes rbt-fly-body{{0%,to{{transform:rotate(-4deg)}}50%{{transform:rotate(3deg)}}}}
@keyframes rbt-fly-arm{{0%,to{{transform:none}}50%{{transform:rotate(12deg)}}}}
@keyframes rbt-dangle-foot{{0%,to{{transform:rotate(-7deg)}}50%{{transform:rotate(9deg)}}}}
@keyframes rbt-flame{{from{{transform:scale(.85,.75)}}to{{transform:scale(1.05,1.15)}}}}
@keyframes rbt-cloud{{0%{{transform:translateY(-70px);opacity:0}}25%,75%{{opacity:.8}}to{{transform:translateY(70px);opacity:0}}}}
'''
S['noel']=f'''
@ .rbt-e-happy,@ .rbt-m-smile,@ .rbt-hd-santa,@ .rbt-pr-xmas{{opacity:1}}
@ .rbt-p-ant{{opacity:0}}
@ .rbt-p-ar{{transform:rotate(18deg) scale(.84)}}
@ .rbt-p-al{{transform:rotate(-18deg) scale(.84)}}
@ .rbt-a-head{{animation:rbt-jingle 2s ease-in-out infinite}}
@ .rbt-pom{{animation:rbt-pom 2s ease-in-out infinite}}
@ .rbt-a-gift{{animation:rbt-gift 2s ease-in-out infinite}}
@ .rbt-sn{{animation:rbt-snow 5s linear infinite both}}
@keyframes rbt-jingle{{0%,to{{transform:rotate(-5deg)}}50%{{transform:rotate(5deg)}}}}
@keyframes rbt-pom{{0%,to{{transform:rotate(7deg)}}50%{{transform:rotate(-9deg)}}}}
@keyframes rbt-gift{{0%,40%,to{{transform:none}}10%,30%{{transform:rotate(-3deg)}}20%{{transform:translateY(-3px) rotate(3deg)}}}}
@keyframes rbt-snow{{0%{{transform:translate(0,-10px);opacity:0}}10%,88%{{opacity:1}}35%{{transform:translate(8px,66px)}}70%{{transform:translate(-4px,144px)}}to{{transform:translate(5px,212px);opacity:0}}}}
'''
S['muscler']='''
@ .rbt-e-open,@ .rbt-m-zig,@ .rbt-hd-band,@ .rbt-hl-bell,@ .rbt-pr-sweat{opacity:1}
@ .rbt-p-eyes{transform:translateY(1px) scaleY(.66)}
@ .rbt-p-ar{transform:rotate(-34deg)}
@ .rbt-p-al{transform:rotate(34deg)}
@ .rbt-a-ar{animation:rbt-curl-r 1.6s ease-in-out infinite}
@ .rbt-a-al{animation:rbt-curl-l 1.6s ease-in-out infinite}
@ .rbt-bell-r{animation:rbt-curl-l 1.6s ease-in-out infinite}
@ .rbt-bell-l{animation:rbt-curl-r 1.6s ease-in-out infinite}
@ .rbt-a-torso{animation:rbt-effort 1.6s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-effort-head .2s linear infinite alternate}
@ .rbt-sw1{animation:rbt-sweat 1.6s ease-out infinite both}
@ .rbt-sw2{animation-delay:-.8s}
@keyframes rbt-curl-r{0%,to{transform:rotate(16deg)}50%{transform:rotate(-46deg)}}
@keyframes rbt-curl-l{0%,to{transform:rotate(-16deg)}50%{transform:rotate(46deg)}}
@keyframes rbt-effort{0%,to{transform:scale(1.03,.96)}50%{transform:scale(.98,1.03)}}
@keyframes rbt-effort-head{from{transform:translateX(-.8px)}to{transform:translateX(.8px)}}
@keyframes rbt-sweat{0%{transform:scale(.3);opacity:0}25%{opacity:1}to{transform:translateY(20px);opacity:0}}
'''
S['rire']='''
@ .rbt-e-happy,@ .rbt-m-laugh,@ .rbt-pr-tears{opacity:1}
@ .rbt-p-eyes{transform:translateY(-6px)}
@ .rbt-p-ar{transform:rotate(80deg) scale(.86)}
@ .rbt-p-al{transform:rotate(-72deg) scale(.9)}
@ .rbt-a-hop{animation:rbt-giggle .3s ease-in-out infinite}
@ .rbt-a-torso{animation:rbt-laugh 2.4s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-laugh-head .3s ease-in-out infinite}
@ .rbt-a-mouth{animation:rbt-laugh-mouth .3s ease-in-out infinite}
@ .rbt-a-ant{animation:rbt-laugh-ant .3s ease-in-out infinite}
@ .rbt-a-fl{animation:rbt-laugh-foot .6s ease-in-out infinite}
@ .rbt-jl{animation:rbt-joy-l 1.2s ease-out infinite both}
@ .rbt-jr{animation:rbt-joy-r 1.2s ease-out infinite both}
@ .rbt-jb{animation-delay:-.6s}
@keyframes rbt-giggle{0%,to{transform:none}50%{transform:translateY(-3px)}}
@keyframes rbt-laugh{0%,to{transform:rotate(-7deg)}50%{transform:rotate(6deg)}}
@keyframes rbt-laugh-head{0%,to{transform:none}50%{transform:translateY(-3px) rotate(-2deg)}}
@keyframes rbt-laugh-mouth{0%,to{transform:scale(1,.8)}50%{transform:scale(1.05,1.1)}}
@keyframes rbt-laugh-ant{0%,to{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}
@keyframes rbt-laugh-foot{0%,50%,to{transform:none}25%{transform:rotate(-14deg)}}
@keyframes rbt-joy-l{0%{transform:scale(.3);opacity:0}20%{opacity:1}45%{transform:translate(-14px,-10px)}to{transform:translate(-24px,24px);opacity:0}}
@keyframes rbt-joy-r{0%{transform:scale(.3);opacity:0}20%{opacity:1}45%{transform:translate(14px,-10px)}to{transform:translate(24px,24px);opacity:0}}
'''
M.update({'laugh':'<g class="rbt-sw rbt-m-laugh"><path class="rbt-light" d="M104 100h32a16 16 0 0 1-32 0z"/><path class="rbt-accent" d="M108.5 109a11.5 8 0 0 1 23 0a16 16 0 0 1-23 0z"/></g>','none':''})
STAR='<path fill="#FFC93D" stroke="#EE9328" stroke-width="1.5" stroke-linejoin="round" d="M0 -11L3 -3L11 0L3 3L0 11L-3 3L-11 0L-3 -3Z"/>'
CLOUD='<path fill="#B4C1E6" d="M-16 8a8 8 0 0 1 2 -15a11 11 0 0 1 20 1a7 7 0 0 1 2 14z"/>'
FLAKES=((18,30,4,0),(40,96,3,-1.3),(30,160,3.5,-2.6),(62,12,3,-3.7),(200,24,3.5,-.7),(222,80,4,-1.9),(206,140,3,-3.1),(226,180,3.5,-4.3),(176,8,3,-2.2))
TEAR='M0 -6q6 8 0 11q-6 -3 0 -11z'
P.update({'courrier':'<g class="rbt-sw rbt-pr-mail"><g class="rbt-a-mail" style="transform-origin:120px 184px"><rect class="rbt-light" x="83" y="157" width="74" height="46" rx="7" stroke="#8794C2" stroke-width="3"/><path class="rbt-l" stroke="#8794C2" stroke-width="3" d="M86 200l25 -22M154 200l-25 -22M85 161l30 23q5 4 10 0l30 -23"/><g style="transform-origin:154px 158px" class="rbt-new-ring"><circle class="rbt-l rbt-l-accent" stroke-width="2.5" cx="154" cy="158" r="9"/></g><circle class="rbt-new rbt-accent" style="transform-origin:154px 158px" cx="154" cy="158" r="9"/></g></g>',
'telephoner':'<g class="rbt-sw rbt-pr-phone rbt-l rbt-l-prop" stroke-width="4"><path class="rbt-ph" d="M211 76q8 7 9 18"/><path class="rbt-ph rbt-ph2" d="M219 65q12 11 13 28"/></g>',
'photographier':'<g class="rbt-sw rbt-pr-flash"><g transform="translate(146 88)"><g class="rbt-flash"><path fill="#FFE27A" d="M0 -40L7 -14L28 -28L14 -7L40 0L14 7L28 28L7 14L0 40L-7 14L-28 28L-14 7L-40 0L-14 -7L-28 -28L-7 -14Z"/><circle r="11" fill="#fff"/></g></g></g>',
'reparer':'<g class="rbt-sw rbt-pr-fix"><path class="rbt-nail rbt-l" stroke="#5B6A97" stroke-width="4" d="M213 183v8M208 182h10"/><rect fill="#A9B5DA" x="194" y="187" width="38" height="28" rx="6"/><path fill="#8794C2" d="M194 205h38v4a6 6 0 0 1-6 6h-26a6 6 0 0 1-6-6z"/><path class="rbt-spark rbt-l" style="transform-origin:213px 182px" stroke="#FFC93D" stroke-width="4" d="M196 176l-7 -5M203 167l-4 -8M223 167l4 -8M230 176l6 -5"/></g>',
'montrer':'<g class="rbt-sw rbt-pr-point rbt-l rbt-l-accent" stroke-width="5"><path class="rbt-ch" d="M221 144l7 8l-7 8"/><path class="rbt-ch rbt-ch2" d="M230 144l7 8l-7 8"/></g>',
'magie':rising('magic',STAR),
'voler':'<g class="rbt-sw rbt-pr-sky">'+''.join(f'<g transform="translate({x} {y}) scale({k})"><g class="rbt-cl rbt-cl{i+1}">{CLOUD}</g></g>' for i,(x,y,k) in enumerate(((24,80,1),(216,120,.9),(30,170,.7))))+'</g>',
'noel':'<g class="rbt-sw rbt-pr-xmas"><g class="rbt-a-gift" style="transform-origin:120px 204px"><rect fill="#2FBF8A" x="92" y="168" width="56" height="37" rx="5"/><rect fill="#27A677" x="87" y="160" width="66" height="13" rx="4"/><path class="rbt-light" d="M115 160h10v45h-10z"/><path class="rbt-l rbt-l-accent" stroke-width="5" d="M120 159q-18 -2 -15 -10q6 -6 15 10q9 -16 15 -10q3 8 -15 10"/></g>'+''.join(f'<g transform="translate({x} 0)"><circle class="rbt-sn" style="animation-delay:{d}s" transform="translate(0 {y})" r="{q}" fill="#B4C1E6"/></g>' for x,y,q,d in FLAKES)+'</g>',
'muscler':'<g class="rbt-sw rbt-pr-sweat" fill="#8CCBF2">'+f'<g transform="translate(46 62)"><path class="rbt-sw1" d="{TEAR}"/></g><g transform="translate(196 58)"><path class="rbt-sw1 rbt-sw2" d="{TEAR}"/></g></g>',
'rire':'<g class="rbt-sw rbt-pr-tears" fill="#8CCBF2">'+''.join(f'<g transform="translate({x} 84)"><path class="{c}{e}" d="{TEAR}"/></g>' for x,c in ((48,'rbt-jl'),(192,'rbt-jr')) for e in ('',' rbt-jb'))+'</g>'})
def bell(x): return f'<rect fill="#5B6A97" x="{x-20}" y="181" width="40" height="6" rx="3"/><g fill="#8794C2"><rect x="{x-24}" y="167" width="11" height="34" rx="4"/><rect x="{x+13}" y="167" width="11" height="34" rx="4"/></g>'
HELD.update({'telephoner':'<g class="rbt-sw rbt-pr-phone"><g transform="rotate(116 174 184)"><path class="rbt-l rbt-l-accent" stroke-width="9" d="M166 164q14 20 0 40"/><path class="rbt-l rbt-l-accent" stroke-width="13" d="M164 163l-3 2M164 205l-3 -2"/></g></g>',
'reparer':'<g class="rbt-sw rbt-pr-fix"><g transform="rotate(10 174 184)"><path class="rbt-l" stroke="#B98352" stroke-width="6" d="M168 184h32"/><rect fill="#8794C2" x="196" y="171" width="14" height="25" rx="4"/></g></g>',
'montrer':'<g class="rbt-sw rbt-pr-point"><rect class="rbt-hand" transform="rotate(66 174 184)" x="176" y="179" width="20" height="10" rx="5"/></g>',
'magie':'<g class="rbt-sw rbt-pr-magic"><g transform="rotate(44 174 184)"><path class="rbt-l" stroke="#1E2943" stroke-width="5" d="M174 184h24"/><path class="rbt-l" stroke="#A9B5DA" stroke-width="5" d="M198 184h5"/><g transform="translate(208 184)"><g class="rbt-tip">'+STAR+'</g></g></g></g>',
'muscler':'<g class="rbt-sw rbt-hl-bell"><g class="rbt-bell-r" style="transform-origin:174px 184px"><g transform="rotate(34 174 184)">'+bell(174)+'</g></g></g>'})
# Main gauche, tête et dos.
HELD_L={'muscler':'<g class="rbt-sw rbt-hl-bell"><g class="rbt-bell-l" style="transform-origin:66px 184px"><g transform="rotate(-34 66 184)">'+bell(66)+'</g></g></g>'}
HEAD={'photographier':'<g class="rbt-sw rbt-hd-cam"><rect fill="#5B6A97" x="108" y="90" width="24" height="12" rx="4"/><rect fill="#46527A" x="90" y="96" width="60" height="37" rx="8"/><rect class="rbt-accent" x="90" y="104" width="60" height="5"/><rect fill="#FFE27A" x="137" y="98.5" width="9" height="4.5" rx="1.5"/><g class="rbt-lens" style="transform-origin:120px 115px"><circle fill="#A9B5DA" cx="120" cy="115" r="14"/><circle class="rbt-screen" cx="120" cy="115" r="10"/><circle fill="#fff" opacity=".7" cx="116" cy="111" r="3"/></g></g>',
'reparer':'<g class="rbt-sw rbt-hd-helmet"><path class="rbt-accent" d="M76 62a44 30 0 0 1 88 0z"/><path fill="#fff" opacity=".45" d="M112 33.5a44 30 0 0 1 16 0v27h-16z"/><rect fill="#D9483C" x="66" y="58" width="108" height="9" rx="4.5"/></g>',
'magie':'<g class="rbt-sw rbt-hd-tophat"><g style="transform-origin:120px 58px"><path fill="#33406B" d="M92 8h56l-5 48h-46z"/><path class="rbt-accent" d="M95.8 42h48.4l-1.4 13h-45.6z"/><rect fill="#33406B" x="76" y="53" width="88" height="10" rx="5"/></g></g>',
'noel':'<g class="rbt-sw rbt-hd-santa"><path class="rbt-accent" d="M76 60Q82 12 126 12Q164 13 175 44L164 60Z"/><g class="rbt-pom" style="transform-origin:160px 34px"><circle fill="#fff" stroke="#A9B5DA" stroke-width="2" cx="173" cy="45" r="10"/></g><rect fill="#fff" stroke="#A9B5DA" stroke-width="2" x="68" y="52" width="104" height="16" rx="8"/></g>',
'muscler':'<g class="rbt-sw rbt-hd-band"><path class="rbt-accent" d="M80 58Q120 48 160 58L170 69Q120 59 70 69Z"/><path class="rbt-accent" d="M72 62L54 54L57 65L48 73L70 70Z"/></g>'}
JET='<g transform="translate({x} 0)"><g transform="translate(0 190)"><g class="rbt-flame"><path class="rbt-accent" d="M-8 0h16q2 14 -8 30q-10 -16 -8 -30z"/><path fill="#FFE27A" d="M-4 0h8q1 8 -4 17q-5 -9 -4 -17z"/></g></g><path fill="#8794C2" d="M-7 182h14l4 11h-22z"/><rect fill="#A9B5DA" x="-11" y="134" width="22" height="52" rx="11"/><rect class="rbt-accent" x="-11" y="150" width="22" height="6"/></g>'
TORSO={'voler':'<g class="rbt-sw rbt-tb-jet">'+JET.format(x=76)+JET.format(x=164)+'</g>'}
USE.update({'courrier':('open','grin'),'telephoner':('open','voice'),'photographier':('wink','none'),'reparer':('open','side'),'montrer':('open','smile'),'magie':('wink','smile'),'voler':('open','grin'),'noel':('happy','smile'),'muscler':('open','zig'),'rire':('happy','laugh')})
# --- Utilitaires et loisirs -------------------------------------------------
STATES.update({'telecharger':'Robot qui télécharge','alarme':'Robot avec un réveil qui sonne','proteger':'Robot qui protège','presenter':'Robot qui présente un graphique','cuisiner':'Robot qui cuisine','arroser':'Robot qui arrose une plante','guitare':'Robot qui joue de la guitare','parapluie':'Robot sous un parapluie','froid':'Robot qui a froid','anniversaire':'Robot qui fête un anniversaire'})
LABELS.update({'telecharger':'Télécharger','proteger':'Protéger','presenter':'Présenter'})
HOLD='''
@ .rbt-p-ar{transform:rotate(18deg) scale(.84)}
@ .rbt-p-al{transform:rotate(-18deg) scale(.84)}'''
S['telecharger']='''
@ .rbt-e-open,@ .rbt-m-smile,@ .rbt-pr-dl{opacity:1}'''+HOLD+f'''
@ .rbt-p-head{{transform:translateY(3px)}}
@ .rbt-p-eyes{{transform:translateY(5px) scaleY(.8)}}
@ .rbt-a-look{{animation:rbt-dl-look 4s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 4s linear infinite}}
@ .rbt-a-ant{{animation:rbt-sway 2s ease-in-out infinite}}
@ .rbt-bulb{{animation:rbt-dl-bulb 1s ease-in-out infinite}}
@ .rbt-dl-arrow{{animation:rbt-dl-arrow 1s ease-in infinite}}
@ .rbt-dl-bar{{animation:rbt-dl-bar 4s ease-in-out infinite}}
{BLINK}
{SWAY}
@keyframes rbt-dl-look{{0%,to{{transform:translateX(-5px)}}85%{{transform:translateX(6px)}}}}
@keyframes rbt-dl-bulb{{0%,to{{opacity:1}}50%{{opacity:.4}}}}
@keyframes rbt-dl-arrow{{0%{{transform:translateY(-7px);opacity:0}}30%,70%{{opacity:1}}to{{transform:translateY(4px);opacity:0}}}}
@keyframes rbt-dl-bar{{0%{{transform:scaleX(.06)}}30%{{transform:scaleX(.35)}}45%{{transform:scaleX(.42)}}80%,to{{transform:scaleX(1)}}}}
'''
S['alarme']='''
@ .rbt-e-open,@ .rbt-m-open,@ .rbt-pr-clock{opacity:1}'''+HOLD+'''
@ .rbt-p-eyes{transform:scale(1.12)}
@ .rbt-a-torso{animation:rbt-ring-body .12s linear infinite alternate}
@ .rbt-a-head{animation:rbt-ring-head 1s ease-in-out infinite}
@ .rbt-a-ant{animation:rbt-ring-ant .24s ease-in-out infinite alternate}
@ .rbt-a-clock{animation:rbt-ring .12s linear infinite alternate}
@ .rbt-bulb{animation:rbt-ring-bulb .5s steps(1) infinite}
@ .rbt-rg{animation:rbt-ring-wave .6s ease-out infinite}
@ .rbt-rg2{animation-delay:.12s}
@keyframes rbt-ring-body{from{transform:translateX(-.7px)}to{transform:translateX(.7px)}}
@keyframes rbt-ring-head{0%,to{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@keyframes rbt-ring-ant{from{transform:rotate(-9deg)}to{transform:rotate(9deg)}}
@keyframes rbt-ring{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
@keyframes rbt-ring-bulb{0%,to{opacity:1}50%{opacity:.35}}
@keyframes rbt-ring-wave{0%,to{opacity:0}40%{opacity:1}}
'''
S['proteger']='''
@ .rbt-e-angry,@ .rbt-m-smile,@ .rbt-pr-shield{opacity:1}'''+HOLD+f'''
@ .rbt-a-head{{animation:rbt-guard-head 3s ease-in-out infinite}}
@ .rbt-a-look{{animation:rbt-guard-look 3s ease-in-out infinite}}
@ .rbt-a-ant{{animation:rbt-sway 3s ease-in-out infinite}}
@ .rbt-a-shield{{animation:rbt-guard 1.5s ease-in-out infinite}}
@ .rbt-tl{{animation:rbt-threat-l 1.5s ease-in infinite both}}
@ .rbt-tr{{animation:rbt-threat-r 1.5s -.75s ease-in infinite both}}
{SWAY}
@keyframes rbt-guard-head{{0%,to{{transform:rotate(-3deg)}}50%{{transform:rotate(3deg)}}}}
@keyframes rbt-guard-look{{0%,40%,to{{transform:translateX(-6px)}}50%,90%{{transform:translateX(6px)}}}}
@keyframes rbt-guard{{0%,20%,50%,70%,to{{transform:none}}8%{{transform:translateX(2px) scale(1.05)}}58%{{transform:translateX(-2px) scale(1.05)}}}}
@keyframes rbt-threat-l{{0%{{transform:none;opacity:0}}20%{{opacity:1}}60%{{transform:translateX(44px);opacity:1;animation-timing-function:ease-out}}to{{transform:translate(18px,-34px) rotate(-200deg);opacity:0}}}}
@keyframes rbt-threat-r{{0%{{transform:none;opacity:0}}20%{{opacity:1}}60%{{transform:translateX(-44px);opacity:1;animation-timing-function:ease-out}}to{{transform:translate(-18px,-34px) rotate(200deg);opacity:0}}}}
'''
S['presenter']=f'''
@ .rbt-e-open,@ .rbt-m-voice,@ .rbt-pr-board{{opacity:1}}
@ .rbt-a-hop,@ .rbt-shadow{{transform:translateX(-44px)}}
@ .rbt-p-eyes{{transform:translate(5px,-4px) scaleY(.9)}}
@ .rbt-p-ar{{transform:rotate(-82deg)}}
@ .rbt-p-al{{transform:rotate(8deg)}}
@ .rbt-a-torso{{animation:rbt-breathe 2.4s ease-in-out infinite}}
@ .rbt-a-head{{animation:rbt-pitch-head 4s ease-in-out infinite}}
@ .rbt-a-look{{animation:rbt-pitch-look 4s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 4s linear infinite}}
@ .rbt-a-ar{{animation:rbt-pitch-arm 4s ease-in-out infinite}}
@ .rbt-a-al{{animation:rbt-pitch-left 2s ease-in-out infinite}}
@ .rbt-v{{animation:rbt-voice .5s ease-in-out infinite alternate}}
@ .rbt-v2{{animation-duration:.34s}}@ .rbt-v3{{animation-duration:.42s;animation-delay:-.2s}}@ .rbt-v4{{animation-duration:.3s;animation-delay:-.1s}}
@ .rbt-g{{animation:rbt-grow1 4s ease-out infinite}}
@ .rbt-g2{{animation-name:rbt-grow2}}@ .rbt-g3{{animation-name:rbt-grow3}}
{BREATHE}
{BLINK}
@keyframes rbt-pitch-head{{0%,to{{transform:rotate(-2deg)}}50%{{transform:rotate(4deg)}}}}
@keyframes rbt-pitch-look{{0%,60%,to{{transform:translateX(3px)}}68%,92%{{transform:translateX(-10px)}}}}
@keyframes rbt-pitch-arm{{0%,to{{transform:rotate(7deg)}}30%{{transform:rotate(-2deg)}}60%{{transform:rotate(-10deg)}}}}
@keyframes rbt-pitch-left{{0%,to{{transform:none}}50%{{transform:rotate(22deg)}}}}
@keyframes rbt-voice{{from{{transform:scaleY(.35)}}to{{transform:scaleY(1.15)}}}}
@keyframes rbt-grow1{{0%{{transform:scaleY(.05)}}18%,to{{transform:scaleY(1)}}}}
@keyframes rbt-grow2{{0%,18%{{transform:scaleY(.05)}}36%,to{{transform:scaleY(1)}}}}
@keyframes rbt-grow3{{0%,36%{{transform:scaleY(.05)}}56%,to{{transform:scaleY(1)}}}}
'''
S['cuisiner']='''
@ .rbt-e-open,@ .rbt-m-smile,@ .rbt-hd-chef,@ .rbt-pr-pan{opacity:1}
@ .rbt-a-hop,@ .rbt-shadow{transform:translateX(-22px)}
@ .rbt-p-ant{opacity:0}
@ .rbt-p-eyes{transform:translateX(8px)}
@ .rbt-p-ar{transform:rotate(-44deg) scale(.8)}
@ .rbt-p-al{transform:rotate(-8deg)}
@ .rbt-a-ar{animation:rbt-toss-arm 2s ease-in-out infinite}
@ .rbt-pan{animation:rbt-toss-pan 2s ease-in-out infinite}
@ .rbt-cake{animation:rbt-toss 2s infinite}
@ .rbt-a-look{animation:rbt-toss-look 2s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-toss-head 2s ease-in-out infinite}
@ .rbt-hd-chef g{animation:rbt-toque 2s ease-in-out infinite}
@keyframes rbt-toss-arm{0%,30%,85%,to{transform:none}14%{transform:rotate(12deg)}22%{transform:rotate(-14deg)}76%{transform:rotate(6deg)}}
@keyframes rbt-toss-pan{0%,30%,85%,to{transform:none}14%{transform:rotate(-12deg)}22%{transform:rotate(14deg)}76%{transform:rotate(-6deg)}}
@keyframes rbt-toss{0%,20%{transform:none;animation-timing-function:ease-out}46%{transform:translateY(-92px) rotate(180deg);animation-timing-function:ease-in}74%,to{transform:rotate(360deg)}}
@keyframes rbt-toss-look{0%,20%,78%,to{transform:translateY(5px)}46%{transform:translateY(-6px)}}
@keyframes rbt-toss-head{0%,20%,78%,to{transform:rotate(5deg)}46%{transform:rotate(-3deg)}}
@keyframes rbt-toque{0%,to{transform:rotate(-2deg)}50%{transform:rotate(3deg)}}
'''
S['arroser']=f'''
@ .rbt-e-happy,@ .rbt-m-smile,@ .rbt-pr-plant{{opacity:1}}
@ .rbt-a-hop,@ .rbt-shadow{{transform:translateX(-32px)}}
@ .rbt-p-head{{transform:rotate(7deg)}}
@ .rbt-p-ar{{transform:rotate(-76deg)}}
@ .rbt-p-al{{transform:rotate(-8deg)}}
@ .rbt-a-torso{{animation:rbt-breathe 2.5s ease-in-out infinite}}
@ .rbt-a-head{{animation:rbt-water-head 5s ease-in-out infinite}}
@ .rbt-a-ant{{animation:rbt-sway 2.5s ease-in-out infinite}}
@ .rbt-can{{animation:rbt-pour 5s ease-in-out infinite}}
@ .rbt-wd{{animation:rbt-water-drop .6s linear infinite both}}
@ .rbt-wd2{{animation-delay:-.2s}}@ .rbt-wd3{{animation-delay:-.4s}}
@ .rbt-water{{animation:rbt-water 5s linear infinite}}
@ .rbt-stem{{animation:rbt-sprout 5s ease-out infinite}}
@ .rbt-flower{{animation:rbt-bloom 5s ease-out infinite}}
{BREATHE}
{SWAY}
@keyframes rbt-water-head{{0%,to{{transform:none}}50%{{transform:rotate(4deg)}}}}
@keyframes rbt-pour{{0%,68%,to{{transform:none}}12%,56%{{transform:rotate(24deg)}}}}
@keyframes rbt-water{{0%,11%,58%,to{{opacity:0}}14%,55%{{opacity:1}}}}
@keyframes rbt-water-drop{{0%{{transform:none;opacity:0}}20%,80%{{opacity:1}}to{{transform:translateY(30px);opacity:0}}}}
@keyframes rbt-sprout{{0%,14%{{transform:scale(.25)}}55%,94%{{transform:scale(1)}}to{{transform:scale(.25)}}}}
@keyframes rbt-bloom{{0%,50%{{transform:scale(0)}}62%{{transform:scale(1.2)}}68%,92%{{transform:scale(1)}}97%,to{{transform:scale(0)}}}}
'''
S['guitare']='''
@ .rbt-e-happy,@ .rbt-m-grin,@ .rbt-ft-guitar,@ .rbt-pr-tune{opacity:1}
@ .rbt-p-ar{transform:rotate(-74deg) scale(.72)}
@ .rbt-p-al{transform:rotate(-66deg)}
@ .rbt-a-hop{animation:rbt-strum-hop .5s ease-in-out infinite}
@ .rbt-a-torso{animation:rbt-strum-body 1s ease-in-out infinite}
@ .rbt-a-head{animation:rbt-strum-head .5s ease-in-out infinite}
@ .rbt-a-ant{animation:rbt-strum-ant .5s ease-in-out infinite}
@ .rbt-a-al{animation:rbt-strum .25s ease-in-out infinite alternate}
@ .rbt-a-ar{animation:rbt-fret 2s steps(1) infinite}
@ .rbt-a-fr{animation:rbt-strum-foot .5s ease-in-out infinite}
@ .rbt-r{animation:rbt-rise 2s linear infinite both}
@ .rbt-r2{animation-delay:-1s}@ .rbt-r3{animation-delay:-1.5s}
@keyframes rbt-strum-hop{0%,to{transform:none}50%{transform:translateY(-2px)}}
@keyframes rbt-strum-body{0%,to{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@keyframes rbt-strum-head{0%,to{transform:rotate(-3deg)}50%{transform:translateY(3px) rotate(4deg)}}
@keyframes rbt-strum-ant{0%,to{transform:rotate(-9deg)}50%{transform:rotate(9deg)}}
@keyframes rbt-strum{from{transform:rotate(-9deg)}to{transform:rotate(12deg)}}
@keyframes rbt-fret{0%,to{transform:none}25%{transform:translate(-5px,3px)}50%{transform:translate(3px,-2px)}75%{transform:translate(-3px,2px)}}
@keyframes rbt-strum-foot{0%,to{transform:none}50%{transform:rotate(14deg)}}
'''+RISE+'\n'
S['parapluie']=f'''
@ .rbt-e-open,@ .rbt-m-smile,@ .rbt-bk-umbrella{{opacity:1}}
@ .rbt-p-ant{{opacity:0}}
@ .rbt-p-eyes{{transform:translateY(-3px)}}
@ .rbt-p-ar{{transform:rotate(-104deg)}}
@ .rbt-p-al{{transform:rotate(-8deg)}}
@ .rbt-a-head{{animation:rbt-rain-head 4s ease-in-out infinite}}
@ .rbt-a-look{{animation:rbt-rain-look 4s ease-in-out infinite}}
@ .rbt-a-blink{{animation:rbt-blink 4s linear infinite}}
@ .rbt-a-al{{animation:rbt-rain-arm 4s ease-in-out infinite}}
@ .rbt-a-fl{{animation:rbt-splash 2s ease-in-out infinite}}
@ .rbt-umb{{animation:rbt-umb 4s ease-in-out infinite}}
@ .rbt-ra{{animation:rbt-rain .8s linear infinite both}}
{BLINK}
@keyframes rbt-rain-head{{0%,to{{transform:rotate(-3deg)}}50%{{transform:rotate(3deg)}}}}
@keyframes rbt-rain-look{{0%,40%,to{{transform:translateX(-6px)}}50%,90%{{transform:translateX(6px)}}}}
@keyframes rbt-rain-arm{{0%,20%,60%,to{{transform:none}}30%,50%{{transform:rotate(50deg)}}}}
@keyframes rbt-splash{{0%,40%,to{{transform:none}}20%{{transform:rotate(-14deg)}}}}
@keyframes rbt-umb{{0%,to{{transform:rotate(-1.5deg)}}50%{{transform:rotate(1.5deg)}}}}
@keyframes rbt-rain{{0%{{transform:translateY(-14px);opacity:0}}20%,75%{{opacity:1}}to{{transform:translateY(46px);opacity:0}}}}
'''
S['froid']='''
@ .rbt-e-open,@ .rbt-m-zig,@ .rbt-ft-scarf,@ .rbt-pr-frost{opacity:1}
@ .rbt-p-head{transform:translateY(5px)}
@ .rbt-p-eyes{transform:translateY(-1px) scaleY(.7)}
@ .rbt-p-ar{transform:rotate(91deg)}
@ .rbt-p-al{transform:rotate(-78deg)}
@ .rbt-a-torso{animation:rbt-shiver .1s linear infinite alternate}
@ .rbt-a-head{animation:rbt-shiver-head .13s linear infinite alternate}
@ .rbt-a-mouth{animation:rbt-chatter .16s linear infinite alternate}
@ .rbt-a-ant{animation:rbt-shiver-ant .12s linear infinite alternate}
@ .rbt-a-fl{animation:rbt-shiver-foot .4s ease-in-out infinite}
@ .rbt-a-fr{animation:rbt-shiver-foot .4s -.2s ease-in-out infinite}
@ .rbt-breath{animation:rbt-breath 2.4s ease-out infinite both}
@ .rbt-sn{animation:rbt-snow 5s linear infinite both}
@keyframes rbt-shiver{from{transform:translateX(-1.3px)}to{transform:translateX(1.3px)}}
@keyframes rbt-shiver-head{from{transform:rotate(-1.2deg)}to{transform:rotate(1.2deg)}}
@keyframes rbt-chatter{from{transform:translateY(-1px) scaleY(.7)}to{transform:translateY(1px) scaleY(1.2)}}
@keyframes rbt-shiver-ant{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}
@keyframes rbt-shiver-foot{0%,50%,to{transform:none}25%{transform:translateY(-3px)}}
@keyframes rbt-breath{0%,20%{transform:scale(.3);opacity:0}35%{opacity:.85}to{transform:translate(22px,-12px) scale(1.4);opacity:0}}
@keyframes rbt-snow{0%{transform:translate(0,-10px);opacity:0}10%,88%{opacity:1}35%{transform:translate(8px,66px)}70%{transform:translate(-4px,144px)}to{transform:translate(5px,212px);opacity:0}}
'''
S['anniversaire']='''
@ .rbt-e-happy,@ .rbt-m-grin,@ .rbt-hd-party,@ .rbt-pr-bday{opacity:1}'''+HOLD+'''
@ .rbt-p-ant{opacity:0}
@ .rbt-a-head{animation:rbt-blow-head 4s ease-in-out infinite}
@ .rbt-m-grin{animation:rbt-blow-grin 4s linear infinite}
@ .rbt-m-o{animation:rbt-blow-o 4s linear infinite}
@ .rbt-fire{animation:rbt-candle 4s linear infinite}
@ .rbt-fire path{animation:rbt-flicker-fire .3s ease-in-out infinite alternate}
@ .rbt-wisp{animation:rbt-wisp 4s ease-out infinite both}
@ .rbt-cf{animation:rbt-bday-confetti 4s linear infinite both}
@keyframes rbt-blow-head{0%,to{transform:rotate(-4deg)}22%{transform:rotate(4deg)}36%{transform:translateY(-3px)}44%,54%{transform:translateY(9px)}70%{transform:rotate(-4deg)}85%{transform:rotate(4deg)}}
@keyframes rbt-blow-grin{0%,33%,60%,to{opacity:1}36%,57%{opacity:0}}
@keyframes rbt-blow-o{0%,33%,60%,to{opacity:0}36%,57%{opacity:1}}
@keyframes rbt-candle{0%,46%,96%,to{opacity:1}50%,93%{opacity:0}}
@keyframes rbt-flicker-fire{from{transform:scale(.85,.9) rotate(-6deg)}to{transform:scale(1.05,1.15) rotate(6deg)}}
@keyframes rbt-wisp{0%,49%{transform:none;opacity:0}54%{opacity:.8}80%,to{transform:translateY(-22px) scale(1.4);opacity:0}}
@keyframes rbt-bday-confetti{0%,54%{transform:translateY(-8px);opacity:0}58%,88%{opacity:1}to{transform:translate(8px,190px) rotate(560deg);opacity:0}}
'''
def flakes(): return ''.join(f'<g transform="translate({x} 0)"><circle class="rbt-sn" style="animation-delay:{d}s" transform="translate(0 {y})" r="{q}" fill="#B4C1E6"/></g>' for x,y,q,d in FLAKES)
def confetti(): return ''.join(f'<g transform="translate({x} {y*.25-14:.0f})"><rect class="rbt-cf rbt-{c}" style="animation-delay:{-3.6-d*.18:.2f}s" transform="translate(0 {y*.7:.0f}) rotate({y*3%180})" x="-4" y="-2.5" width="8" height="5" rx="1.5"/></g>' for x,y,c,d in CONF)
SPIKE='M0 -9L3 -3L9 0L3 3L0 9L-3 3L-9 0L-3 -3Z'
P.update({'telecharger':'<g class="rbt-sw rbt-pr-dl"><rect class="rbt-screen" x="80" y="158" width="80" height="46" rx="9" stroke="#8794C2" stroke-width="3"/><path class="rbt-dl-arrow rbt-l rbt-l-accent" stroke-width="4.5" d="M120 165v13M113.5 172.5l6.5 6.5l6.5 -6.5"/><rect fill="#46527A" x="90" y="189" width="60" height="7" rx="3.5"/><rect class="rbt-dl-bar rbt-glow" style="transform-origin:90px 192px" x="90" y="189" width="60" height="7" rx="3.5"/></g>',
'alarme':'<g class="rbt-sw rbt-pr-clock"><g class="rbt-l rbt-l-accent" stroke-width="4"><path class="rbt-rg" d="M66 150q-7 9 -6 20M174 150q7 9 6 20"/><path class="rbt-rg rbt-rg2" d="M52 142q-11 14 -9 32M188 142q11 14 9 32"/></g><g class="rbt-a-clock" style="transform-origin:120px 182px"><path class="rbt-l rbt-l-limb" stroke-width="5" d="M105 202l-5 6M135 202l5 6M120 156v-6"/><circle class="rbt-limb" cx="102" cy="160" r="9"/><circle class="rbt-limb" cx="138" cy="160" r="9"/><circle class="rbt-accent" cx="120" cy="182" r="26"/><circle class="rbt-light" cx="120" cy="182" r="19"/><path class="rbt-l" stroke="#1E2943" stroke-width="4" d="M120 170v12l8 5"/></g></g>',
'proteger':f'<g class="rbt-sw rbt-pr-shield"><g transform="translate(22 172)"><path class="rbt-tl rbt-accent" d="{SPIKE}"/></g><g transform="translate(218 172)"><path class="rbt-tr rbt-accent" d="{SPIKE}"/></g><g class="rbt-a-shield" style="transform-origin:120px 182px"><path class="rbt-light" stroke="#5B6A97" stroke-width="3" d="M120 146q16 10 38 10q2 40 -38 57q-40 -17 -38 -57q22 0 38 -10z"/><path class="rbt-prop-f" d="M120 154q14 8 30 9q0 29 -30 42q-30 -13 -30 -42q16 -1 30 -9z"/><path class="rbt-l" stroke="#FFF6E3" stroke-width="4" d="M113 176v-4a7 7 0 0 1 14 0v4"/><rect class="rbt-light" x="108" y="175" width="24" height="18" rx="4"/><circle class="rbt-screen" cx="120" cy="184" r="3"/></g></g>',
'presenter':'<g class="rbt-sw rbt-pr-board"><path class="rbt-l" stroke="#8794C2" stroke-width="5" d="M178 112l-8 102M214 112l8 102"/><rect class="rbt-light" x="160" y="30" width="74" height="84" rx="8" stroke="#8794C2" stroke-width="4"/><rect class="rbt-g rbt-prop-f" style="transform-origin:180px 104px" x="173" y="80" width="13" height="24" rx="3"/><rect class="rbt-g rbt-g2 rbt-shell" style="transform-origin:197px 104px" x="191" y="64" width="13" height="40" rx="3"/><rect class="rbt-g rbt-g3 rbt-accent" style="transform-origin:215px 104px" x="209" y="46" width="13" height="58" rx="3"/></g>',
'arroser':'<g class="rbt-sw rbt-pr-plant"><g class="rbt-water" fill="#6FB7EA">'+''.join(f'<rect class="rbt-wd rbt-wd{i+1}" x="{198+i*6}" y="{158+i%2*3}" width="3.5" height="8" rx="1.7"/>' for i in range(3))+'</g><g transform="translate(5 0)"><g class="rbt-stem" style="transform-origin:206px 194px"><path class="rbt-l" stroke="#2FBF8A" stroke-width="4.5" d="M206 194v-24"/><path fill="#2FBF8A" d="M206 188q-14 1 -15 -10q13 -1 15 10zM206 183q13 0 14 -10q-13 -1 -14 10z"/></g><g class="rbt-flower" style="transform-origin:206px 166px"><g class="rbt-accent">'+''.join(f'<circle cx="{206+7*math.cos(a*1.2566-1.57):.1f}" cy="{166+7*math.sin(a*1.2566-1.57):.1f}" r="5.5"/>' for a in range(5))+'</g><circle fill="#FFE27A" cx="206" cy="166" r="4.5"/></g><path fill="#C9764A" d="M191 196h30l-4 18a4 4 0 0 1-4 3h-14a4 4 0 0 1-4-3z"/><rect fill="#DD8A5C" x="188" y="191" width="36" height="8" rx="3"/></g></g>',
'guitare':rising('tune',NOTE),
'froid':'<g class="rbt-sw rbt-pr-frost">'+flakes()+'<g transform="translate(146 118)"><circle class="rbt-breath" r="8" fill="#C3CDEB" opacity=".7"/></g></g>',
'anniversaire':'<g class="rbt-sw rbt-pr-bday">'+confetti()+''.join(f'<rect class="rbt-{c}" x="{x-2.5}" y="157" width="5" height="16" rx="2"/><g class="rbt-fire" transform="translate({x} 155)"><path class="rbt-accent" d="M0 -17q11 12 0 18q-11 -6 0 -18z"/><path fill="#FFE27A" d="M0 -8q5 6 0 9q-5 -3 0 -9z"/></g><g transform="translate({x} 150)"><circle class="rbt-wisp" r="3.5" fill="#9AA3BF" opacity="0"/></g>' for x,c in ((103,'prop-f'),(120,'glow'),(137,'prop-f')))+'<rect fill="#A9B5DA" x="76" y="203" width="88" height="6" rx="3"/><rect fill="#B5714B" x="86" y="172" width="68" height="32" rx="6"/><path class="rbt-light" d="M86 178a7 7 0 0 1 7-7h54a7 7 0 0 1 7 7v7q-5 7 -9.5 0q-5 8 -10 0q-5 7 -10 0q-5 8 -10 0q-5 7 -10 0q-5 8 -10 0q-4 6 -8.5 0z"/><rect class="rbt-accent" x="86" y="193" width="68" height="4"/></g>'})
HELD.update({'presenter':'<g class="rbt-sw rbt-pr-board"><path class="rbt-l" transform="rotate(30 174 184)" stroke="#B98352" stroke-width="5" d="M174 184h34"/></g>',
'cuisiner':'<g class="rbt-sw rbt-pr-pan"><g class="rbt-pan" style="transform-origin:174px 184px"><g transform="rotate(44 174 184)"><path class="rbt-l" stroke="#B98352" stroke-width="7" d="M172 184h28"/><g class="rbt-cake" style="transform-origin:226px 174px"><rect fill="#E9A24D" x="204" y="169" width="44" height="10" rx="5"/><rect fill="#FFE0A0" x="207" y="169" width="38" height="4.5" rx="2"/></g><path class="rbt-limb" d="M196 178h60q0 15 -13 15h-34q-13 0 -13 -15z"/></g></g></g>',
'arroser':'<g class="rbt-sw rbt-pr-plant"><g class="rbt-can" style="transform-origin:174px 184px"><g transform="rotate(76 174 184)"><path class="rbt-l rbt-l-limb" stroke-width="5" d="M162 198q0 -14 12 -14t14 14"/><path class="rbt-l rbt-l-prop" stroke-width="6" d="M188 212L206 192"/><path class="rbt-l rbt-l-prop" stroke-width="5" d="M201 187l11 10"/><rect class="rbt-prop-f" x="156" y="196" width="36" height="25" rx="6"/><rect class="rbt-light" x="156" y="204" width="36" height="5"/></g></g></g>'})
HEAD.update({'cuisiner':'<g class="rbt-sw rbt-hd-chef"><g style="transform-origin:120px 60px"><path fill="#fff" stroke="#A9B5DA" stroke-width="2.5" stroke-linejoin="round" d="M88 60V38a16 16 0 0 1 6 -31a28 24 0 0 1 52 0a16 16 0 0 1 6 31v22z"/><path fill="none" stroke="#A9B5DA" stroke-width="2.5" stroke-linecap="round" d="M88 50h64M108 40v-10M132 40v-10"/></g></g>',
'anniversaire':'<g class="rbt-sw rbt-hd-party"><path class="rbt-prop-f" d="M120 6L146 58Q120 66 94 58Z"/><path class="rbt-l" stroke="#FFF6E3" stroke-width="5" d="M112 26l17 5M104 42l33 9"/><circle class="rbt-accent" cx="120" cy="6" r="7.5"/></g>'})
# Accessoires devant le torse mais derrière les bras.
FRONT={'guitare':'<g class="rbt-sw rbt-ft-guitar"><g transform="rotate(-24 110 180)"><rect fill="#8A5A3C" x="124" y="175" width="66" height="10" rx="3"/><rect fill="#6E452C" x="186" y="172" width="17" height="16" rx="4"/><circle class="rbt-accent" cx="98" cy="180" r="24"/><circle class="rbt-accent" cx="124" cy="180" r="17"/><circle class="rbt-screen" cx="115" cy="180" r="8"/><rect fill="#8A5A3C" x="84" y="174" width="6" height="12" rx="2"/><path fill="none" stroke="#FFF6E3" stroke-width="1.5" d="M88 177.5h100M88 182.5h100"/></g></g>',
'froid':'<g class="rbt-sw rbt-ft-scarf"><path fill="#D9483C" d="M94 138l20 2l-3 38q-9 4 -17 0z"/><path class="rbt-l" stroke="#FFF6E3" stroke-width="4" d="M96 166l14 1"/><rect class="rbt-accent" x="80" y="126" width="80" height="19" rx="9.5"/><path class="rbt-l" stroke="#FFF6E3" stroke-width="4" d="M100 130l-3 11M121 130v11M141 130l3 11"/></g>'}
RAIN=((14,60,0),(30,120,-.3),(48,170,-.55),(22,180,-.15),(228,120,-.4),(214,170,-.1),(236,70,-.65),(44,80,-.7))
BACK['parapluie']='<g class="rbt-sw rbt-bk-umbrella"><g class="rbt-l rbt-l-prop" stroke-width="3.5">'+''.join(f'<path class="rbt-ra" style="animation-delay:{d}s" d="M{x} {y}v9"/>' for x,y,d in RAIN)+'</g><g class="rbt-umb" style="transform-origin:185px 126px"><path class="rbt-l" stroke="#B98352" stroke-width="5" d="M185 134L163 8"/><g transform="translate(12 4) scale(.93) rotate(-10 160 40)"><path class="rbt-accent" d="M72 46a84 52 0 0 1 168 0q-14 -11 -28 0q-14 -11 -28 0q-14 -11 -28 0q-14 -11 -28 0q-14 -11 -28 0q-14 -11 -28 0z"/><path fill="#fff" opacity=".28" d="M128 46Q130 10 156 -6Q182 10 184 46q-14 -11 -28 0q-14 -11 -28 0z"/></g></g></g>'
USE.update({'telecharger':('open','smile'),'alarme':('open','open'),'proteger':('angry','smile'),'presenter':('open','voice'),'cuisiner':('open','smile'),'arroser':('happy','smile'),'guitare':('happy','grin'),'parapluie':('open','smile'),'froid':('open','zig'),'anniversaire':('happy',('grin','o'))})
# --- Grammaire compacte -----------------------------------------------------
# act() décrit une action : visage, position des mains (coordonnées), mouvements et accessoires.
KF={'rot':'0%,to{transform:rotate(var(--a))}50%{transform:rotate(var(--b))}',
'mx':'0%,to{transform:translateX(var(--a))}50%{transform:translateX(var(--b))}',
'my':'0%,to{transform:translateY(var(--a))}50%{transform:translateY(var(--b))}',
'sc':'0%,to{transform:scale(var(--a))}50%{transform:scale(var(--b))}',
'sx':'0%,to{transform:scaleX(var(--a))}85%{transform:scaleX(var(--b))}',
'op':'0%,to{opacity:var(--a)}50%{opacity:var(--b)}',
'spin':'to{transform:rotate(var(--b))}',
'look':'0%,40%,to{transform:translateX(var(--a))}50%,90%{transform:translateX(var(--b))}',
'drift':'0%{transform:scale(.4);opacity:0}20%,65%{opacity:1}to{transform:translate(var(--a),var(--b)) scale(1.1);opacity:0}',
'fall':'0%{transform:translateY(-10px);opacity:0}10%,85%{opacity:1}to{transform:translate(var(--a),var(--b)) rotate(500deg);opacity:0}',
'pop':'0%,25%{transform:scale(0)}37%{transform:scale(1.2)}45%,92%{transform:scale(1)}to{transform:scale(0)}',
'flash':'0%,58%,78%,to{transform:scale(0);opacity:0}64%{transform:scale(1.2);opacity:1}',
'jump':'0%,25%,70%,to{transform:none}47%{transform:translateY(var(--a)) rotate(var(--b))}',
'throw':'0%,60%,to{transform:none}20%{transform:rotate(var(--a))}32%{transform:rotate(var(--b))}',
'breathe':'50%{transform:scale(1.015,.98)}','blink':'0%,91%,to{transform:none}95%{transform:scaleY(.08)}'}
KF['juggle']='0%{transform:translate(-58px,152px)}10%{transform:translate(-40px,80px)}25%{transform:translate(0,10px)}40%{transform:translate(40px,80px)}50%{transform:translate(58px,152px)}60%{transform:translate(40px,100px)}75%{transform:translate(0,36px)}90%{transform:translate(-40px,100px)}to{transform:translate(-58px,152px)}'
KF.update({'orbit':'0%{transform:translate(56px,0px)}12.5%{transform:translate(40px,11px)}25%{transform:translate(0px,15px)}37.5%{transform:translate(-40px,11px)}50%{transform:translate(-56px,0px)}62.5%{transform:translate(-40px,-11px)}75%{transform:translate(-0px,-15px)}87.5%{transform:translate(40px,-11px)}to{transform:translate(56px,0)}','eq':'0%,to{transform:scaleY(var(--a))}50%{transform:scaleY(var(--b))}',
'rope':'0%,to{transform:scaleY(1)}50%{transform:scaleY(-2.6)}',
'fly':'0%,28%{transform:scale(.6);opacity:0}32%{transform:none;opacity:1}75%{transform:translate(52px,-86px) rotate(-22deg);opacity:1}85%,to{transform:translate(64px,-112px) rotate(-26deg);opacity:0}',
'puff':'0%,38%{opacity:0}46%,60%{opacity:1}75%,to{opacity:0}',
'latch':'0%,20%,to{transform:translateY(-10px)}32%,92%{transform:none}',
'drain':'0%{transform:scale(1)}78%,95%{transform:scale(.05)}to{transform:scale(1)}',
'fill':'0%{transform:scaleY(.05)}78%,95%{transform:scaleY(1)}to{transform:scaleY(.05)}',
'flip':'0%,82%{transform:none}96%,to{transform:rotate(180deg)}',
'toss':'0%,28%{transform:none;opacity:0}30%{opacity:1}42%{transform:translate(28px,-34px) rotate(160deg)}56%{transform:translate(54px,6px) rotate(300deg);opacity:1}64%,to{transform:translate(55px,70px) rotate(360deg);opacity:0}',
'lid':'0%,34%,78%,to{transform:none}44%,64%{transform:rotate(58deg)}',
'launch':'0%,8%{transform:none}12%,20%,28%{transform:translateX(-1.5px)}16%,24%,32%{transform:translateX(1.5px)}62%{transform:translateY(-105px);opacity:1}76%,92%{transform:translateY(-165px);opacity:0}93%{transform:none;opacity:0}to{transform:none;opacity:1}',
'gaze':'0%,32%,92%,to{transform:translateY(4px)}65%,82%{transform:translateY(-9px)}',
'smoke':'0%,8%{transform:scale(.2);opacity:0}25%{opacity:.9}70%,to{transform:translate(var(--a),var(--b)) scale(1.6);opacity:0}',
'dart':'0%,28%{transform:translateX(-64px);opacity:0}30%{opacity:1}42%{transform:none}45%{transform:rotate(5deg)}48%,92%{transform:none;opacity:1}to{transform:none;opacity:0}',
'page':'0%,55%{transform:scaleY(1);opacity:1}72%{transform:scaleY(-.35);opacity:1}76%,96%{transform:scaleY(-.4);opacity:0}97%{transform:scaleY(1);opacity:0}to{transform:scaleY(1);opacity:1}'})
PARTS={'torso':'.rbt-a-torso','head':'.rbt-a-head','look':'.rbt-a-look','blink':'.rbt-a-blink','ant':'.rbt-a-ant','r':'.rbt-a-ar','l':'.rbt-a-al','hop':'.rbt-a-hop','shadow':'.rbt-shadow','mouth':'.rbt-a-mouth','fl':'.rbt-a-fl','fr':'.rbt-a-fr','bulb':'.rbt-bulb','led':'.rbt-led'}
UNIT={'rot':'deg','mx':'px','my':'px','look':'px','drift':'px','fall':'px','throw':'deg','spin':'deg','smoke':'px'}
RULES=[]; USED=set(); DESC=[]
def anim(k,t,a=0,b=0,d=0,e=None):
    name='rbt-'+k if k in('breathe','blink') else 'rbt-k-'+k
    USED.add(k); e=e or ('linear' if k in('spin','drift','fall','blink') else 'ease-in-out')
    u=UNIT.get(k,''); v=lambda x,u:f'{x}{u}' if isinstance(x,(int,float)) else x
    ub='deg' if k=='jump' else u; ua='px' if k=='jump' else 'deg' if k=='across' else u
    vs='' if k in('breathe','blink','pop','flash','rope','fly','puff','latch','drain','fill','flip','toss','lid','launch','gaze','dart','page','juggle','orbit') else f';--a:{v(a,ua)};--b:{v(b,ub)}'
    return f'animation:{name} {t}s {e} {f"{-d}s " if d else ""}infinite both{vs}'
def A(inner,k,t,a=0,b=0,o=None,d=0,e=None):
    """Anime un accessoire ; o est son pivot."""
    n=f'rbt-ID{len(RULES)}'; org=f';transform-origin:{o[0]}px {o[1]}px' if o else ''
    RULES.append(f'@ .{n}{{{anim(k,t,a,b,d,e)}{org}}}'); return f'<g class="{n}">{inner}</g>'
NAMED={'accent','glow','prop-f','shell','light','limb','screen','shade'}
def F(c): return f'class="rbt-{c}"' if c in NAMED else f'fill="{c}"'
def cir(x,y,r,c,m=''): return f'<circle {F(c)} cx="{x}" cy="{y}" r="{r}" {m}/>'
def box(x,y,w,h,r,c,m=''): return f'<rect {F(c)} x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" {m}/>'
def pth(d,c,m=''): return f'<path {F(c)} d="{d}" {m}/>'
def lin(d,c,w,m=''):
    s=f'class="rbt-l rbt-l-{c}"' if c in('accent','glow','prop','limb') else f'class="rbt-l" stroke="{c}"'
    return f'<path {s} stroke-width="{w}" d="{d}" {m}/>'
def at(x,y,g,k=1,r=0): return f'<g transform="translate({x} {y}){f" rotate({r})" if r else ""}{f" scale({k})" if k!=1 else ""}">{g}</g>'
def up(g,t=2.4,pts=((26,72,1),(214,64,.9),(44,34,.7),(202,112,.75))): return ''.join(at(x,y,A(g,'drift',t,5,-34,d=i*t/4),k) for i,(x,y,k) in enumerate(pts))
def reach(x,y,side):
    sx,rest=(156,62.1) if side=='r' else (84,117.9)
    s=math.hypot(x-sx,y-150)/38.47; R=(math.degrees(math.atan2(y-150,x-sx))-rest+180)%360-180
    assert .4<s<1.45,(x,y,s); return round(R,1),round(s,2)
def act(id,label,title,desc,eyes,face,r=None,l=None,held='',heldl='',P_='',back='',head_='',front='',torso_='',pose={},css='',sit=False,shift=0,**an):
    global RULES
    vis=','.join(f'@ .rbt-e-{e}' for e in (eyes if isinstance(eyes,tuple) else (eyes,)))+(f',@ .rbt-m-{face}' if face!='none' else '')+f',@ .rbt-x-{id}{{opacity:1}}'
    out=[vis]; pose=dict(pose)
    if sit: pose.setdefault('torso','translateY(11px)'); pose.update(fl='translateX(-9px)',fr='translateX(9px)')
    if shift: out.append(f'@ .rbt-a-hop,@ .rbt-shadow{{transform:translateX({shift}px)}}')
    if pose.pop('noant',0): out.append('@ .rbt-p-ant{opacity:0}')
    grip={}
    for side,p,cls,art,hx in (('r',r,'ar',held,174),('l',l,'al',heldl,66)):
        R,s=reach(*p,side) if p else (0,1)
        if p: out.append(f'@ .rbt-p-{cls}{{transform:rotate({R}deg) scale({s})}}')
        if art: grip[side]=f'<g transform="translate({hx} 184) rotate({-R}) scale({1/s:.2f})">{art}</g>'
    for k,v in pose.items(): out.append(f'@ .rbt-p-{k}{{transform:{v}}}')
    an.setdefault('torso',('breathe',2.8)); an.setdefault('ant',('rot',2.8,-4,5))
    if 'open' in eyes: an.setdefault('blink',('blink',3.4))
    for k,v in an.items():
        if v: out.append(f'@ {PARTS[k]}{{{anim(*v)}}}')
    fix=lambda g:g.replace('rbt-ID',f'rbt-{id}-')
    out+=[fix(x) for x in RULES]; txt='\n'.join(out)+css
    for k in KF:
        n='rbt-'+k if k in('breathe','blink') else 'rbt-k-'+k
        if f'animation:{n} ' in txt: txt+=f'\n@keyframes {n}{{{KF[k]}}}'
    S[id]=txt+'\n'; RULES=[]
    for D,g in ((P,P_),(BACK,back),(HELD,grip.get('r')),(HELD_L,grip.get('l')),(HEAD,head_),(FRONT,front),(TORSO,torso_)):
        if g: D[id]=f'<g class="rbt-sw rbt-x-{id}">{fix(g)}</g>'
    STATES[id]=title; LABELS[id]=label; USE[id]=(eyes,face); DESC.append((label,id,desc))
EYES.update({'half':f'<g class="rbt-sw rbt-e-half rbt-glow">{PAIR}'+LID.format('M88 80H152V94H88Z')+'</g>',
'puppy':'<g class="rbt-sw rbt-e-puppy">'+''.join(cir(x,93,12,'glow')+cir(x,94,7,'screen')+cir(x-3,90,3.5,'#fff')+cir(x+3,97,1.8,'#fff') for x in(99,141))+'</g>',
'spiral':'<g class="rbt-sw rbt-e-spiral">'+''.join(f'<g transform="translate({x} 93)"><path class="rbt-spi rbt-l rbt-l-glow" stroke-width="3" d="M0 0a2.5 2.5 0 0 1 5 0a5 5 0 0 1 -10 0a7.5 7.5 0 0 1 15 0a10 10 0 0 1 -18 5"/></g>' for x in(99,141))+'</g>',
'star':'<g class="rbt-sw rbt-e-star rbt-glow">'+''.join(f'<path transform="translate({x} 93)" d="M0 -13L3.8 -4.5L13 -3.8L6 2.2L8 11.5L0 6.5L-8 11.5L-6 2.2L-13 -3.8L-3.8 -4.5Z"/>' for x in(99,141))+'</g>'})
M.update({'yawn':'<ellipse class="rbt-sw rbt-m-yawn rbt-accent" cx="120" cy="108" rx="10" ry="9"/>','kiss':'<path class="rbt-sw rbt-m-kiss rbt-l rbt-l-accent" stroke-width="4" d="M117 104q7 0 3 5q6 2 -3 6"/>',
'tongue':'<g class="rbt-sw rbt-m-tongue"><path class="rbt-l rbt-l-glow" stroke-width="3.5" d="M111 106q9 6 18 0"/><path class="rbt-accent" d="M119 109.5h9v4a4.5 4.5 0 0 1 -9 0z"/></g>'})
BLUSH=cir(84,107,6.5,'accent','opacity=".55"')+cir(156,107,6.5,'accent','opacity=".55"')
GOLD='#FFC93D'; NAVY='#33406B'; STEEL='#A9B5DA'; WOOD='#B98352'; BLUE='#6FB7EA'; GREEN='#2FBF8A'; ORANGE='#E8702A'
HEARTP=pth(HEART,'accent'); NT=NOTE
HR,HL=(161,182),(79,182)   # mains de part et d'autre d'un objet tenu devant soi
def check(x,y,t=3): return A(cir(x,y,13,GREEN)+lin(f'M{x-6} {y}l4.5 5l8 -9','#fff',4),'pop',t,o=(x,y))
def conf(t=2.4): return ''.join(at(x,0,A(box(-4,-2.5,8,5,1.5,c),'fall',t,8,205,d=-d)) for x,y,c,d in CONF)
# --- Émotions et gestes -----------------------------------------------------
act('timide','Timide','Robot timide','joues roses, regarde ses pieds','open','smile',r=(127,180),l=(113,180),head_=BLUSH,pose={'eyes':'translate(-6px,6px) scaleY(.75)','head':'rotate(-8deg)'},torso=('rot',3,-3,3),fl=('rot',1.5,0,-14),head=('rot',3,-2,3))
act('fier','Fier','Robot fier','bombe le torse, médaille d\'or','happy','grin',r=(163,181),l=(77,181),pose={'head':'translateY(-3px) rotate(-4deg)'},torso=('sc',2.4,1,1.05),front=lin('M110 142L118 160M130 142L122 160','accent',6)+cir(120,167,12,GOLD,'stroke="#EE9328" stroke-width="2.5"')+at(120,167,STAR,.55),P_=up(STAR))
act('bailler','Bâiller','Robot qui bâille','s\'étire, grand bâillement','closed','yawn',r=(188,118),l=(52,118),mouth=('sc',4,.3,1.25),head=('rot',4,4,-7),torso=('sc',4,1,1.04))
Q=lin('M-6 -6a6.5 6.5 0 1 1 9 6q-3 1.5 -3 5M0 12v.1','prop',4.5)
# Les mouvements de bras passent par mr / ml (r et l donnent la position des mains).
_act=act
def act(*a,mr=None,ml=None,**k):
    c=k.pop('css','')
    for sel,v in (('ar',mr),('al',ml)):
        if v: c+=f'\n@ .rbt-a-{sel}{{{anim(*v)}}}'
    _act(*a,css=c,**k)
act('perplexe','Perplexe','Robot perplexe','hausse les épaules, « ? »','open','side',r=(193,142),l=(47,142),P_=up(Q,3),head=('rot',3,-8,8),mr=('rot',3,6,-8),ml=('rot',3,-6,8),look=('look',3,-5,5))
rays=''.join(lin('M0 -23v-7',GOLD,4,f'transform="rotate({a})"') for a in(-120,-60,0,60,120))
act('idee','Idée','Robot qui a une idée','ampoule qui s\'allume, doigt levé','open','grin',r=(192,128),l=(62,180),held=box(-4.5,-22,9,20,4.5,'shell','stroke="#EE9328" stroke-width="2"'),pose={'eyes':'translate(3px,-4px)'},hop=('jump',2.4,-9,0),mr=('rot',2.4,8,-8),
 P_=at(207,34,A(cir(0,0,17,'#FFE27A','stroke="#EE9328" stroke-width="2"')+box(-7,15,14,10,3,'#8794C2')+lin('M-5 3l5 -6l5 6v10','#EE9328',2.5),'op',2.4,.35,1)+A(rays,'op',2.4,0,1)))
ghost=pth('M-18 24V-4a18 20 0 0 1 36 0V24q-5 -7 -9 0q-5 -7 -9 0q-5 -7 -9 0q-5 -7 -9 0z','#F4F6FF','stroke="#A9B5DA" stroke-width="2.5"')+cir(-6,-4,3,'screen')+cir(6,-4,3,'screen')+cir(0,6,3.5,'screen')
act('peur','Peur','Robot effrayé','tremble devant un petit fantôme','open','zig',r=(163,122),l=(77,122),shift=-22,pose={'eyes':'translateX(6px) scale(1.12)'},torso=('mx',.12,-1.2,1.2),ant=('rot',.2,-6,6),P_=at(208,82,A(ghost,'my',2.4,8,-10)))
act('ennui','Ennui','Robot qui s\'ennuie','soupire, tête dans la main','half','flat',r=(165,130),l=(72,184),pose={'head':'translateY(3px) rotate(12deg)','ant':'rotate(24deg)'},look=('look',5,-6,6),torso=('sc',5,1,.98),fl=('rot',.9,0,-14),head=('rot',5,0,2),P_=''.join(A(cir(200+i*13,44,4,'prop-f'),'op',2.4,.1,1,d=2-i*.35) for i in range(3)))
act('calin','Câlin','Robot qui veut un câlin','ouvre grand les bras','happy','smile',r=(195,146),l=(45,146),head_=BLUSH,mr=('rot',1.8,-16,14),ml=('rot',1.8,16,-14),torso=('rot',1.8,-3,3),P_=up(HEARTP))
act('applaudir','Applaudir','Robot qui applaudit','bat des mains','happy','grin',r=(131,164),l=(109,164),mr=('rot',.36,-26,2),ml=('rot',.36,26,-2),head=('rot',1.4,-4,4),hop=('my',.72,0,-3),P_=''.join(A(lin(d,'accent',4.5),'op',.36,1,0) for d in('M94 146l-9 -7M146 146l9 -7',))+up(STAR,2,((30,90,.8),(210,84,.8))))
spk=pth('M-14 -5h7l9 -8v26l-9 -8h-7z','prop-f')
act('silence','Silence','Robot qui demande le silence','doigt sur la bouche','half','o',r=(131,135),l=(64,182),held=box(-15,-30,9,25,4.5,'shell','stroke="#EE9328" stroke-width="2"'),head=('rot',2.8,-3,3),mr=('rot',1.4,-3,3),P_=at(206,38,A(spk+lin('M9 -6l12 12M21 -6l-12 12','accent',4),'sc',1.4,1,1.1)))
act('malade','Malade','Robot malade','thermomètre et poche de glace','half','zig',r=(158,186),l=(82,186),sit=True,pose={'noant':1,'head':'translateY(3px) rotate(5deg)'},head_=BLUSH+pth('M92 58q-6 -30 26 -32q34 0 30 32q-28 8 -56 0z','#8CCBF2')+box(110,17,20,11,4,NAVY)+lin('M104 40q8 -6 16 -3','#fff',3.5)+lin('M126 113L156 125','#fff',7)+lin('M126 113L144 120','accent',3),torso=('sc',3.4,1,1.03),head=('rot',3.4,-3,3))
orbit=''.join(at(120,46,A(at(0,0,STAR,.75),'orbit',2.5,d=i*.5,e='linear')) for i in range(5))
act('etourdi','Étourdi','Robot étourdi','yeux en spirale, étoiles qui tournent','spiral','zig',r=(180,178),l=(60,178),head=('rot',1.8,-9,9),torso=('rot',1.8,6,-6),mr=('rot',1.8,-12,12),ml=('rot',1.8,-12,12),P_=orbit,css='\n@ .rbt-spi{animation:rbt-k-spin 1.2s linear infinite;--b:360deg}')
act('depite','Dépité','Robot dépité','se cache le visage dans la main','closed','frown',r=(139,103),l=(70,184),pose={'head':'translateY(6px) rotate(6deg)','ant':'rotate(30deg)'},head=('rot',2.4,-3,3),mr=('rot',2.4,-2,2),torso=('sc',3,1,.97),P_=at(58,58,A(pth(TEAR,'#8CCBF2'),'drift',2,0,26),1.4))
act('supplier','Supplier','Robot qui supplie','grands yeux, mains jointes','puppy','frown',r=(124,164),l=(116,164),pose={'torso':'translateY(6px)','head':'rotate(-6deg)','ant':'rotate(-26deg)'},mr=('rot',.7,-4,5),ml=('rot',.7,4,-5),head=('rot',2.8,-3,4))
shades=lin('M78 84h84',NAVY,5)+''.join(pth(f'M{x} 82h34v9q-2 14 -17 14t-17 -14z',NAVY,'stroke="#FF6B5E" stroke-width="3"')+lin(f'M{x+8} 88l7 9','#fff',3,'opacity=".7"') for x in(82,124))
act('cool','Cool','Robot cool','lunettes de soleil, bras croisés','none','side',r=(116,168),l=(121,175),head_=A(shades,'my',4,0,-3),head=('rot',2,-5,5),fr=('rot',1,0,14),P_=A(at(172,74,STAR,1.1),'flash',4,o=(172,74)))
act('bisou','Bisou','Robot qui envoie un bisou','souffle un cœur','wink','kiss',r=(150,128),l=(64,182),head_=BLUSH,head=('rot',2.4,-3,6),mr=('rot',2.4,-8,24),P_=''.join(at(172,112+i*8,A(HEARTP,'drift',2.4,46,-44-i*12,d=i*.8),1.1-i*.2) for i in range(3)))
# --- Costumes et métiers ----------------------------------------------------
hat=pth('M62 62Q66 20 120 14Q174 20 178 62Q120 38 62 62Z',NAVY)+lin('M66 58Q120 36 174 58',GOLD,3.5)+cir(120,32,8,'light')+box(115,38,10,6,2,'light')+cir(117,32,2,'screen')+cir(123,32,2,'screen')
act('pirate','Pirate','Robot pirate','tricorne, cache-œil et sabre','open','grin',r=(190,146),l=(66,180),pose={'noant':1},head_=hat+lin('M66 74L172 104',NAVY,4)+cir(100,92,13,NAVY,'stroke="#5B6A97" stroke-width="2"'),held=lin('M0 -8Q16 -40 4 -68',STEEL,8)+lin('M-10 -8h20',GOLD,6)+lin('M0 -4v12',WOOD,6),mr=('rot',1.4,-14,16),torso=('rot',1.4,-3,3))
wrap=f'<path fill="{NAVY}" fill-rule="evenodd" d="M97 53h46a36 36 0 0 1 36 36v10a36 36 0 0 1 -36 36H97a36 36 0 0 1 -36 -36V89a36 36 0 0 1 36 -36zM86 76a10 10 0 0 0 -10 10v12a10 10 0 0 0 10 10h68a10 10 0 0 0 10 -10V86a10 10 0 0 0 -10 -10z"/>'
shur=pth('M0 -12L3.5 -3.5L12 0L3.5 3.5L0 12L-3.5 3.5L-12 0L-3.5 -3.5Z','#8794C2')+cir(0,0,2.5,'screen')
act('ninja','Ninja','Robot ninja','cagoule, sabre au dos, shurikens','angry','none',r=(188,150),l=(110,170),pose={'noant':1,'torso':'rotate(-4deg)'},torso_=lin('M60 118L170 196',STEEL,6)+lin('M44 107L66 122',NAVY,8),head_=wrap+A(pth('M64 66L40 56L46 68L36 80L64 74Z','accent'),'rot',.6,-6,8,(64,70)),mr=('throw',1.2,-50,10),P_=''.join(at(182,146,A(A(shur,'spin',.4,0,360),'drift',1.2,50,y,d=d)) for y,d in((-14,.75),(4,.15))))
cape=pth('M92 136h56q26 34 40 66q-20 10 -34 0q-17 10 -34 0q-17 10 -34 0q-14 10 -34 0q14 -32 40 -66z','#D9483C')
act('super-heros','Super-héros','Robot super-héros','cape au vent, poing levé','open','smile',r=(184,112),l=(76,182),torso_=A(cape,'rot',.9,-4,5,(120,136)),front=pth('M120 149l20 10l-20 24l-20 -24z',GOLD,'stroke="#D9483C" stroke-width="3" stroke-linejoin="round"')+pth('M121 155l-8 11h6l-2 9l9 -12h-6z','#D9483C'),hop=('my',2,-6,-15),shadow=('sc',2,.85,.68),fl=('rot',1,-6,8),fr=('rot',1,8,-6),head=('rot',2,-3,4),pose={'torso':'rotate(5deg)'})
stars=''.join(A(at(x,y,STAR,k),'op',2.2,.15,1,d=d) for x,y,k,d in((22,30,.7,0),(38,120,.5,.6),(216,130,.6,1.1),(20,190,.5,1.5),(224,190,.4,.3)))
planet=cir(206,20,14,'#E98F6B')+lin('M184 27Q206 32 228 12','#FFE27A',4)
act('astronaute','Astronaute','Robot astronaute','flotte en apesanteur','open','smile',r=(192,140),l=(50,164),pose={'noant':1},back=stars+planet,torso_=box(76,136,88,54,14,STEEL),head_=cir(120,92,74,'#BFD4FF','opacity=".2"')+cir(120,92,74,'none','stroke="#A9B5DA" stroke-width="5"')+lin('M68 66Q78 44 98 34','#fff',6,'opacity=".8"'),hop=('my',4,-4,-13),shadow=('sc',4,.75,.6),torso=('rot',5,-7,7),mr=('rot',3,-10,14),ml=('rot',3.4,-12,10),fl=('rot',2.6,-8,10),fr=('rot',2.2,8,-8))
crown=pth('M80 60L74 22L98 40L120 12L142 40L166 22L160 60Q120 70 80 60Z',GOLD,'stroke="#EE9328" stroke-width="2.5" stroke-linejoin="round"')+cir(120,48,5,'accent')+cir(97,50,4,'glow')+cir(143,50,4,'glow')
act('roi','Roi','Robot roi','couronne, sceptre et cape','half','smile',r=(187,158),l=(66,182),pose={'noant':1,'head':'rotate(-3deg)'},head_=crown,torso_=pth('M90 136h60l24 70H66z','#8C3FA0')+pth('M66 200h108v9H66z','#fff','stroke="#A9B5DA" stroke-width="1.5"'),held=lin('M0 46V-30',GOLD,6)+cir(0,-38,10,'accent','stroke="#FFC93D" stroke-width="3.5"'),mr=('rot',3,-3,4),P_=A(at(196,86,STAR,.9),'flash',3,o=(196,86)))
bat=pth('M0 -3q4 -9 6 -3q8 -6 16 2q-8 0 -9 6q-6 -3 -9 3l-4 3l-4 -3q-3 -6 -9 -3q-1 -6 -9 -6q8 -8 16 -2q2 -6 6 3z','#6B4FA0')
act('halloween','Halloween','Robot d\'Halloween','chapeau de sorcière et citrouille','wink','grin',r=HR,l=HL,pose={'noant':1},head_=pth('M88 58Q104 8 142 -4Q134 14 152 58Z','#6B4FA0')+pth('M91 48Q120 56 149 48L152 59H87Z',ORANGE)+'<ellipse fill="#573E87" cx="120" cy="60" rx="58" ry="8"/>',P_=''.join(at(x,y,A(A(bat,'sc',.5,1,.7),'my',2,-6,8,d=d)) for x,y,d in((30,56,0),(212,42,1)))+A('<ellipse fill="#C95A1E" cx="102" cy="184" rx="18" ry="20"/><ellipse fill="#C95A1E" cx="138" cy="184" rx="18" ry="20"/><ellipse fill="#E8702A" cx="120" cy="184" rx="21" ry="22"/>'+lin('M120 163q0 -8 7 -10',GREEN,6)+A(pth('M102 178l7 -9l6 9zM125 178l6 -9l7 9zM101 187h38q-4 11 -9 9l-3 -5l-5 6l-5 -6l-5 5q-8 2 -11 -9z','#FFE27A'),'op',.7,1,.55),'rot',2,-3,3,(120,204)))
flask=pth('M-6 -34h12v12l15 26a6 6 0 0 1 -5 9h-32a6 6 0 0 1 -5 -9l15 -26z','#DCE8FF','opacity=".9" stroke="#8794C2" stroke-width="2.5"')+pth('M-13 -7h26l7 11a5 5 0 0 1 -4 7h-32a5 5 0 0 1 -4 -7z',GREEN)
act('scientifique','Scientifique','Robot scientifique','fiole qui bouillonne','open','o',r=(190,156),l=(56,172),head_=lin('M64 84h112',NAVY,6)+''.join(cir(x,93,17,'none',f'stroke="{STEEL}" stroke-width="5"') for x in(99,141)),held=flask,heldl=box(-5,-34,10,38,5,'#DCE8FF','stroke="#8794C2" stroke-width="2"')+box(-4,-14,8,17,4,'accent'),pose={'eyes':'translateX(4px)'},mr=('rot',.8,-5,7),ml=('rot',2,-5,5),P_=''.join(at(190+x,120,A(cir(0,0,r,GREEN,'opacity=".75"'),'drift',1.8,x,-52,d=d)) for x,r,d in((-6,5,0),(4,7,.6),(9,4,1.2))))
flame=lambda x,y,k:at(x,y,A(pth('M0 0q-17 -3 -15 -19q2 -11 9 -18q0 7 5 9q0 -14 9 -21q-1 12 7 21q7 12 0 21q-5 8 -15 7z','accent')+pth('M1 -1q-9 -2 -8 -12q3 -7 8 -13q8 9 8 16q-1 8 -8 9z','#FFC93D'),'sc',.4,.9,1.1),k)
act('pompier','Pompier','Robot pompier','casque, lance à eau, petit feu','open','side',r=(180,152),l=(120,176),shift=-34,pose={'eyes':'translateX(7px)'},head_=pth('M74 62a46 36 0 0 1 92 0z','#D9483C')+box(58,57,124,9,4.5,'#B93A30')+pth('M120 30l12 6v10q-2 9 -12 13q-10 -4 -12 -13V36z',GOLD),held=lin('M-44 24Q-20 14 0 0','#D9483C',7)+lin('M0 0l18 4','#8794C2',10),mr=('rot',.3,-2,2),P_=flame(214,217,1)+''.join(at(172,150,A(cir(0,0,4.5,BLUE),'drift',.9,42,38+i*4,d=i*.18)) for i in range(5)))
easel=lin('M176 118l-10 98M218 118l10 98',WOOD,5)+box(162,42,70,80,4,'#fff',f'stroke="{WOOD}" stroke-width="4"')
act('peindre','Peindre','Robot peintre','béret, palette et chevalet','open','side',r=(182,122),l=(66,172),shift=-34,pose={'noant':1,'eyes':'translateX(6px)'},head_='<ellipse class="rbt-accent" cx="112" cy="50" rx="50" ry="17" transform="rotate(-8 112 50)"/>'+lin('M112 34v-8','accent',6),held=lin('M-10 16L10 -14',WOOD,5)+lin('M10 -14l5 -7','accent',7),heldl='<ellipse fill="#B98352" cx="-6" cy="-6" rx="21" ry="15"/>'+cir(-16,-9,4,'accent')+cir(-7,-14,4,GOLD)+cir(4,-11,4,GREEN),mr=('rot',1,-6,9),P_=easel+''.join(A(lin(d,c,8),'sx',5,.05,1,(172,60)) for d,c in(('M175 104Q190 86 222 102',GREEN),('M176 78q14 -10 26 -2',BLUE)))+A(cir(212,64,9,GOLD),'pop',5,o=(212,64)))
act('servir','Servir','Robot serveur','plateau et cloche, nœud papillon','happy','smile',r=(190,138),l=(108,168),front=pth('M120 146l-15 -9v18zM120 146l15 -9v18z','#D9483C')+cir(120,146,4,'#B93A30'),held='<ellipse fill="#8794C2" cx="8" cy="-12" rx="34" ry="5"/>'+at(8,-14,A(pth('M-23 0a23 21 0 0 1 46 0z',STEEL)+cir(0,-23,4,'#8794C2')+lin('M-13 -7q3 -7 9 -9','#fff',3),'my',2.8,0,-12)),torso=('rot',2.8,0,5),head=('rot',2.8,-2,5))
act('diplome','Diplôme','Robot diplômé','toque carrée et confettis','star','grin',r=(188,126),l=(56,140),pose={'noant':1},head_=pth('M88 46h64v16q-32 9 -64 0z','#46527A')+pth('M120 20L182 40L120 60L58 40Z',NAVY)+A(lin('M120 40L168 48V66',GOLD,3.5)+cir(168,69,5,GOLD),'rot',1.2,-3,4,(120,40)),held=at(0,-6,box(-24,-7,48,14,7,'light',f'stroke="{STEEL}" stroke-width="2"')+box(-4,-8,8,16,2,'accent'),1,-20),hop=('my',.8,0,-9),mr=('rot',.8,-8,8),ml=('rot',.8,8,-8),P_=conf())
# --- Loisirs et sports ------------------------------------------------------
wheels=''.join(cir(x,221,5,NAVY)+cir(x,221,2,'#fff') for x in(92,148))
act('skate','Skate','Robot en skate','roule et tente un ollie','open','grin',r=(194,142),l=(46,142),pose={'eyes':'translateX(5px)','torso':'rotate(4deg)'},hop=('jump',2.4,-24,-12),shadow=('sc',2.4,1,.8),css='\n@ .rbt-a-hop{transform-origin:120px 216px}',mr=('rot',2.4,8,-22),ml=('rot',2.4,-8,22),P_=A(lin('M70 210q6 6 16 6h68q10 0 16 -6','accent',6)+wheels,'jump',2.4,-24,-12,(120,216)),back=''.join(A(lin(f'M{x} {y}h24','prop',4.5),'mx',.8,14,-10,d=d) for x,y,d in((16,90,0),(10,130,.3),(18,180,.5))))
wave='M-60 206q15 -14 30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0V236H-60z'
act('surf','Surf','Robot qui surfe','en équilibre sur la vague','happy','grin',r=(194,140),l=(46,150),hop=('my',2,-16,-24),css='\n@ .rbt-shadow{opacity:0}',torso=('rot',2,-7,7),mr=('rot',2,-14,14),ml=('rot',2,-14,14),back=cir(206,24,15,GOLD),P_=A('<ellipse class="rbt-glow" cx="120" cy="222" rx="72" ry="7"/>'+lin('M64 222h112','accent',3),'my',2,-16,-24)+'<svg x="0" y="-14" width="240" height="240" viewBox="0 -14 240 240">'+A(pth(wave,BLUE),'mx',2.4,-28,28)+A(pth(wave,'#4E9AD4','transform="translate(0 10)"'),'mx',1.9,20,-24)+'</svg>')
bball=cir(0,0,16,ORANGE)+lin('M-16 0h32M0 -16v32M-11 -11q9 11 0 22M11 -11q-9 11 0 22','#7A3412',2)
act('basket','Basket','Robot basketteur','dribble','open','smile',r=(188,164),l=(58,174),shift=-14,pose={'eyes':'translate(6px,4px)'},mr=('rot',.6,12,-12),torso=('my',.6,2,-1),head=('rot',1.2,2,6),head_=pth('M80 58Q120 48 160 58L170 69Q120 59 70 69Z','accent'),P_=at(184,202,A(bball,'my',.6,0,-24)))
fball=cir(0,0,15,'#fff',f'stroke="{NAVY}" stroke-width="2.5"')+pth('M0 -6l6 4l-2 7h-8l-2 -7z',NAVY)+lin('M0 -6v-8M6 -2l7 -3M4 5l5 6M-4 5l-5 6M-6 -2l-7 -3',NAVY,2)
act('football','Football','Robot footballeur','jongle du pied','open','smile',r=(190,150),l=(50,150),shift=-14,pose={'eyes':'translate(6px,4px)'},look=('my',1,3,-7),fr=('rot',1,-34,0),mr=('rot',1,-8,8),ml=('rot',1,8,-8),torso=('rot',1,-4,1),P_=at(166,194,A(A(fball,'spin',2,0,360),'my',1,0,-74)))
act('jongler','Jongler','Robot jongleur','trois balles en l\'air','open','o',r=(178,166),l=(62,166),pose={'eyes':'translateY(-5px)'},mr=('rot',.6,8,-12),ml=('rot',.6,12,-8),look=('mx',1.2,-6,6),P_=''.join(at(120,0,A(cir(0,0,10,c,'stroke="#fff" stroke-width="2"'),'juggle',1.8,d=i*.6,e='linear')) for i,c in enumerate(('accent',GREEN,'prop-f'))))
fish=pth('M-12 0q10 -11 22 0l8 -7v14l-8 -7q-12 11 -22 0z',ORANGE)+cir(-5,-2,1.8,'screen')
act('pecher','Pêcher','Robot qui pêche','bob, canne à pêche, ça mord','open','smile',r=(176,164),l=(112,182),shift=-34,pose={'noant':1,'eyes':'translate(6px,3px)'},head_=pth('M82 58q4 -32 38 -32t38 32z',GREEN)+pth('M68 60q52 -14 104 0q-10 8 -52 6t-52 -6z','#27A677'),held=lin('M-10 14Q18 -20 66 -64',WOOD,4.5)+lin('M66 -64V26','#8794C2',1.8)+cir(66,30,5,'accent'),mr=('throw',3.6,3,-9),P_='<ellipse fill="#6FB7EA" cx="206" cy="212" rx="32" ry="9"/>'+'<ellipse fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="2" cx="206" cy="211" rx="15" ry="4"/>'+at(222,206,A(at(0,0,fish,1,70),'jump',3.6,-38,-120)))
act('ecrire','Écrire','Robot qui écrit','prend des notes au crayon','open','side',r=(146,172),l=(90,190),pose={'eyes':'translateY(6px) scaleY(.75)','head':'translateY(3px)'},look=('mx',1.2,-4,4),front=box(92,154,56,52,5,WOOD)+box(97,160,46,42,2,'#fff')+box(111,150,18,8,3,'#8794C2')+''.join(A(lin(f'M103 {y}h{w}','prop',3.5),'sx',4,.02,1,(103,y),d=d) for y,w,d in((169,30,0),(178,33,.2),(187,24,.4))),held=lin('M-10 12L8 -14',GOLD,6)+lin('M-13 16l3 -4','#33406B',4)+lin('M8 -14l2 -3','accent',6),mr=('rot',.5,-5,7))
mic=lin('M0 14L-7 -8','#46527A',8)+cir(-10,-15,9,'#8794C2')+lin('M-17 -10l13 -4','#46527A',3)
act('chanter','Chanter','Robot qui chante','micro et notes de musique','happy','laugh',r=(146,133),l=(48,138),held=mic,mouth=('sc',.7,.6,1.1),head=('rot',1.4,-7,5),torso=('rot',2.8,-4,4),ml=('rot',2.8,-18,14),P_=up(NT))
cym=lambda x,k:lin(f'M{x} 158V214','#8794C2',4)+A(f'<ellipse fill="{GOLD}" cx="{x}" cy="156" rx="22" ry="5"/>','rot',.4,-7*k,9*k,(x,156))
act('batterie','Batterie','Robot batteur','joue de la batterie','happy','grin',r=(172,161),l=(68,161),held=lin('M0 0L-18 20',WOOD,4.5),heldl=lin('M0 0L18 20',WOOD,4.5),mr=('rot',.36,-34,6),ml=('rot',.36,-6,34),head=('rot',.72,-6,6),hop=('my',.36,0,-2),back=cym(26,1)+cym(214,-1),P_=''.join(box(x,184,36,20,4,'accent')+box(x-1,181,38,5,2.5,'light',f'stroke="{STEEL}"') for x in(62,142))+A(cir(120,200,22,'accent')+cir(120,200,17,'light'),'sc',.72,1,1.06,(120,200))+up(NT,2,((22,70,.8),(214,60,.9))))
cans=lin('M56 92C56 8 184 8 184 92',NAVY,8)+box(42,76,20,36,9,'accent')+box(178,76,20,36,9,'accent')
act('casque','Musique','Robot qui écoute de la musique','casque audio, égaliseur','closed','smile',r=(190,116),l=(62,182),pose={'noant':1},head_=cans,head=('rot',1,-6,6),torso=('rot',2,-3,3),fr=('rot',.5,0,14),P_=''.join(A(box(x,172,7,36,3.5,c),'eq',t,.2,1,(0,208),d=d) for x,c,t,d in((10,'prop-f',.7,0),(20,'accent',.5,.2),(30,'glow',.6,.1),(204,'glow',.55,.1),(214,'accent',.75,.3),(224,'prop-f',.5,0)))+up(NT,2.4,((28,72,.9),(212,58,.9))))
act('ballon','Ballon','Robot qui s\'envole avec un ballon','emporté par un ballon rouge','open','grin',r=(182,122),l=(54,172),pose={'eyes':'translate(4px,-5px)','torso':'rotate(-5deg)'},held=lin('M0 0Q14 -26 14 -50','#8794C2',2.5)+pth('M14 -96a21 24 0 0 1 4 46h-8a21 24 0 0 1 4 -46z','accent')+pth('M9 -46l5 -6l5 6z','#D9483C')+lin('M4 -82q3 -7 9 -8','#fff',3.5),hop=('my',4,-2,-14),shadow=('sc',4,.8,.6),torso=('rot',4,-5,5),fl=('rot',1.4,-10,12),fr=('rot',1.4,12,-10),ml=('rot',2,-8,14))
cone=pth('M-11 -8h22L0 26z','#D9A05B')+lin('M-6 -2l9 14M6 -2l-9 14',WOOD,1.8)+cir(0,-14,13,'#F7A8B8')+cir(0,-30,10,'#A8E6CF')+cir(0,-41,4,'#D9483C')
act('glace','Glace','Robot qui mange une glace','se régale','happy','tongue',r=(141,157),l=(62,182),held=cone,head_=BLUSH,head=('rot',2,-2,8),mr=('rot',2,4,-6),ant=('rot',1,-8,8),pose={'head':'rotate(-4deg)'})
bucket=pth('M92 166h56l-7 42h-42z','#fff',f'stroke="{STEEL}" stroke-width="1.5"')+pth('M92 166h11l2 42h-6zM114.5 166h11l-1 42h-9zM137 166h11l-7 42h-6z','#D9483C')
corn=''.join(cir(x,y,7,'#FFF1C2','stroke="#E9C46A" stroke-width="1.5"') for x,y in((97,164),(108,160),(120,158),(132,160),(143,164),(114,166),(127,166)))
act('cinema','Cinéma','Robot au cinéma','lunettes 3D et popcorn','open','wow',r=HR,l=HL,head_=box(78,78,84,30,6,'#fff',f'stroke="{STEEL}" stroke-width="2"')+box(83,83,33,20,4,'#4E9AD4')+box(124,83,33,20,4,'#E5533D')+lin('M88 88l6 -2M129 88l6 -2','#fff',3),mouth=('sc',.6,.5,1.05),head=('rot',4,-3,3),P_=corn+bucket+''.join(at(120+x,152,A(cir(0,0,5.5,'#FFF1C2','stroke="#E9C46A" stroke-width="1.5"'),'drift',1.5,x,-34,d=d)) for x,d in((-14,0),(8,.5),(20,1))))
bub=lambda r:cir(0,0,r,'#9ED8FF','fill-opacity=".25" stroke="#6FB7EA" stroke-width="2.5"')+lin(f'M{-r*.5:.1f} {-r*.2:.1f}q1 -{r*.35:.1f} {r*.4:.1f} -{r*.4:.1f}','#fff',2.5)
act('bulles','Bulles','Robot qui souffle des bulles','bulles de savon','open','o',r=(172,156),l=(108,176),held=lin('M0 0L-6 -22','accent',4)+cir(-9,-31,8,'none','stroke="#FF6B5E" stroke-width="3.5"'),pose={'eyes':'translateX(6px)','head':'rotate(4deg)'},mouth=('sc',2.4,.8,1.5),P_=''.join(at(172,104,A(bub(r),'drift',3.2,x,y,d=d)) for r,x,y,d in((12,34,-72,0),(8,46,-30,.8),(15,18,-86,1.6),(9,42,20,2.4))))
act('corde','Corde à sauter','Robot qui saute à la corde','bondit en rythme','open','grin',r=(190,166),l=(50,166),hop=('my',.7,-15,0),shadow=('sc',.7,.75,1),mr=('rot',.35,-5,5),ml=('rot',.35,5,-5),P_=A(A(lin('M48 170Q120 284 192 170','accent',4.5,'vector-effect="non-scaling-stroke"'),'rope',.7,o=(120,170)),'my',.7,-15,0))
act('camping','Camping','Robot en camping','guimauve au feu de camp','happy','smile',r=(168,172),l=(66,186),sit=True,shift=-40,held=lin('M-6 4L44 0',WOOD,4)+box(38,-7,15,13,4,'#fff',f'stroke="{STEEL}" stroke-width="2"'),mr=('rot',3,-3,3),back=pth('M210 4a17 17 0 1 0 14 27a14 14 0 0 1 -14 -27z','#FFE27A')+''.join(A(at(x,y,STAR,k),'op',2.4,.2,1,d=d) for x,y,k,d in((180,20,.45,0),(222,66,.4,.8),(24,20,.5,1.4))),P_=lin('M186 218L220 208M186 208L220 218',WOOD,8)+flame(203,210,.95))
phone=box(-13,-26,26,44,5,NAVY,'stroke="#8794C2" stroke-width="2.5"')+cir(-5,-18,3.5,'#8794C2')+cir(-5,-18,1.5,'#fff')
act('selfie','Selfie','Robot qui fait un selfie','sourire et flash','wink','grin',r=(200,130),l=(52,134),held=at(4,-6,phone+at(6,-18,A(pth('M0 -22L4 -5L20 -9L7 0L20 9L4 5L0 22L-4 5L-20 9L-7 0L-20 -9L-4 -5Z','#FFE27A'),'flash',3)),1,-8),heldl=lin('M-3 -6L-9 -22M3 -6L6 -23','#EE9328',7)+lin('M-3 -6L-9 -22M3 -6L6 -23','#FFB43D',4.5),pose={'head':'rotate(8deg)','eyes':'translateX(4px)'},head=('rot',3,-3,4))
# --- Actions d'application --------------------------------------------------
cloudb=pth('M-24 14a13 13 0 0 1 3 -25a19 19 0 0 1 35 0a12.5 12.5 0 0 1 8 25z','prop-f')
arrows=lin('M-11 -3a11.5 11.5 0 0 1 20 -5M11 3a11.5 11.5 0 0 1 -20 5','#fff',4)+lin('M10 -14v7h-7M-10 14v-7h7','#fff',4)
act('synchroniser','Synchroniser','Robot qui synchronise','nuage et flèches qui tournent','open','smile',r=HR,l=HL,pose={'eyes':'translateY(5px) scaleY(.85)'},bulb=('op',1,1,.35),head=('rot',3,-4,4),P_=at(120,180,A(at(0,0,cloudb,1.75)+at(0,-1,A(arrows,'spin',2,0,360),1.05),'my',3,2,-3)))
plane=pth('M-20 2L22 -14L6 16L-2 6Z','#fff','stroke="#8794C2" stroke-width="2.5" stroke-linejoin="round"')+lin('M-2 6L22 -14','#8794C2',2.5)
act('envoyer','Envoyer','Robot qui envoie un message','lance un avion en papier','open','grin',r=(184,142),l=(56,172),shift=-24,pose={'eyes':'translate(6px,-3px)'},mr=('throw',2.4,-46,16),torso=('throw',2.4,-5,6),P_=at(172,120,A(plane,'fly',2.4,e='linear'))+''.join(at(x,y,A(cir(0,0,2.5,'prop-f'),'puff',2.4,d=-i*.16+2.4 if i else 0)) for i,(x,y) in enumerate(((176,112),(188,102),(200,90),(210,76)))))
act('verrouiller','Verrouiller','Robot qui verrouille','cadenas qui se ferme','wink','smile',r=HR,l=HL,head=('rot',3,-3,4),P_=A(lin('M105 172v-9a15 15 0 0 1 30 0v9','#8794C2',7),'latch',3)+box(92,168,56,40,8,GOLD,'stroke="#EE9328" stroke-width="2.5"')+cir(120,184,5.5,'screen')+lin('M120 186v9','#1E2943',5)+check(152,160))
glass=pth('M100 162h40q0 14 -14 22q14 8 14 22h-40q0 -14 14 -22q-14 -8 -14 -22z','#DCE8FF','stroke="#8794C2" stroke-width="2.5"')
act('patienter','Patienter','Robot qui patiente','sablier qui se retourne','half','flat',r=HR,l=HL,look=('look',4,-6,6),fl=('rot',1,0,-14),head=('rot',4,-3,3),P_=A(glass+A(pth('M105 168h30q-3 8 -15 14q-12 -6 -15 -14z',GOLD),'drain',4,o=(120,183))+A(pth('M105 202h30q-3 -9 -15 -13q-12 4 -15 13z',GOLD),'fill',4,o=(120,202))+A(lin('M120 182v18',GOLD,2.5),'op',4,1,1)+box(94,157,52,7,3,WOOD)+box(94,204,52,7,3,WOOD),'flip',4,o=(120,184)))
act('nettoyer','Nettoyer','Robot qui nettoie','passe le balai','happy','smile',r=(172,166),l=(118,176),pose={'torso':'rotate(3deg)'},held=lin('M-14 -46L16 28',WOOD,5)+pth('M8 26l18 -7l12 26q-14 6 -29 3z',GOLD)+lin('M8 27l18 -7','accent',6),mr=('rot',1,14,-10),ml=('rot',1,10,-8),torso=('rot',1,-3,4),head=('rot',1,3,-3),P_=''.join(at(206+i*6,208,A(cir(0,0,6-i,'#9AA3BF','opacity=".6"'),'drift',1,18,-18-i*8,d=i*.3)) for i in range(3))+A(at(30,70,STAR,.8),'op',1.6,0,1)+A(at(206,60,STAR,.9),'op',1.6,1,0))
act('supprimer','Supprimer','Robot qui supprime','jette une feuille à la corbeille','open','side',r=(182,136),l=(62,180),shift=-34,pose={'eyes':'translate(7px,3px)'},mr=('throw',2.4,-40,20),P_=at(152,120,A(cir(0,0,9,'#fff',f'stroke="{STEEL}" stroke-width="2"')+lin('M-4 -2l5 3l-3 3M2 -5l3 3',STEEL,1.8),'toss',2.4))+pth('M186 178h42l-5 36a4 4 0 0 1 -4 3h-24a4 4 0 0 1 -4 -3z','#8794C2')+lin('M199 186l2 23M207 186v23M215 186l-2 23','#5B6A97',3)+A(box(182,171,50,8,4,'#5B6A97')+lin('M202 169h10','#5B6A97',5),'lid',2.4,o=(230,176)))
act('sauvegarder','Sauvegarder','Robot qui sauvegarde','disquette et coche','happy','smile',r=HR,l=HL,head=('rot',3,-4,4),P_=A(pth('M95 158h43l9 9v35a5 5 0 0 1 -5 5H98a5 5 0 0 1 -5 -5v-42z','prop-f','stroke="#5B6A97" stroke-width="2.5"')+box(104,159,29,15,2,'#DCE2F5')+box(122,161,7,11,1,'#5B6A97')+box(101,182,38,24,3,'#fff')+lin('M107 189h26M107 196h18',STEEL,3),'my',3,0,-3)+check(150,162))
rocket=pth('M0 -36q17 16 14 44h-28q-3 -28 14 -44z','#fff',f'stroke="{STEEL}" stroke-width="2"')+pth('M0 -36q8 7 11 17h-22q3 -10 11 -17zM-14 -4l-10 18l11 -5zM14 -4l10 18l-11 -5z','accent')+cir(0,-7,5.5,'#4E9AD4',f'stroke="{NAVY}" stroke-width="2"')
act('deployer','Déployer','Robot qui déploie','fait décoller une fusée','open','grin',r=(172,120),l=(56,172),shift=-38,look=('gaze',3.6),pose={'eyes':'translateX(7px)'},mr=('rot',.6,-6,8),P_=lin('M184 217h46','#8794C2',6)+at(207,190,A(at(0,10,A(pth('M-8 0h16q2 13 -8 27q-10 -14 -8 -27z','accent')+pth('M-4 0h8q1 8 -4 15q-5 -7 -4 -15z','#FFE27A'),'sc',.2,.8,1.15))+rocket,'launch',3.6))+''.join(at(207+x,212,A(cir(0,0,9,'#B4C1E6'),'smoke',3.6,x,-4,e='linear')) for x in(-20,-8,8,20)))
bug=lin('M-12 6l-5 5M-2 8v7M8 6l5 5M-12 -6l-5 -5M8 -6l5 -5',NAVY,3)+'<ellipse class="rbt-accent" cx="-2" cy="0" rx="14" ry="10"/>'+lin('M-15 0h20',NAVY,2)+cir(-6,-5,2.2,NAVY)+cir(-6,5,2.2,NAVY)+cir(12,0,6,NAVY)+cir(14,-2,1.5,'#fff')
act('deboguer','Déboguer','Robot qui chasse un bug','filet contre insecte','angry','side',r=(182,138),l=(60,176),shift=-34,pose={'eyes':'translate(6px,4px)'},held=lin('M-8 8L20 -26',WOOD,5)+pth('M16 -44a17 12 40 0 1 26 22q6 12 14 14q-20 6 -40 -36z','#DCE8FF','opacity=".85"')+'<ellipse fill="none" stroke="#8794C2" stroke-width="4" cx="29" cy="-34" rx="17" ry="9" transform="rotate(40 29 -34)"/>',mr=('throw',1.8,-24,46),torso=('throw',1.8,-4,5),P_=at(200,208,A(A(bug,'my',.2,0,-1.5),'mx',3.6,-22,20)))
act('wifi','Wi-Fi','Robot connecté','capte le réseau, bras ouverts','happy','smile',r=(192,138),l=(48,138),ant=('sc',1.6,1,1),bulb=('sc',1.6,1,1.25),mr=('rot',1.6,6,-6),ml=('rot',1.6,-6,6),head=None,torso=None,P_=''.join(A(lin(f'M{130-r*.76:.1f} {27-r*.65:.1f}A{r} {r} 0 0 1 {130+r*.76:.1f} {27-r*.65:.1f}','prop',5),'op',1.6,.15,1,d=1.6-i*.22) for i,r in enumerate((17,29,41))))
act('viser','Viser','Robot qui vise dans le mille','fléchette au centre de la cible','open','grin',r=(170,130),l=(60,176),shift=-46,pose={'eyes':'translateX(8px)'},mr=('throw',3,-34,12),hop=None,P_=lin('M190 140l-10 76M218 140l10 76',WOOD,5)+''.join(cir(204,106,r,c,f'stroke="{STEEL}" stroke-width="1"') for r,c in((34,'#fff'),(26,'accent'),(17,'#fff'),(8,'accent')))+at(204,106,A(lin('M-3 0h-22',NAVY,4)+pth('M-22 0l-9 -7h-7l5 7l-5 7h7z','prop-f'),'dart',3))+at(204,62,A(STAR,'pop',3)))
act('calendrier','Calendrier','Robot avec un calendrier','tourne les pages, jour coché','open','smile',r=HR,l=HL,pose={'eyes':'translateY(5px) scaleY(.85)'},head=('rot',4,-3,3),P_=box(86,158,68,50,6,'#fff',f'stroke="{STEEL}" stroke-width="2.5"')+''.join(box(94+i*12,178+j*10,7,6,1.5,'#C9D3EE') for i in range(5) for j in range(3))+cir(121.5,191,8,'none','stroke="#FF6B5E" stroke-width="3"')+A(box(88,172,64,34,2,'#F4F6FF',f'stroke="{STEEL}" stroke-width="1.5"')+''.join(box(94+i*12,178+j*10,7,6,1.5,'#DDE4F6') for i in range(5) for j in range(3)),'page',4,o=(120,171))+pth('M86 172v-8a6 6 0 0 1 6 -6h56a6 6 0 0 1 6 6v8z','accent')+lin('M102 162v-8M138 162v-8',NAVY,4.5))
# --- Troisième vague : appli, métiers, sports, voyages… ----------------------
KF.update({'ring':'0%{transform:scale(.3);opacity:1}80%,to{transform:scale(1.5);opacity:0}',
'across':'0%{transform:translate(-50px,0) rotate(0deg);opacity:0}12%,88%{opacity:1}50%{transform:translate(120px,var(--b)) rotate(var(--a))}to{transform:translate(290px,0) rotate(0deg);opacity:0}',
'dash':'0%{stroke-dashoffset:var(--a)}55%,92%{stroke-dashoffset:var(--b)}to{stroke-dashoffset:var(--a)}',
'flutter':'0%,to{transform:translate(0,0)}20%{transform:translate(-26px,-26px)}40%{transform:translate(-62px,-8px)}55%{transform:translate(-84px,-32px)}75%{transform:translate(-30px,-40px)}',
'burst':'0%{transform:scale(.1);opacity:0}8%{opacity:1}45%{transform:scale(1.1);opacity:1}68%,to{transform:scale(1.3) translateY(5px);opacity:0}','eq2':'0%,to{transform:scaleX(var(--a))}50%{transform:scaleX(var(--b))}','bow':'0%,20%,80%,to{transform:none}38%,62%{transform:translateY(var(--a)) rotate(var(--b))}'})
UNIT.update({'bow':'px','across':'px'})
VOICE='''
@ .rbt-v{animation:rbt-voice .5s ease-in-out infinite alternate}
@ .rbt-v2{animation-duration:.34s}@ .rbt-v3{animation-duration:.42s;animation-delay:-.2s}@ .rbt-v4{animation-duration:.3s;animation-delay:-.1s}
@keyframes rbt-voice{from{transform:scaleY(.35)}to{transform:scaleY(1.15)}}'''
def ell(x,y,a,b,c,m=''): return f'<ellipse {F(c)} cx="{x}" cy="{y}" rx="{a}" ry="{b}" {m}/>'
def clip(g): return f'<svg x="0" y="-14" width="240" height="240" viewBox="0 -14 240 240">{g}</svg>'
def sk(c,w): return f'stroke="{c}" stroke-width="{w}"'
def drops(pts,t=1.8): return ''.join(at(x,y,A(pth(TEAR,'#8CCBF2'),'drift',t,0,24,d=i*t/len(pts)),1.1) for i,(x,y) in enumerate(pts))
panel=box(78,154,84,52,8,'screen',sk('#8794C2',3))
wind=lambda t=.8,c='prop':''.join(A(lin(f'M{x} {y}h24',c,4.5),'mx',t,14,-10,d=d) for x,y,d in((16,84,0),(8,126,.3),(18,172,.5)))
LOOKDOWN={'eyes':'translateY(5px) scaleY(.85)'}
# Appli et développement
act('compiler','Compiler','Robot qui compile','terminal qui défile','open','flat',r=HR,l=HL,pose=LOOKDOWN,look=('mx',1.4,-5,5),P_=panel+''.join(cir(86+i*7,161,2.2,c) for i,c in enumerate(('accent',GOLD,GREEN)))+''.join(A(lin(f'M86 {y}h{w}',c,3.5),'sx',3.2,.02,1,(86,y),d=d) for y,w,c,d in((172,34,'glow',0),(181,52,'#fff',.3),(190,26,'accent',.6)))+A(box(86,195,8,5,1,'glow'),'op',.8,1,0))
cyl=lambda y:pth(f'M88 {y}v13a32 8 0 0 0 64 0v-13z','prop-f',sk('#5B6A97',2))+ell(120,y,32,8,'#A9B5DA',sk('#5B6A97',2))
act('base-donnees','Base de données','Robot avec une base de données','disques empilés, voyants','open','smile',r=HR,l=HL,pose=LOOKDOWN,head=('rot',3,-4,4),P_=''.join(A(cyl(y)+A(cir(143,y+11,3,'glow'),'op',.9,1,.15,d=i*.3),'my',1.8,0,-3,d=i*.25) for i,y in enumerate((192,175,158))))
act('heberger','Héberger','Robot avec un serveur','baie de serveurs qui clignote','happy','smile',r=HR,l=HL,head=('rot',2.4,-4,4),P_=box(84,150,72,58,6,NAVY,sk('#8794C2',3))+''.join(box(90,y,60,13,3,'#46527A')+lin(f'M96 {y+6.5}h22','#8794C2',3)+''.join(A(cir(130+j*7,y+6.5,2.6,c),'op',t,1,.1,d=j*.2+i*.15) for j,(c,t) in enumerate((('glow',.7),(GREEN,.5),(GOLD,1.1)))) for i,y in enumerate((156,172,188))))
br=''.join(lin(d,'accent',5) for d in('M42 36V20h18','M198 36V20h-18','M42 202v16h18','M198 202v16h-18'))
act('scanner','Scanner','Robot qui se fait scanner','faisceau de haut en bas','open','o',P_=br+A(box(46,96,148,26,2,'glow','opacity=".22"')+lin('M46 122h148','glow',4),'my',2.8,-76,84),look=('my',2.8,-6,6),torso=None)
act('filtrer','Filtrer','Robot qui filtre','entonnoir qui trie des données','open','side',r=HR,l=HL,pose=LOOKDOWN,head=('rot',3,-3,4),P_=''.join(at(x,136,A(cir(0,0,4.5,c),'fall',1.5,120-x,28,d=d)) for x,c,d in((96,'accent',0),(110,'glow',.4),(130,'prop-f',.8),(144,GOLD,1.1)))+at(120,196,A(cir(0,0,4.5,'glow'),'fall',.8,0,22))+pth('M84 160h72l-27 26v14l-18 7v-21z','#8794C2',sk('#5B6A97',2.5)+' stroke-linejoin="round"')+ell(120,160,36,6,STEEL,sk('#5B6A97',2.5)))
act('statistiques','Statistiques','Robot avec des statistiques','courbe et camembert animés','open','smile',r=HR,l=HL,pose=LOOKDOWN,look=('mx',3,-5,5),P_=panel+cir(99,180,13,'none',sk('#46527A',9))+A('<circle class="rbt-l rbt-l-accent" stroke-width="9" stroke-linecap="butt" cx="99" cy="180" r="13" pathLength="100" stroke-dasharray="100 100"/>','dash',3.4,100,32)+A(lin('M121 196l9 -12l9 5l14 -22','glow',4,'pathLength="100" stroke-dasharray="100 100"'),'dash',3.4,100,0))
bell2=pth('M96 194q7 -5 7 -21a17 17 0 0 1 34 0q0 16 7 21z','prop-f',sk('#5B6A97',2.5)+' stroke-linejoin="round"')+cir(120,153,4,'#5B6A97')
act('notifier','Notifier','Robot qui notifie','cloche qui sonne','open','grin',r=HR,l=HL,head=('rot',.8,-4,4),P_=A(cir(120,197,6,'#5B6A97'),'mx',.4,-6,6)+A(bell2,'rot',.4,-13,13,(120,153))+A(cir(142,160,8.5,'accent'),'sc',.8,1,1.25,(142,160))+A(lin('M72 158q-7 10 -4 22M168 158q7 10 4 22','accent',4),'op',.4,1,.1))
bag=lambda c:lin('M-8 8v-6a8 8 0 0 1 16 0v6','#5B6A97',3)+box(-16,7,32,34,3,c)+pth('M0 30C-9 24 -6 17 -2.5 17C-1 17 0 18 0 19.5C0 18 1 17 2.5 17C6 17 9 24 0 30Z','#fff')
act('acheter','Acheter','Robot qui fait des achats','deux sacs bien remplis','happy','grin',r=(188,158),l=(52,158),held=A(bag('accent'),'rot',1.2,-9,9,(0,0)),heldl=A(bag('prop-f'),'rot',1.2,9,-9,(0,0)),hop=('my',.6,0,-5),head=('rot',1.2,-5,5))
act('payer','Payer','Robot qui paie','carte sans contact et coche','wink','smile',r=(160,170),l=(88,180),heldl=at(4,-6,box(-15,-20,30,42,5,NAVY,sk('#8794C2',2.5))+box(-10,-15,20,12,2,'glow')+''.join(cir(-7+i*7,5+j*7,2.2,STEEL) for i in range(3) for j in range(2))),held=at(-4,-8,box(-20,-12,38,25,4,'accent')+box(-20,-7,38,5,0,NAVY)+box(-15,3,12,5,1,GOLD),1,-14),mr=('rot',2.4,-14,10),P_=check(98,150,2.4))
pin=pth('M0 0C-22 -26 -20 -48 0 -48S22 -26 0 0Z','accent',sk('#D9483C',2))+cir(0,-29,8,'#fff')
act('localiser','Localiser','Robot qui localise','repère sur une carte','open','smile',r=(184,142),l=(62,180),shift=-34,pose={'eyes':'translate(7px,2px)'},mr=('rot',1.8,-5,8),P_=pth('M164 196l22 -9l22 9l24 -9v28l-24 9l-22 -9l-22 9z','#BFE5CF',sk('#27A677',2)+' stroke-linejoin="round"')+lin('M186 187v28M208 196v28','#27A677',1.8)+at(200,203,A(ell(0,0,18,7,'none',sk('#FF6B5E',3)),'ring',1.8))+at(200,204,A(pin,'my',.9,0,-14)))
bubble=lambda c,f:pth('M-22 -20h44a8 8 0 0 1 8 8v22a8 8 0 0 1 -8 8h-30l-10 9v-9h-4a8 8 0 0 1 -8 -8v-22a8 8 0 0 1 8 -8z',c,f)
act('traduire','Traduire','Robot qui traduit','bulles en deux langues','open','voice',r=(190,150),l=(50,150),look=('look',2.8,-6,6),mr=('rot',2.8,8,-10),ml=('rot',2.8,-10,8),css=VOICE,P_=at(34,22,A(bubble('prop-f','transform="scale(-1 1)"')+lin('M-7 8L0 -9L7 8M-4.5 3h9','#fff',3.5),'sc',2.8,1.08,.85))+at(206,22,A(bubble('accent','')+lin('M0 -13v4M-10 -8h20M6 -8Q2 3 -9 8M-6 -8Q-2 3 9 8','#fff',3),'sc',2.8,.85,1.08)))
act('noter','Noter','Robot qui donne une note','cinq étoiles','star','grin',r=(168,180),l=(72,180),hop=('my',.8,0,-4),P_=box(62,164,116,34,10,'screen',sk('#8794C2',3))+''.join(A(at(78+i*21,181,STAR.replace('M0 -11L3 -3L11 0L3 3L0 11L-3 3L-11 0L-3 -3Z','M0 -10L3 -3.5L10 -3L4.6 1.7L6.2 9L0 5L-6.2 9L-4.6 1.7L-10 -3L-3 -3.5Z')),'pop',3.4,o=(78+i*21,181),d=3.4-i*.25) for i in range(5)))
act('connecter','Connecter','Robot qui branche','prise mâle et femelle','open','grin',r=(172,178),l=(68,178),pose=LOOKDOWN,mr=('rot',2,-6,6),ml=('rot',2,6,-6),P_=A(lin('M76 180H60','#5B6A97',5)+box(74,170,26,20,6,'prop-f')+lin('M100 175h9M100 185h9',STEEL,4),'mx',2,-10,4)+A(lin('M164 180h16','#5B6A97',5)+box(130,168,34,24,6,'accent')+box(130,173,8,4,1,NAVY)+box(130,183,8,4,1,NAVY),'mx',2,12,-10)+A(at(118,156,STAR,1),'op',2,0,1))
act('hors-ligne','Hors ligne','Robot hors ligne','nuage barré, mine déconfite','sad','frown',r=(186,166),l=(54,166),pose={'ant':'rotate(44deg)','head':'translateY(4px) rotate(4deg)'},bulb=('op',2,.25,.45),led=('op',2,.2,.5),P_=at(204,36,A(at(0,0,cloudb,1.1)+lin('M-24 -20L24 20','#fff',10)+lin('M-24 -20L24 20','accent',5.5),'my',2.6,0,-5)))
# Métiers et personnages
act('medecin','Médecin','Robot médecin','stéthoscope, miroir et mallette','open','smile',r=(178,166),l=(56,166),head_=lin('M72 64Q120 50 168 64','#5B6A97',7)+cir(120,54,13,'#DCE8FF',sk('#8794C2',3))+cir(120,54,4,'#8794C2'),front=lin('M100 138Q98 168 120 170T140 138',NAVY,4.5)+lin('M120 170v10',NAVY,4.5)+cir(120,186,8,STEEL,sk(NAVY,2.5)),heldl=A(lin('M-8 8v-6h16v6','#5B6A97',3.5)+box(-20,7,40,28,5,'#fff',sk(STEEL,2.5))+pth('M-3.5 11h7v6h6v7h-6v6h-7v-6h-6v-7h6z',GREEN),'rot',2,-6,6,(0,0)),mr=('rot',2,-12,6),P_=at(206,54,A(at(0,0,HEARTP,1.7)+lin('M-13 0h7l3 -6l5 12l3 -6h8','#fff',2.5),'sc',.9,.92,1.12)))
sole=ell(0,0,4.5,7,'#8794C2')+ell(0,10,3.5,3.5,'#8794C2')
act('detective','Détective','Robot détective','suit des traces à la loupe','half','side',r=(184,168),l=(110,176),shift=-20,pose={'noant':1,'eyes':'translate(6px,4px)','torso':'rotate(4deg)'},head_=pth('M76 60q4 -40 44 -40t44 40z','#A9784A')+lin('M120 20v38M97 27l6 31M143 27l-6 31','#8A5A3C',3)+pth('M56 62q24 -14 64 -10q40 -4 64 10q-28 6 -64 6t-64 -6z','#8A5A3C'),held=lin('M0 0L12 12','#8A5A3C',7)+cir(21,21,14,'#DCE8FF','opacity=".6"')+cir(21,21,14,'none',sk('#8794C2',5)),mr=('rot',3,-7,9),P_=''.join(A(at(x,y,sole,1,r_),'op',3,0,1,d=3-i*.4) for i,(x,y,r_) in enumerate(((176,212,70),(196,204,70),(214,212,70),(232,204,70)))))
rock=pth('M176 218l6 -28l18 -12l22 8l10 32z','#8D93A8')+pth('M200 178l22 8l-14 10z','#A9B0C4')
act('mineur','Mineur','Robot mineur','pioche, casque et cristaux','open','flat',r=(184,146),l=(112,172),shift=-34,head_=pth('M76 62a44 32 0 0 1 88 0z',GOLD)+box(66,58,108,8,4,'#EE9328')+cir(120,44,9,'#fff',sk('#8794C2',3)),held=lin('M-14 18L16 -22',WOOD,6)+lin('M-6 -30Q18 -32 34 -4','#8794C2',7),mr=('throw',1.4,-44,22),torso=('throw',1.4,-4,4),P_=rock+pth('M190 206l6 -10l6 10l-6 8zM212 204l4 -7l5 7l-5 6z','glow')+at(184,178,A(STAR,'flash',1.4,d=.4)))
act('cowboy','Cowboy','Robot cowboy','chapeau, foulard et lasso','wink','side',r=(188,128),l=(68,180),pose={'noant':1},head_=pth('M84 56q2 -40 22 -40q14 6 28 0q20 0 22 40z','#A9693C')+pth('M46 46q18 14 74 12q56 2 74 -12q-6 26 -74 24q-68 2 -74 -24z','#8A5230')+lin('M86 50q34 6 68 0','#D9483C',5),front=pth('M88 132h64l-32 30z','#D9483C')+''.join(cir(x,y,2.2,'#fff') for x,y in((106,140),(120,140),(134,140),(120,151))),held=A(lin('M0 0Q14 -34 10 -64','#D9A860',4)+ell(8,-76,28,9,'none',sk('#D9A860',4)),'sc',.7,1,.94,(4,-60)),mr=('rot',.7,-9,9),torso=('rot',1.4,-3,3))
helm=f'<path fill="{STEEL}" fill-rule="evenodd" d="M97 50h46a38 38 0 0 1 38 38v12a38 38 0 0 1 -38 38H97a38 38 0 0 1 -38 -38V88a38 38 0 0 1 38 -38zM84 78a6 6 0 0 0 -6 6v14a6 6 0 0 0 6 6h72a6 6 0 0 0 6 -6V84a6 6 0 0 0 -6 -6z"/>'+lin('M120 50v28','#8794C2',5)+lin('M100 114v14M113 114v14M127 114v14M140 114v14','#5B6A97',4)
act('chevalier','Chevalier','Robot chevalier','armure, épée et écu','open','none',r=(190,150),l=(66,176),pose={'noant':1},head_=A(pth('M120 52Q108 8 150 4Q178 4 180 26Q160 18 146 28Q130 36 128 52Z','#D9483C'),'rot',1.6,-3,6,(122,52))+helm,held=lin('M0 -10V-66','#DCE2F5',9)+lin('M0 -10V-64',STEEL,2.5)+lin('M-13 -9h26',GOLD,6)+lin('M0 -6v14','#8A5A3C',6),heldl=pth('M-24 -26h44v26q-4 20 -22 28q-18 -8 -22 -28z','#4E9AD4',sk('#DCE2F5',4))+lin('M-2 -20v40M-20 -6h36',GOLD,5),mr=('rot',1.8,-14,12),torso=('rot',3.6,-2,2))
act('viking','Viking','Robot viking','casque à cornes, barbe et hache','angry','none',r=(190,152),l=(58,172),pose={'noant':1},head_=pth('M72 50Q44 44 40 12Q62 18 88 38z','#FFF1D6',sk('#D9C29A',2))+pth('M168 50Q196 44 200 12Q178 18 152 38z','#FFF1D6',sk('#D9C29A',2))+pth('M74 64q2 -38 46 -38t46 38z',STEEL)+box(68,58,104,10,4,'#8794C2')+box(115,28,10,34,3,'#8794C2')+A(pth('M80 106q20 12 40 2q20 10 40 -2q2 26 -14 32l-8 14l-9 -8l-9 14l-9 -14l-9 8l-8 -14q-16 -6 -14 -32z',ORANGE)+pth('M106 110q14 10 28 0q-2 9 -14 9t-14 -9z','#fff'),'my',1.2,0,2),held=lin('M0 24V-44',WOOD,6)+pth('M2 -48q24 -6 26 14q-12 -4 -26 4z','#DCE2F5',sk('#8794C2',2.5)),mr=('throw',1.8,-20,18),hop=('my',.6,0,-3))
curl=''.join(cir(x,y,13,c) for x,y,c in((64,60,'#E5533D'),(52,78,GOLD),(56,98,GREEN),(176,60,GREEN),(188,78,'#E5533D'),(184,98,GOLD),(80,48,'#4E9AD4'),(160,48,'#4E9AD4')))
act('clown','Clown','Robot clown','perruque, nez rouge et fleur','happy','grin',r=(188,140),l=(52,140),pose={'noant':1},head_=curl+pth('M104 50L122 8L138 50z','accent')+cir(122,8,6,'#fff')+A(cir(120,100,8.5,'#E5533D')+cir(117,97,2.5,'#fff'),'sc',1,1,1.2,(120,100)),front=pth('M120 144l-20 -12v24zM120 144l20 -12v24z',GOLD)+cir(120,144,5,'#E5533D'),held=lin('M0 0V-18',GREEN,4)+A(''.join(cir(round(9*math.cos(a*1.2566)),round(-28+9*math.sin(a*1.2566)),6.5,'#F7A8B8') for a in range(5))+cir(0,-28,5,GOLD),'spin',2,0,360,(0,-28)),head=('rot',1,-8,8),torso=('rot',1,5,-5),mr=('rot',1,-10,10),ml=('rot',1,-10,10))
act('vampire','Vampire','Robot vampire','cape, crocs et chauves-souris','half','smile',r=(192,156),l=(48,156),pose={'noant':1},torso_=A(pth('M92 128L66 116L74 146Q40 160 26 206q22 -8 36 2q16 -12 32 0q26 -12 52 0q16 -12 32 0q14 -10 36 -2Q200 160 166 146L174 116L148 128z','#4A3F75')+pth('M96 140Q60 170 50 200q30 -8 70 0q40 -8 70 0Q180 170 144 140z','#B93A30'),'sc',2.4,1,1.04,(120,136)),head_=pth('M62 88Q58 50 100 50h40q42 0 38 38q-8 -20 -30 -22q-16 0 -28 14q-12 -14 -28 -14q-22 2 -30 22z','#4A3F75')+pth('M112 111l3.5 8l3.5 -7zM121 112l3.5 7l3.5 -8z','#fff'),mr=('rot',2.4,8,-10),ml=('rot',2.4,-8,10),P_=''.join(at(x,y,A(A(bat,'sc',.5,1,.7),'my',2,-6,8,d=d)) for x,y,d in((32,34,0),(208,24,1))))
act('chat','Chat','Robot déguisé en chat','oreilles, moustaches et pelote','happy','smile',r=(182,134),l=(70,184),shift=-14,pose={'noant':1},torso_=A(lin('M88 188Q50 196 52 160T36 132','shade',9),'rot',1.6,-8,10,(88,188)),head_=pth('M68 72L70 24L108 54z','shell',sk('#EE9328',2.5))+pth('M172 72L170 24L132 54z','shell',sk('#EE9328',2.5))+pth('M76 58L77 38L94 52zM164 58L163 38L146 52z','#F7A8B8')+pth('M116 100h8l-4 5z','#F7A8B8')+lin('M84 104L58 100M84 111L58 114M156 104L182 100M156 111L182 114','#fff',2.5),mr=('rot',.8,-14,12),head=('rot',1.6,-5,6),P_=A(at(204,203,A(cir(0,0,14,'accent')+lin('M-12 -5q12 6 23 -3M-10 6q10 2 20 -8M-3 -13q8 12 2 26','#D9483C',2.5),'spin',3.2,0,360)),'mx',1.6,-8,6))
act('fantome','Fantôme','Robot déguisé en fantôme','drap blanc, « bouh »','none','none',r=(190,140),l=(50,140),hop=('my',2,-3,-12),shadow=('sc',2,.9,.75),torso=None,P_=A(pth('M58 96a62 58 0 0 1 124 0q4 22 30 24q8 14 -14 28q-10 4 -12 58q-11 -9 -22 0q-11 9 -22 0q-11 -9 -22 0q-11 9 -22 0q-11 -9 -22 0q-11 9 -22 0q-2 -54 -12 -58q-22 -14 -14 -28q26 -2 30 -24z','#F4F6FF',sk(STEEL,3)+' stroke-linejoin="round"')+ell(99,92,11,15,'screen')+ell(141,92,11,15,'screen')+A(box(95,86,8,13,4,'glow')+box(137,86,8,13,4,'glow'),'blink',3.4,o=(120,92))+A(ell(120,122,9,12,'screen'),'sc',2,.5,1,(120,122)),'my',2,-3,-12))
# Sports
act('tennis','Tennis','Robot au tennis','coup droit','open','grin',r=(182,132),l=(56,170),shift=-22,pose={'eyes':'translateX(6px)'},head_=pth('M80 58Q120 48 160 58L170 69Q120 59 70 69Z','#fff',sk(STEEL,2)),held=lin('M0 4L10 -16',NAVY,6)+'<g transform="rotate(26 20 -38)">'+ell(20,-38,16,21,'#DCE8FF','opacity=".5"')+lin('M20 -58v40M12 -56v36M28 -56v36M5 -38h30M7 -28h26M7 -48h26',STEEL,1.5)+ell(20,-38,16,21,'none',sk('#D9483C',4))+'</g>',mr=('throw',1.5,-34,34),torso=('throw',1.5,-6,6),P_=at(196,128,A(cir(0,0,7.5,'#D6EE4B',sk('#A9C22E',1.5))+lin('M-5 -5q5 5 0 10','#fff',1.8),'drift',1.5,34,-66,d=1)))
glove=cir(0,0,17,'#D9483C')+cir(-9,-9,7,'#D9483C')+box(-10,12,20,8,3,'#fff',sk(STEEL,1.5))
act('boxe','Boxe','Robot boxeur','enchaîne les coups dans un sac','angry','zig',r=(186,144),l=(104,168),shift=-24,css='\n@ .rbt-hand{fill:#D9483C;stroke:#B93A30}',pose={'eyes':'translateX(5px)'},head_=pth('M80 58Q120 48 160 58L170 69Q120 59 70 69Z','accent'),held=glove,heldl=glove,mr=('rot',.5,16,-14),ml=('rot',.5,-22,6),torso=('rot',.5,-3,5),hop=None,P_=A(lin('M206 -10V44','#8794C2',4)+box(188,44,36,104,14,'#8A5230')+box(188,66,36,8,0,'#A9693C')+box(188,118,36,8,0,'#A9693C'),'rot',.5,1,-7,(206,-12)))
act('ski','Ski','Robot à skis','descend une piste enneigée','open','grin',r=(188,160),l=(52,160),head_=box(74,74,92,34,15,'#4E9AD4',sk('#fff',4)+' fill-opacity=".45"')+lin('M88 84l10 -4','#fff',4),pose={'torso':'rotate(6deg)','noant':1},held=lin('M0 -8L-10 56',NAVY,4)+cir(-9,50,5,'none',sk('#8794C2',2.5)),heldl=lin('M0 -8L-10 56',NAVY,4)+cir(-9,50,5,'none',sk('#8794C2',2.5)),hop=('my',.8,0,-5),torso=('rot',1.6,-4,5),mr=('rot',.8,-10,10),ml=('rot',.8,-10,10),back=wind(.6),P_=clip(pth('M-10 214Q120 196 250 216V240H-10z','#E4ECFB')+A(lin('M66 214Q120 206 182 212q8 0 10 -8','accent',5.5),'my',.8,0,-5)+''.join(at(x,0,A(cir(0,0,3.5,'#B4C1E6'),'fall',2,-30,200,d=d)) for x,d in((40,0),(90,.7),(170,1.3),(225,.4)))),head=('rot',1.6,3,-4))
act('golf','Golf','Robot golfeur','swing vers le drapeau','open','smile',r=(148,176),l=(100,178),shift=-34,pose={'noant':1,'eyes':'translate(5px,4px)'},head_=pth('M80 58q4 -30 40 -30t40 30z','#fff',sk(STEEL,2))+pth('M118 58h66q-4 10 -30 9l-36 -2z','accent'),held=lin('M0 -4L26 34','#8794C2',4.5)+lin('M26 34l12 -2',NAVY,7),mr=('throw',2.4,70,-26),torso=('throw',2.4,5,-5),P_=ell(200,217,34,6,GREEN)+lin('M212 216V120','#8794C2',3.5)+A(pth('M212 120l-30 11l30 11z','accent'),'sx',.9,1,.8,(212,130))+at(166,210,A(cir(0,0,5,'#fff',sk(STEEL,1.8)),'drift',2.4,44,2,d=1.65)))
act('yoga','Yoga','Robot qui fait du yoga','posture de l\'arbre','closed','smile',css='\n@ .rbt-a-lr{opacity:0}',r=(178,104),l=(62,104),pose={'fr':'translate(-12px,-15px)'},torso=('rot',6,-2.5,2.5),mr=('rot',6,-5,4),ml=('rot',6,5,-4),head=('rot',6,2,-2),back=ell(120,219,84,8,'#8C6FC4'),P_=''.join(at(x,y,A(pth('M0 -8q9 7 0 16q-9 -9 0 -16z',GREEN),'drift',4,8,-30,d=d)) for x,y,d in((28,96,0),(212,80,1.4),(22,190,2.6))))
act('hockey','Hockey','Robot hockeyeur','crosse et rondelle sur la glace','open','grin',r=(170,170),l=(112,176),shift=-26,pose={'eyes':'translate(5px,4px)'},head_=pth('M70 66q2 -34 50 -34t50 34z','#D9483C')+box(66,60,108,8,4,'#B93A30')+lin('M98 36v24M142 36v24','#fff',5),back=clip(ell(120,218,140,13,'#D3E6FA')),held=lin('M-28 -34L18 36',WOOD,6)+lin('M18 38h24',NAVY,8),mr=('throw',1.5,26,-20),torso=('throw',1.5,-4,5),P_=A(ell(200,214,9,4,NAVY)+box(191,208,18,6,0,NAVY)+ell(200,208,9,4,'#46527A'),'mx',1.5,-6,20)+at(184,202,A(lin('M0 0l-6 -8M6 -1l2 -9M12 2l8 -6','#9CC4EC',3),'flash',1.5,d=.45)))
act('hula-hoop','Hula-hoop','Robot au hula-hoop','cerceau autour de la taille','happy','grin',r=(188,122),l=(52,122),back=A(lin('M54 176a66 14 0 0 1 132 0','accent',6),'mx',.7,-9,9),torso=('mx',.7,6,-6),head=('rot',.7,-5,5),mr=('rot',.7,-8,8),ml=('rot',.7,-8,8),fl=('rot',.7,0,-9),fr=('rot',.7,9,0),P_=A(lin('M54 176a66 14 0 0 0 132 0','accent',6)+lin('M84 188l12 1.5M138 189.5l12 -1.5','#fff',6),'mx',.7,-9,9))
act('nager','Nager','Robot à la piscine','bouée canard et vagues','happy','smile',r=(188,140),l=(52,140),pose={'torso':'translateY(12px)'},css='\n@ .rbt-shadow{opacity:0}',hop=('my',2.4,2,-6),mr=('rot',1.2,-26,26),ml=('rot',1.2,-26,26),P_=clip(A(ell(120,176,64,17,GOLD)+ell(120,169,40,9,'#EE9328')+pth('M94 172q0 -18 26 -18t26 18z','shell')+cir(174,154,15,GOLD)+cir(178,150,2.5,'screen')+pth('M186 152q14 0 12 6q-6 5 -14 1z',ORANGE),'my',2.4,2,-6)+A(pth(wave,BLUE,'transform="translate(0 -22)"'),'mx',2.6,-26,26)+A(pth(wave,'#4E9AD4','transform="translate(8 -8)"'),'mx',2,20,-24)))
# Musique
keys=box(56,176,128,28,5,NAVY)+''.join(box(61+i*11.9,180,10.6,21,2,'#fff') for i in range(10))+''.join(box(68.5+i*11.9,180,7,12,1.5,NAVY) for i in(0,1,3,4,5,7,8))
act('piano','Piano','Robot pianiste','joue du clavier','closed','smile',r=(166,168),l=(74,168),mr=('rot',.4,-12,14),ml=('rot',.55,14,-12),torso=('rot',2,-4,4),head=('rot',2,-6,6),P_=keys+lin('M70 204l-8 12M170 204l8 12','#8794C2',5)+up(NT))
act('trompette','Trompette','Robot trompettiste','fanfare et notes','closed','o',r=(174,136),l=(110,136),held=at(0,0,lin('M-42 -14H22',GOLD,6)+pth('M20 -17q14 -2 22 -14v34q-8 -12 -22 -14z',GOLD,sk('#EE9328',2))+lin('M-16 -14v14h26v-14',GOLD,5)+lin('M-10 -16v-10M-2 -16v-10M6 -16v-10','#EE9328',4)),mouth=('sc',.6,1,1.4),torso=('rot',1.2,-4,3),ant=('rot',.6,-8,8),P_=''.join(at(214,96+i*4,A(NT,'drift',1.8,10-i*10,-60,d=i*.6),.9) for i in range(3)))
mar=lambda c:lin('M0 6V-12',WOOD,6)+ell(0,-26,13,16,c)+lin('M-11 -28h22M-12 -22h24','#fff',3)
act('maracas','Maracas','Robot aux maracas','secoue en rythme','happy','grin',r=(188,134),l=(52,134),held=mar('accent'),heldl=mar(GREEN),mr=('rot',.3,-14,12),ml=('rot',.3,-12,14),torso=('rot',1.2,-6,6),head=('rot',.6,-6,6),fl=('rot',.6,0,-12),fr=('rot',.6,12,0),P_=up(NT,2,((30,60,.8),(212,52,.8))))
disc=lambda x,c:at(x,186,A(cir(0,0,20,'screen',sk('#5B6A97',2))+cir(0,0,13,'none',sk('#46527A',1.5))+cir(0,0,7,c)+lin('M0 -18v5','#fff',2.5),'spin',1.6,0,360))
act('dj','DJ','Robot DJ','platines et projecteurs','closed','grin',r=(170,170),l=(70,170),pose={'noant':1},head_=cans,mr=('rot',.5,-10,8),ml=('rot',1,-10,14),head=('rot',.5,-5,7),hop=('my',.5,0,-4),back=''.join(A(pth(d,c,'opacity=".35"'),'op',t,1,.1,d=q) for d,c,t,q in(('M10 -14L-10 120H60z','accent',1,0),('M230 -14L180 120H250z','glow',1,.5))),P_=box(52,164,136,46,7,NAVY,sk('#8794C2',2.5))+disc(80,'accent')+disc(160,GOLD)+''.join(A(box(108+i*7,170,4,32,2,c),'eq',t,.25,1,(0,202)) for i,(c,t) in enumerate((('glow',.5),('accent',.4),(GOLD,.6),('glow',.45)))))
# Gourmandises
slice_=pth('M-26 -12L14 -20L-2 22z','#FFD166',sk('#E0A030',2)+' stroke-linejoin="round"')+lin('M-27 -12L15 -21','#C98645',8)+cir(-8,-6,4.5,'#D9483C')+cir(4,-9,4.5,'#D9483C')+cir(-1,6,4,'#D9483C')
act('pizza','Pizza','Robot qui mange une pizza','croque une part','happy','wow',r=(147,136),l=(62,182),held=at(0,-2,slice_),head=('rot',1.4,-3,5),mouth=('sc',.7,.4,1.2),mr=('rot',1.4,6,-8),P_=''.join(at(118+x,130,A(cir(0,0,2.6,'#E0A030'),'drift',1.4,x,26,d=d)) for x,d in((-8,0),(4,.5),(12,.9))))
act('jus','Jus de fruits','Robot qui boit un jus','verre, paille et tranche d\'orange','closed','o',r=(142,170),l=(100,176),held=lin('M-8 -8L-16 -46','#fff',5)+lin('M-8 -8L-16 -46','accent',2.5)+pth('M-20 -14h26l-4 34h-18z','#DCE8FF','opacity=".9" '+sk('#8794C2',2))+A(pth('M-18.5 -6h23l-3 24h-17z','#FF9F1C'),'eq',3.4,1,.35,(0,18))+cir(6,-16,8,'#FFB84D',sk('#EE9328',2.5)),mr=None,head=('my',3.4,2,5),mouth=('sc',.6,.8,1.2),ant=('rot',.6,-6,6))
act('barbecue','Barbecue','Robot au barbecue','grillades, tablier et fumée','open','smile',r=(180,146),l=(62,180),shift=-36,pose={'eyes':'translate(6px,3px)'},front=pth('M98 146h44l8 50h-60z','#fff',sk(STEEL,2))+at(120,170,HEARTP,.9),held=lin('M-8 -8L16 18','#8794C2',5)+box(12,14,16,11,2,'#8794C2','transform="rotate(45 20 20)"'),mr=('rot',1.4,-10,8),P_=''.join(at(x,166,A(cir(0,0,8,'#B4C1E6','opacity=".8"'),'drift',2.2,x%5*3-6,-66,d=d)) for x,d in((190,0),(204,.7),(218,1.4)))+lin('M190 196l-10 22M220 196l10 22','#5B6A97',4.5)+flame(205,184,.5)+pth('M172 180h66q-4 22 -33 22t-33 -22z',NAVY)+lin('M174 178h62','#8794C2',4)+A(lin('M184 173h15M208 173h15','#A9492F',8),'my',.7,0,-3))
# Météo et nature
sun=at(204,26,A(''.join(lin('M0 -27v-9',GOLD,5,f'transform="rotate({a})"') for a in range(0,360,45)),'spin',8,0,360)+cir(0,0,20,GOLD,sk('#EE9328',2)))
act('canicule','Canicule','Robot qui a chaud','soleil, éventail et sueur','half','tongue',r=(180,142),l=(66,186),pose={'head':'translateY(4px) rotate(-5deg)','ant':'rotate(-30deg)'},held=pth('M0 0L-26 -26A36 36 0 0 1 24 -28z','#F7A8B8',sk('#D9483C',2)+' stroke-linejoin="round"')+lin('M0 0L-13 -34M0 0L0 -37M0 0L12 -35','#D9483C',2),mr=('rot',.5,-14,14),torso=('sc',1.6,1,1.03),back=sun,P_=drops(((54,76),(74,46),(184,96))))
leaf=lambda c:pth('M0 -9q12 8 0 18q-12 -10 0 -18z',c)+lin('M0 -6v16','#8A5A3C',1.5)
act('vent','Vent','Robot dans le vent','feuilles emportées, écharpe au vent','closed','zig',r=(172,184),l=(62,170),pose={'torso':'rotate(-7deg)','ant':'rotate(48deg)','head':'rotate(4deg)'},ant=('rot',.3,-7,7),torso=('rot',1.2,-2,3),mr=('rot',.8,-30,-4),front=box(82,127,76,15,7,'accent')+A(pth('M146 130q28 -8 52 4q-2 8 -10 10q-20 -8 -42 0z','accent'),'rot',.4,-8,9,(148,136)),P_=clip(''.join(at(0,y,A(leaf(c),'across',t,300,b,d=d),1) for y,c,t,b,d in((30,ORANGE,2.2,20,0),(96,GOLD,1.9,-24,.8),(150,'#D9483C',2.4,18,1.5),(196,ORANGE,2,-16,.4)))+''.join(at(0,y,A(lin('M0 0h34q12 0 10 -9t-12 -4','prop',3.5),'across',1.6,0,0,d=d)) for y,d in((62,.2),(172,.9)))))
act('orage','Orage','Robot sous l\'orage','éclair et gros nuage','open','wow',r=(160,122),l=(80,122),shift=-14,pose={'head':'translateY(6px)','eyes':'translate(4px,-4px) scale(1.1)'},torso=('mx',.14,-1,1),P_=at(196,60,A(pth('M4 0L-14 34h12l-6 30l26 -40H8l10 -24z','#FFE27A',sk('#EE9328',2)+' stroke-linejoin="round"'),'op',1.6,0,1.4))+at(196,34,at(0,0,cloudb.replace('class="rbt-prop-f"','fill="#5B6385"'),1.6))+''.join(A(lin(f'M{x} {y}l-3 9','prop',3.5),'my',.5,-6,18,d=d,e='linear') for x,y,d in((168,78,0),(222,80,.2),(234,120,.35),(180,130,.1),(24,60,.3),(16,130,.15))))
wing=ell(-9,-7,9,11,'#B08CE0')+ell(-7,8,6,7,'#D3BDF2')
act('papillon','Papillon','Robot et papillon','suit un papillon du regard','open','smile',r=(190,134),l=(62,182),look=('look',5,5,-6),pose={'eyes':'translateY(-4px)'},head=('rot',5,4,-4),mr=('rot',5,-3,6),P_=at(196,92,A(A(wing,'sc',.3,1,.45)+A(at(0,0,f'<g transform="scale(-1 1)">{wing}</g>'),'sc',.3,1,.45)+lin('M0 -10V12',NAVY,4)+lin('M0 -10l-5 -8M0 -10l5 -8',NAVY,1.8),'flutter',5))+''.join(lin(f'M{x} 218v-16',GREEN,3.5)+cir(x,200,6,c)+cir(x,200,2.5,GOLD) for x,c in((30,'accent'),(48,'#fff'),(204,'#F7A8B8'))))
act('bonhomme-neige','Bonhomme de neige','Robot et bonhomme de neige','termine son bonhomme','happy','smile',r=(180,146),l=(62,180),shift=-40,front=box(82,127,76,16,8,'accent')+box(94,138,15,30,4,'#D9483C'),mr=('rot',1.4,-9,9),P_=cir(200,196,25,'#fff',sk(STEEL,2.5))+cir(200,152,19,'#fff',sk(STEEL,2.5))+cir(193,148,2.4,NAVY)+cir(207,148,2.4,NAVY)+pth('M200 153l17 4l-17 3z',ORANGE)+box(186,122,28,15,2,NAVY)+lin('M179 137h42',NAVY,5)+cir(200,186,2.6,NAVY)+cir(200,198,2.6,NAVY)+lin('M181 190l-18 -14M219 190l16 -14','#8A5A3C',3.5)+lin('M185 168h30','#4E9AD4',7)+flakes(),css='\n@ .rbt-sn{animation:rbt-snow 5s linear infinite both}\n@keyframes rbt-snow{0%{transform:translate(0,-10px);opacity:0}10%,88%{opacity:1}35%{transform:translate(8px,66px)}70%{transform:translate(-4px,144px)}to{transform:translate(5px,212px);opacity:0}}')
act('arc-en-ciel','Arc-en-ciel','Robot et arc-en-ciel','l\'arc se dessine derrière lui','star','grin',r=(190,128),l=(50,128),pose={'noant':0},mr=('rot',2,-8,8),ml=('rot',2,8,-8),back=''.join(A(lin(f'M{120-r_} 190A{r_} {r_*1.62:.0f} 0 0 1 {120+r_} 190',c,8,'pathLength="100" stroke-dasharray="100 100"'),'dash',5,100,0) for r_,c in((112,'#E5533D'),(104,'#FF9F1C'),(96,GOLD),(88,GREEN),(80,'#4E9AD4')))+at(26,196,cloudb.replace('class="rbt-prop-f"','fill="#DCE4F8"'),1)+at(214,196,cloudb.replace('class="rbt-prop-f"','fill="#DCE4F8"'),1))
# Voyages
jet=pth('M-22 -3h30q14 0 16 5q-2 4 -16 4h-26l-10 -14h7z','#fff',sk('#8794C2',2)+' stroke-linejoin="round"')+pth('M-4 2l-12 13h7l16 -13z','accent')
act('voyager','Voyager','Robot en voyage','valise à roulettes, avion qui passe','open','grin',r=(186,166),l=(54,168),shift=-14,pose={'eyes':'translateX(4px)'},held=lin('M0 0v14M10 0v14M0 0h10','#8794C2',3.5)+box(-10,14,32,34,5,'accent',sk('#D9483C',2.5))+lin('M-3 22v18M6 22v18M15 22v18','#D9483C',2.5)+cir(-4,51,3.5,NAVY)+cir(16,51,3.5,NAVY),hop=('my',.6,0,-4),fl=('rot',.6,-14,6),fr=('rot',.6,6,-14),ml=('rot',1.2,-14,14),torso=('rot',1.2,-2,3),back=clip(at(0,22,A(jet,'across',5,0,-10))),head_=pth('M80 58q4 -32 40 -32t40 32z','#4E9AD4')+pth('M118 58h62q-6 10 -28 9l-34 -2z','#3A7FB5'))
whl=lambda x:at(x,206,A(cir(0,0,15,NAVY)+cir(0,0,7,STEEL)+lin('M-5 0h10M0 -5v10',NAVY,2),'spin',.5,0,360))
act('conduire','Conduire','Robot au volant','petite voiture à toute allure','open','grin',r=(150,166),l=(110,168),pose={'eyes':'translateX(6px)','torso':'translateY(6px)','ant':'rotate(-34deg)'},css='\n@ .rbt-shadow{opacity:.12;transform:scaleX(1.6)}\n@ .rbt-a-fl,@ .rbt-a-fr,@ .rbt-a-ll,@ .rbt-a-lr{opacity:0}',ant=('rot',.3,-6,6),mr=('rot',1.2,-6,6),ml=('rot',1.2,6,-6),back=wind(.5),P_=A(lin('M152 172l14 -22',NAVY,5)+lin('M157 144l18 12','#46527A',5.5)+pth('M26 182q2 -14 18 -14h104q18 0 30 10q34 2 38 14v10q0 6 -6 6H32q-6 0 -6 -6z','accent')+pth('M148 168l22 -26','none',sk(STEEL,4)+' stroke-linecap="round"')+box(40,180,60,5,2.5,'#fff','opacity=".5"')+cir(208,188,6,'#FFE27A')+box(22,196,196,7,3.5,'#D9483C'),'my',.3,0,-2)+whl(64)+whl(178))
act('bateau','Bateau','Robot en bateau','capitaine sur les vagues','open','smile',r=(188,146),l=(66,178),pose={'noant':1,'torso':'translateY(4px)'},css='\n@ .rbt-shadow{opacity:0}\n@ .rbt-a-hop{transform-origin:120px 210px}',hop=('rot',3,-4,4),mr=('rot',3,-12,10),head_=pth('M74 44q46 -26 92 0l-6 16H80z','#fff',sk(STEEL,2))+box(78,54,84,10,3,NAVY)+cir(120,44,7,GOLD),held=box(-3,-8,30,11,3,NAVY)+box(22,-11,9,17,3,GOLD),P_=clip(A(pth('M34 176h172q-8 36 -30 40H64q-22 -4 -30 -40z',WOOD)+lin('M34 176h172','#8A5A3C',8)+cir(86,194,6,'#DCE8FF',sk('#8A5A3C',3))+cir(120,194,6,'#DCE8FF',sk('#8A5A3C',3))+cir(154,194,6,'#DCE8FF',sk('#8A5A3C',3)),'rot',3,-4,4,(120,210))+A(pth(wave,BLUE,'transform="translate(0 2)"'),'mx',2.6,-26,26)+A(pth(wave,'#4E9AD4','transform="translate(8 12)"'),'mx',2,20,-24)))
act('helice','Hélice','Robot à hélice','casquette-hélice qui le soulève','open','grin',r=(184,170),l=(56,170),pose={'noant':1,'eyes':'translateY(-5px)'},head_=pth('M78 60q4 -34 42 -34v34z','accent')+pth('M120 26q38 0 42 34h-42z',GOLD)+lin('M78 60h84','#fff',6)+lin('M120 26V10','#5B6A97',4)+A(ell(98,9,22,5,'glow')+ell(142,9,22,5,'prop-f'),'eq2',.16,1,-1,(120,9),e='linear')+cir(120,9,4,'#5B6A97'),hop=('my',2.4,-8,-20),shadow=('sc',2.4,.8,.6),fl=('rot',.8,-10,12),fr=('rot',.8,12,-10),mr=('rot',.8,-16,10),ml=('rot',.8,16,-10),torso=('rot',2.4,-4,4),P_=''.join(at(x,y,A(at(0,0,cloudb.replace('class="rbt-prop-f"','fill="#C3CFEE"'),.7),'drift',3,0,50,d=d)) for x,y,d in((26,60,0),(214,90,1),(30,150,2))))
act('parachute','Parachute','Robot en parachute','descend doucement','happy','grin',r=(184,120),l=(56,120),pose={'noant':1,'torso':'translateY(4px)'},hop=('my',3,2,-7),shadow=('sc',3,.7,.55),torso=('rot',3,-5,5),fl=('rot',1.5,-10,10),fr=('rot',1.5,10,-10),back=A(lin('M38 28L56 120M202 28L184 120M88 30L62 118M152 30L178 118',STEEL,2)+pth('M26 32Q30 -10 120 -10T214 32q-16 -10 -31 0q-16 -10 -32 0q-15 -10 -31 0q-16 -10 -31 0q-16 -10 -32 0q-15 -10 -31 0z','accent')+pth('M89 32Q92 -8 120 -10T151 32q-15 -10 -31 0q-16 -10 -31 0z','#fff'),'my',3,2,-7),P_=''.join(at(x,y,A(at(0,0,cloudb.replace('class="rbt-prop-f"','fill="#C3CFEE"'),.7),'drift',3,0,-50,d=d)) for x,y,d in((26,190,0),(214,170,1),(204,214,2))))
# Fêtes
def boom(x,y,c,d,t=2.4): return at(x,y,A(''.join(lin('M0 -9V-24',c,4,f'transform="rotate({a})"')+cir(0,-31,2.5,c,f'transform="rotate({a})"') for a in range(0,360,45)),'burst',t,d=d,e='ease-out'))
act('feu-artifice','Feu d\'artifice','Robot devant un feu d\'artifice','bouquets colorés','star','wow',r=(188,140),l=(52,140),head=('rot',2.4,-4,4),mr=('rot',1.2,-8,8),ml=('rot',1.2,8,-8),back=boom(40,34,'#E5533D',0)+boom(200,30,GOLD,.6)+boom(202,116,GREEN,1.2)+boom(38,128,'#4E9AD4',1.8)+boom(120,24,'#B08CE0',1.5))
act('trinquer','Trinquer','Robot qui trinque','lève son verre pétillant','happy','grin',r=(184,134),l=(62,180),held=lin('M0 6v16M-8 24h16','#8794C2',3.5)+pth('M-11 -26h22q2 28 -11 33q-13 -5 -11 -33z','#DCE8FF','opacity=".9" '+sk('#8794C2',2))+pth('M-10 -16h20q0 17 -10 21q-10 -4 -10 -21z',GOLD)+''.join(at(x,0,A(cir(0,0,2,'#fff'),'drift',1.2,0,-26,d=d)) for x,d in((-4,0),(4,.6))),mr=('throw',2,-12,8),head=('rot',2,-3,6),P_=conf(3))
cup=lin('M94 162h-10q0 22 18 22M146 162h10q0 22 -18 22',GOLD,5.5)+pth('M94 154h52q2 34 -26 38q-28 -4 -26 -38z',GOLD,sk('#EE9328',2.5))+box(115,190,10,9,0,'#EE9328')+box(100,198,40,10,3,'#8A5A3C')
act('trophee','Trophée','Robot champion','brandit sa coupe','star','laugh',r=(188,136),l=(56,140),shift=-12,held='<g transform="translate(0 -4) scale(.68) translate(-120 -208)">'+cup+at(120,170,STAR.replace(GOLD,'#fff'),.8)+'</g>',mr=('rot',.8,-8,8),ml=('rot',.8,10,-10),hop=('my',.8,0,-8),head=('rot',.8,-6,6),P_=conf())
# Gestes et quotidien
act('reverence','Révérence','Robot qui fait une révérence','s\'incline poliment','closed','smile',r=(126,170),l=(52,160),head=('bow',3.6,17,'4deg'),torso=('bow',3.6,4,'0deg'),ml=('rot',3.6,0,-14),fr=('rot',3.6,0,10))
act('garde-a-vous','Garde-à-vous','Robot au garde-à-vous','salut réglementaire','open','flat',r=(172,103),l=(70,186),pose={'noant':1},head_=pth('M72 60q-4 -26 48 -28q50 0 56 14q4 10 -12 14z','#4C7A5A')+box(74,56,92,8,3,'#38594A')+cir(98,48,5,GOLD),torso=('sc',2.4,1.02,1.035),mr=('throw',2.4,26,0),head=('my',2.4,0,-2),fr=('throw',2.4,-18,0))
act('dab','Dab','Robot qui dab','bras tendus, tête baissée','closed','smile',r=(116,122),l=(42,122),pose={'head':'translate(-4px,7px) rotate(-14deg)','torso':'rotate(-5deg)'},hop=('my',.6,0,-4),mr=('rot',1.2,3,-4),ml=('rot',1.2,6,-6),head=('rot',1.2,-3,3),P_=up(STAR,2,((30,70,.9),(206,90,.9),(196,40,.7))))
act('tope-la','Tope là','Robot qui tape dans la main','high five','happy','grin',r=(188,122),l=(62,180),shift=-16,mr=('rot',1.2,-18,6),torso=('rot',1.2,-3,4),P_=clip(A(lin('M262 176L212 122','limb',11)+cir(206,116,11,'glow',sk('#3FB9A8',2)),'mx',1.2,26,-8))+at(190,100,A(STAR,'op',1.2,-1,1.2),1.4))
vee=lin('M-3 -6L-10 -23M3 -6L7 -24','#EE9328',7)+lin('M-3 -6L-10 -23M3 -6L7 -24','#FFB43D',4.5)
act('victoire','Victoire','Robot victorieux','double V de la victoire','wink','grin',r=(188,130),l=(52,130),held=vee,heldl=f'<g transform="scale(-1 1)">{vee}</g>',mr=('rot',.8,-9,9),ml=('rot',.8,9,-9),head=('rot',1.6,-7,7),hop=('my',.8,0,-7),P_=up(STAR,2,((28,60,.8),(212,56,.8))))
act('bain','Bain','Robot dans son bain','mousse, canard et bonnet','closed','smile',r=(178,162),l=(62,162),pose={'noant':1},css='\n@ .rbt-shadow{opacity:0}',mr=('rot',2.4,-14,10),ml=('rot',2.4,10,-14),head=('rot',2.4,-4,4),head_=pth('M66 66q-6 -46 54 -46t54 46z','#F7A8B8')+box(62,60,116,10,5,'#fff',sk('#F7A8B8',2))+cir(100,40,4,'#fff')+cir(124,34,4,'#fff')+cir(146,46,4,'#fff'),P_=''.join(at(x,140,A(bub(r_),'drift',3.4,q,-70,d=d)) for x,r_,q,d in((40,8,-8,0),(200,10,8,1.1),(180,6,10,2.2)))+at(176,166,A(ell(0,0,15,9,GOLD)+cir(9,-11,8,GOLD)+cir(11,-13,1.6,NAVY)+pth('M16 -12q8 0 7 3q-3 3 -8 1z',ORANGE),'my',1.6,-2,3))+''.join(cir(x,174,r_,'#fff',sk('#CBD8F2',1.5)) for x,r_ in((48,12),(68,14),(92,12),(114,14),(138,12),(158,14),(180,11),(196,10)))+pth('M28 176h184q-2 38 -26 40H54q-24 -2 -26 -40z','#fff',sk(STEEL,3))+lin('M26 176h188',STEEL,7)+lin('M62 216l-5 6M178 216l5 6','#8794C2',6))
act('brosser-dents','Brosse à dents','Robot qui se brosse les dents','mousse et sourire éclatant','happy','none',r=(160,130),l=(62,182),head_=box(103,101,34,14,5,'#fff',sk('glow' if 0 else '#7DF3E1',2.5))+lin('M112 102v12M120 102v12M128 102v12','#C3CFEE',1.8),held=lin('M4 2L-24 -18','#4E9AD4',5.5)+lin('M-20 -20l-10 -7','#fff',9),mr=('rot',.3,-9,9),head=('rot',1.8,-3,3),P_=''.join(at(x,118,A(cir(0,0,r_,'#fff',sk('#9CC4EC',1.5)),'drift',1.8,q,20,d=d)) for x,r_,q,d in((108,4.5,-8,0),(130,5.5,6,.6),(120,3.5,0,1.2)))+A(at(84,92,STAR,.7),'flash',1.8,o=(84,92)))

# --- Informatique et développement --------------------------------------------
KF.update({'dash2':'0%{stroke-dashoffset:var(--a)}38%,92%{stroke-dashoffset:var(--b)}to{stroke-dashoffset:var(--a)}','tidy':'0%,18%,to{transform:translateX(var(--a)) rotate(var(--b))}42%,88%{transform:none}',
'stack':'0%{transform:translateY(-46px);opacity:0}12%{opacity:1}28%{transform:translateY(0);animation-timing-function:ease-out}34%{transform:translateY(-5px)}40%,90%{transform:none;opacity:1}to{transform:none;opacity:0}',
'pass':'0%{transform:translate(0,0);opacity:0}8%{opacity:1}25%{transform:translate(43px,-28px)}50%{transform:translate(86px,-38px)}75%{transform:translate(129px,-28px)}92%{opacity:1}to{transform:translate(172px,0);opacity:0}',
'off':'0%,28%,78%,to{opacity:1}34%,68%{opacity:0}71%{opacity:1}74%{opacity:.2}'})
UNIT['tidy']='px'
BRACE='M-4 -9q-5 0 -5 4t-4 5q4 0 4 5t5 4M4 -9q5 0 5 4t4 5q-4 0 -4 5t-5 4'
TAG='M-6 -7l-7 7l7 7M6 -7l7 7l-7 7M3 -9l-6 18'
DASH='pathLength="100" stroke-dasharray="100 100"'
RED='#E5533D'
def rack(x,y,n=3,w=44): return box(x-w/2,y,w,n*13+5,4,NAVY,sk('#8794C2',2.5))+''.join(box(x-w/2+4,y+4+i*13,w-8,10,2,'#46527A')+lin(f'M{x-w/2+8} {y+9+i*13}h{w*.35:.0f}','#8794C2',2.5)+A(cir(x+w/2-9,y+9+i*13,2.4,'glow'),'op',.8,1,.1,d=i*.27) for i in range(n))
def mur(g,h=74): return box(158,20,78,h,8,'screen',sk('#8794C2',3))+box(158,20,78,10,4,'#5B6A97')+''.join(cir(165+i*7,25,2,c) for i,c in enumerate(('accent',GOLD,GREEN)))+g
def boite(x,y,w,h,c): return box(x,y,w,h,3,c,sk(NAVY,2))+lin(''.join(f'M{x+w*k/6:.1f} {y+5}v{h-10}' for k in range(1,6)),'#fff',2,'opacity=".45"')
portable=box(80,170,80,40,7,STEEL)+cir(120,189,6,'light')+box(72,207,96,8,4,'#8794C2')
POINTE=dict(r=(184,140),l=(62,180),shift=-36,mr=('rot',2.4,6,-8),pose={'eyes':'translate(7px,-3px)'})
# Code
act('programmer','Programmer','Robot qui programme','accolades et chevrons qui fusent','open','read',r=(134,167),l=(106,167),pose={'eyes':'translateY(5px) scaleY(.75)','head':'translateY(3px)'},mr=('rot',.28,-6,10),ml=('rot',.32,-10,6),look=('mx',1.4,-4,4),ant=('rot',.3,-2,2),P_=portable+''.join(at(x,y,A(lin(d,c,3.5),'drift',2.6,5,-36,d=q)) for x,y,d,c,q in((28,84,BRACE,'prop',0),(212,76,TAG,'accent',.65),(38,140,TAG,'prop',1.3),(206,134,BRACE,'accent',1.95))))
act('git-branche','Branche Git','Robot qui crée une branche','graphe de commits qui bifurque','open','smile',**POINTE,P_=lin('M184 208V30','#8794C2',5)+A(lin('M184 158q0 -22 32 -32V48','accent',5,DASH),'dash2',4,100,0)+''.join(cir(184,y,8,'prop-f',sk('#fff',2.5)) for y in(194,158,100,46))+''.join(A(cir(216,y,8,'accent',sk('#fff',2.5)),'pop',4,o=(216,y),d=q) for y,q in((108,0),(62,3.8))))
act('fusionner','Fusionner','Robot qui fusionne une branche','deux branches qui se rejoignent','happy','grin',r=(184,140),l=(62,180),shift=-36,mr=('rot',2,6,-8),hop=None,P_=lin('M184 208V34','#8794C2',5)+A(lin('M216 208V116q0 -22 -32 -34','accent',5,DASH),'dash2',4,100,0)+''.join(cir(184,y,8,'prop-f',sk('#fff',2.5)) for y in(194,140))+''.join(cir(216,y,8,'accent',sk('#fff',2.5)) for y in(194,146))+A(cir(184,78,13,GREEN,sk('#fff',2.5))+lin('M178 78l4.5 5l8 -9','#fff',4),'pop',4,o=(184,78)))
fiche=lambda c,k:box(-16,-34,32,38,4,'#fff',sk(c,3))+lin('M-9 -24h18M-9 -16h12',STEEL,3)+lin(k,c,4)
act('conflit','Conflit','Robot face à un conflit Git','deux versions qui s\'entrechoquent','angry','zig',r=(172,164),l=(68,164),held=fiche(RED,'M6 -9l-6 5l6 5'),heldl=fiche('#4E9AD4','M-6 -9l6 5l-6 5'),mr=('rot',1.2,-12,34),ml=('rot',1.2,12,-34),head=('mx',.2,-1,1),P_=at(120,140,A(pth('M0 -20L5 -7L18 -13L10 0L18 13L5 7L0 20L-5 7L-18 13L-10 0L-18 -13L-5 -7Z','#FFE27A',sk('#EE9328',2)),'sc',1.2,0,1.05)))
act('commit','Commit','Robot qui fait un commit','ajoute un point à l\'historique','wink','smile',r=(170,182),l=(70,182),head=('rot',3,-4,4),P_=box(64,162,112,40,10,'screen',sk('#8794C2',3))+lin('M76 182h88','#5B6A97',4)+''.join(cir(82+i*25,182,7,'prop-f',sk('#fff',2)) for i in range(3))+A(cir(157,182,9.5,'accent',sk('#fff',2.5)),'pop',3,o=(157,182))+at(157,150,A(STAR,'flash',3,d=.9)))
act('revue-code','Revue de code','Robot qui relit du code','lignes ajoutées et supprimées, à la loupe','open','read',r=(182,128),l=(62,180),shift=-36,pose={'eyes':'translate(5px,3px)'},held=lin('M0 0L10 -13','#8A5A3C',6)+cir(18,-24,13,'#DCE8FF','opacity=".45"')+cir(18,-24,13,'none',sk('#8794C2',4)),mr=('rot',3,-9,8),P_=mur(''.join(lin(f'M174 {y}h{w}',c,4)+lin(k.format(y=y),c,2.5) for y,w,c,k in((42,38,GREEN,'M164 {y}h5M166.5 {y}m0 -2.5v5'),(53,46,'#8794C2','M0 0'),(64,28,RED,'M164 {y}h5'),(75,42,GREEN,'M164 {y}h5M166.5 {y}m0 -2.5v5'),(85,30,'#8794C2','M0 0')))))
act('tester','Tester','Robot qui lance les tests','les tests passent au vert un à un','open','grin',r=HR,l=HL,pose=LOOKDOWN,head=('rot',2.4,-3,4),P_=box(86,150,68,58,6,'#fff',sk('#8794C2',3))+''.join(cir(99,y,6.5,'none',sk(STEEL,2))+lin(f'M112 {y}h{w}',STEEL,4)+A(cir(99,y,7.5,GREEN)+lin(f'M95.5 {y}l2.5 3l5 -6','#fff',2.8),'pop',3.6,o=(99,y),d=3.6-i*.4 if i else 0) for i,(y,w) in enumerate(((163,30),(179,22),(195,32)))))
act('refactoriser','Refactoriser','Robot qui refactorise','remet les blocs de code en ordre','happy','smile',r=(168,180),l=(72,180),head=('rot',3,-4,4),P_=''.join(A(box(x,y,w,13,3.5,c)+lin(f'M{x+7} {y+6.5}h{w-16}','#fff',2.5,'opacity=".7"'),'tidy',3.6,a,b,(120,y+6)) for x,y,w,c,a,b in((86,158,52,'accent',-13,'-17deg'),(96,174,58,'prop-f',14,'14deg'),(96,190,46,GREEN,-10,'20deg')))+at(168,152,A(STAR,'flash',3.6,o=(0,0))))
act('api','API','Robot qui appelle une API','requêtes et réponses entre deux systèmes','open','smile',r=(190,140),l=(50,140),look=('mx',2.4,-7,7),mr=('rot',2.4,8,-8),ml=('rot',2.4,8,-8),P_=box(4,66,42,34,6,'prop-f',sk('#5B6A97',2.5))+at(25,83,lin(TAG,'#fff',3),.85)+box(194,66,42,34,6,'accent',sk('#D9483C',2.5))+at(215,83,lin(BRACE,'#fff',3),.85)+at(34,56,A(box(-6,-5,12,10,2.5,GOLD,sk('#EE9328',1.5)),'pass',2.4,e='linear'))+f'<g transform="translate(206 56) scale(-1 1)">{A(box(-6,-5,12,10,2.5,GREEN,sk("#27A677",1.5)),"pass",2.4,d=1.2,e="linear")}</g>')
act('documenter','Documenter','Robot qui documente','rédige une page bien structurée','open','side',r=(182,128),l=(62,180),shift=-36,pose={'eyes':'translate(6px,2px)'},held=lin('M-7 12L11 -16',GOLD,5.5)+lin('M11 -16l3 -4','#33406B',4),mr=('rot',.7,-6,8),P_=box(162,22,70,86,5,'#fff',sk('#8794C2',3))+lin('M171 35h30','accent',6)+''.join(A(lin(f'M171 {y}h{w}',c,3.5),'sx',4.8,.02,1,(171,y),d=q) for y,w,c,q in((50,52,STEEL,0),(60,44,STEEL,.2),(86,50,STEEL,.6),(96,34,STEEL,.8)))+box(171,67,52,12,3,'#E4E9F7')+lin('M176 73h22','prop',3))
duck=ell(0,0,21,14,GOLD)+pth('M-20 -4q-9 -4 -8 -12q8 2 14 6z',GOLD)+cir(13,-17,12,GOLD)+cir(17,-20,2.2,NAVY)+pth('M23 -17q11 -1 10 4q-4 4 -11 1z',ORANGE)+lin('M-9 -1q7 7 14 0','#EE9328',2.5)
act('canard','Canard en plastique','Robot qui explique son bug','débogage au canard en plastique','open','voice',r=(178,170),l=(58,166),shift=-34,css=VOICE,pose={'eyes':'translate(7px,4px)'},mr=('rot',1.4,-16,8),ml=('rot',2.2,-12,14),P_=box(180,204,48,12,3,WOOD)+at(203,190,f'<g transform="scale(-1 1)">{A(duck,"rot",2.8,-4,6,(0,12))}</g>')+at(196,54,A(bubble('prop-f','transform="scale(-1 1)"')+at(0,-1,lin(BRACE,'#fff',3.5)),'sc',2.8,1,1.08)))
# DevOps et infrastructure
act('pipeline','Pipeline CI/CD','Robot et son pipeline','étapes validées l\'une après l\'autre','open','grin',r=(184,182),l=(56,182),pose=LOOKDOWN,look=('sx',4,1,1),P_=box(46,162,148,40,12,'screen',sk('#8794C2',3))+lin('M66 182h108','#46527A',5)+A(lin('M66 182h108',GREEN,5),'sx',4,.02,1,(66,182))+''.join(cir(66+i*36,182,10,'#46527A',sk('#8794C2',2))+A(cir(66+i*36,182,11,GREEN)+lin(f'M{61+i*36} 182l3.5 4l7 -8','#fff',3.2),'pop',4,o=(66+i*36,182),d=(4-i*.45) if i else 0) for i in range(4)))
act('conteneur','Conteneurs','Robot qui empile des conteneurs','un nouveau conteneur sur la pile','open','smile',r=(178,168),l=(62,168),pose=LOOKDOWN,mr=('rot',3,-10,6),ml=('rot',3,10,-6),P_=boite(62,190,56,26,'prop-f')+boite(122,190,56,26,GREEN)+A(boite(92,162,56,26,'accent'),'stack',3))
act('orchestrer','Orchestrer','Robot chef d\'orchestre','dirige les conteneurs à la baguette','closed','smile',r=(186,136),l=(54,136),front=pth('M120 146l-15 -9v18zM120 146l15 -9v18z','#D9483C')+cir(120,146,4,'#B93A30'),held=lin('M0 0L16 -26','#fff',4)+lin('M-2 4l4 -8',WOOD,6),mr=('rot',1.6,-22,18),ml=('rot',1.6,-18,22),torso=('rot',1.6,-4,4),head=('rot',1.6,4,-5),P_=''.join(at(x,y,A(boite(-15,-9,30,18,c),'my',1.6,-7,8,d=q)) for x,y,c,q in((22,40,'prop-f',0),(20,92,'accent',.4),(216,34,GREEN,.8),(219,196,GOLD,1.2),(22,200,GREEN,.6))))
act('rollback','Rollback','Robot qui revient en arrière','la flèche remonte le temps','open','flat',r=HR,l=HL,look=('look',3,6,-6),head=('rot',3,3,-5),fl=('rot',1,0,-14),P_=cir(120,182,27,'screen',sk('#8794C2',3))+A(lin('M103 172A19.5 19.5 0 1 1 101 186','accent',5)+lin('M101 160v13h13','accent',5),'spin',2.4,0,-360,(120,182))+lin('M120 173v10l6 4','#fff',3.5))
act('monitorer','Monitorer','Robot qui surveille ses serveurs','courbe en direct et voyants','open','flat',r=(144,170),l=(96,170),shift=-36,pose={'eyes':'translateX(6px)'},look=('mx',3,-4,4),P_=mur(A(lin('M164 58h14l5 -14l8 26l6 -17l4 5h27','glow',3.5,DASH),'dash',2.4,100,0)+''.join(A(box(166+i*12,78,7,12,2,c),'eq',t,.4,1,(0,90)) for i,(c,t) in enumerate((('accent',.9),(GOLD,.7),(GREEN,1.1),('prop-f',.8),('glow',.6)))),80)+lin('M197 102v20M182 122h30','#8794C2',5))
bonnet=pth('M74 60q6 -40 50 -44q44 -2 66 34q-22 -8 -30 10z','#4E6FB8')+lin('M92 38l10 18M118 22l6 34M144 24l-2 32','#8FA8E0',3.5)+box(68,54,102,12,6,'#fff',sk(STEEL,2))
act('astreinte','Astreinte','Robot d\'astreinte','réveillé par une alerte en pleine nuit','half','wow',r=(186,146),l=(66,180),pose={'noant':1},head_=bonnet+A(cir(192,52,8,'#fff',sk(STEEL,2)),'rot',1.4,-6,8,(170,44)),held=A(box(-13,-30,26,42,5,NAVY,sk('#8794C2',2.5))+box(-9,-25,18,28,2,RED)+lin('M0 -20v11M0 -3v.1','#fff',4),'rot',.14,-7,7),mouth=('sc',3,.5,1.1),P_=pth('M34 10a17 17 0 1 0 14 27a14 14 0 0 1 -14 -27z','#FFE27A',sk('#E9C46A',1.5))+A(lin('M206 92q7 5 8 14M213 82q11 8 13 23','accent',4),'op',.5,1,.1)+A(at(60,66,STAR,.5),'op',2,.1,1)+A(at(18,92,STAR,.45),'op',2,1,.1))
act('incident','Incident','Robot en pleine panne','serveur en feu, gyrophare et extincteur','open','wow',r=(178,152),l=(118,176),shift=-36,pose={'noant':1,'eyes':'translateX(6px) scale(1.08)'},head_=A(pth('M120 40L62 14V54zM120 40L178 14V54z','accent','opacity=".28"'),'sx',.7,1,-1,(120,40))+pth('M104 54v-12a16 16 0 0 1 32 0v12z',RED)+box(98,52,44,8,3,'#8794C2')+A(cir(120,42,6,'#fff'),'op',.35,1,.2),held=box(-26,-4,17,34,6,RED,sk('#B93A30',2))+lin('M-17 -4v-7h12','#5B6A97',4)+lin('M-6 -10L10 -4',NAVY,6),torso=('mx',.16,-1,1),mr=('rot',.4,-4,4),P_=rack(208,164,3,46)+flame(200,164,.8)+flame(218,166,.6)+''.join(at(164,146,A(cir(0,0,6,'#E4ECFB',sk('#B4C1E6',1.2)),'drift',.9,34+i*3,14+i*6,d=i*.22)) for i in range(4)))
mini=box(-3,-24,2.5,8,1,'limb')+cir(-1.7,-26,3,'accent')+box(-17,-17,34,25,9,'shell',sk('#EE9328',2))+box(-12,-12,24,14,6,'screen')+box(-7,-9,4,7,2,'glow')+box(3,-9,4,7,2,'glow')+box(-10,9,20,13,6,'shell',sk('#EE9328',2))
act('echelle','Mise à l\'échelle','Robot qui se multiplie','des répliques apparaissent','happy','grin',r=(188,132),l=(52,132),mr=('rot',2,8,-8),ml=('rot',2,-8,8),hop=('my',1,0,-4),P_=''.join(at(x,y,A(mini,'pop',4,d=q)) for x,y,q in((28,200,0),(212,200,3.75),(22,60,3.5),(218,60,3.25))))
act('repartir','Répartition de charge','Robot qui répartit le trafic','envoie les requêtes à gauche, à droite','open','side',r=(182,140),l=(58,140),look=('look',2.4,-7,7),mr=('rot',2.4,16,-10),ml=('rot',2.4,10,-16),P_=rack(26,172,3,42)+rack(214,172,3,42)+''.join(at(x,132,A(cir(0,0,6,c,sk('#fff',1.5)),'drift',1.2,dx,36,d=q)) for x,dx,c,q in((52,-24,'accent',0),(52,-24,GOLD,.6),(188,24,'accent',.3),(188,24,GOLD,.9))))
act('planifier','Tâche planifiée','Robot et sa tâche planifiée','horloge qui déclenche un engrenage','open','smile',**POINTE,P_=cir(196,56,33,'#fff',sk('#5B6A97',4.5))+''.join(lin('M0 -27v4','#8794C2',3,f'transform="translate(196 56) rotate({a})"') for a in range(0,360,45))+at(196,56,A(lin('M0 3V-20',NAVY,4),'spin',2.4,0,360)+A(lin('M0 2V-13','accent',5),'spin',14.4,0,360)+cir(0,0,4,NAVY))+at(204,150,A(pth(gear(0,0,15,22)+'M7 0a7 7 0 1 0 -14 0a7 7 0 1 0 14 0Z','prop-f','fill-rule="evenodd"'),'spin',4,0,360))+at(178,176,A(pth(gear(0,0,9,14),GOLD),'spin',2.6,0,-360)))
act('migrer','Migrer vers le cloud','Robot qui migre des serveurs','les serveurs montent dans le nuage','happy','smile',r=(186,140),l=(62,176),shift=-30,mr=('rot',2,8,-10),P_=''.join(at(204,166,A(box(-14,-11,28,22,4,NAVY,sk('#8794C2',2.5))+lin('M-8 -4h9M-8 4h9','#8794C2',2.5)+cir(8,-4,2,'glow')+cir(8,4,2,GREEN),'drift',3,-4,-118,d=i)) for i in range(3))+rack(204,186,2,46)+at(196,30,A(cloudb.replace('class="rbt-prop-f"','fill="#8FA0DE"'),'sc',1,1.2,1.3)))
# Données et IA
grille=box(160,38,74,52,2,'#fff')+box(160,38,74,12,2,'prop-f')+lin('M184 38v52M209 38v52M160 63h74M160 76h74',STEEL,1.8)
act('requete','Requête','Robot qui interroge une base','lignes sélectionnées dans une table','open','smile',**POINTE,P_=mur('',76)+grille+A(box(160,50,74,13,0,GOLD,'opacity=".6"'),'my',2.4,0,26)+lin('M197 98v14','#8794C2',4)+at(77,-70,cyl(186)))
couches=((166,(38,62,86)),(197,(28,50,74,96)),(228,(50,74)))
liens=''.join(lin(f'M{couches[k][0]} {y}L{couches[k+1][0]} {z}','#8794C2',1.6) for k in(0,1) for y in couches[k][1] for z in couches[k+1][1])
act('reseau-neurones','Réseau de neurones','Robot qui apprend','les neurones s\'activent couche par couche','open','side',r=(134,131),l=(110,176),shift=-38,pose={'eyes':'translate(7px,-4px)','head':'rotate(-4deg)'},mr=('rot',1.8,0,-6),P_=liens+''.join(cir(x,y,7,NAVY,sk('#8794C2',2))+A(cir(x,y,7.5,c),'op',1.8,-.3,1,d=1.8-k*.4+j*.07) for k,((x,ys),c) in enumerate(zip(couches,('glow',GOLD,'accent'))) for j,y in enumerate(ys)))
act('generer','Générer','Robot qui génère une image','une image naît d\'une étincelle','star','smile',r=(182,134),l=(60,170),shift=-36,mr=('rot',1.6,-10,10),held=at(4,-14,A(STAR,'sc',.8,.8,1.3),1.1),P_=box(160,26,74,66,7,'#CFE6FA',sk('#8794C2',3))+A(cir(216,44,8,GOLD),'pop',4.8,o=(216,44))+A(pth('M162 90L184 56L200 78L212 64L232 90z',GREEN),'pop',4.8,o=(197,90),d=4.5)+A(pth('M162 90L178 72L194 90z','#27A677'),'pop',4.8,o=(178,90),d=4.2)+''.join(at(x,y,A(STAR,'op',1.6,0,1,d=q),k) for x,y,k,q in((160,22,.8,0),(236,30,.6,.5),(230,98,.7,1))))
act('file-attente','File d\'attente','Robot devant une file de messages','traite les colis sur un tapis roulant','open','flat',r=(150,166),l=(90,166),pose=LOOKDOWN,look=('mx',1.5,-6,6),mr=('throw',1.5,-16,12),ml=('rot',1.5,-6,6),P_=clip(''.join(at(0,188,A(box(-11,-10,22,19,3,'#D9A860',sk(WOOD,2))+lin('M0 -10v7',WOOD,4),'across',4.5,0,0,d=i*1.5,e='linear')) for i in range(3))+box(-10,198,260,16,8,'#5B6A97')+''.join(at(x,206,A(cir(0,0,5.5,STEEL)+lin('M-4 0h8',NAVY,2),'spin',1,0,360)) for x in range(14,240,30))))
# Réseau, sécurité et matériel
def briques(): return ''.join(box(x,y,30,11,1.5,c) for j,y in enumerate((180,193,206)) for x,c in zip(range(28-(j%2)*15,214,32),('#C95A45','#B54B38','#D26A52','#C95A45','#B54B38','#D26A52')) if x>12 and x<206)
act('pare-feu','Pare-feu','Robot derrière un pare-feu','mur enflammé qui bloque les intrus','angry','smile',r=(116,166),l=(121,172),head=('rot',2.4,-4,4),P_=''.join(flame(x,182,k) for x,k in((40,.55),(78,.7),(120,.6),(160,.72),(200,.55)))+box(12,177,216,41,3,'#E9DCC0')+briques()+''.join(at(x,120,A(pth(SPIKE,'accent'),'drift',1.6,dx,-46,d=q),1.1) for x,dx,q in((30,-14,0),(210,14,.8))))
globe=cir(120,180,26,'#4E9AD4',sk('#3A7FB5',2.5))+lin('M94 180h52M120 154v52M120 154q-22 26 0 52M120 154q22 26 0 52M100 166h40M100 194h40','#DCE8FF',2)
act('vpn','VPN','Robot connecté par VPN','globe verrouillé dans un tunnel','open','smile',r=HR,l=HL,back=''.join(A(cir(120,108,104,'none',sk(c,5)+' stroke-dasharray="18 12"'),'sc',3,.62,1,(120,108),d=q) for c,q in(('#7F8FD0',0),(GREEN,1.5))),pose=LOOKDOWN,P_=A(globe,'my',2.4,0,-3)+A(lin('M137 196v-6a8 8 0 0 1 16 0v6','#8794C2',4)+box(132,195,26,19,4,GOLD,sk('#EE9328',2))+cir(145,204,3,NAVY),'sc',2.4,1,1.1,(145,204)))
bit=lambda b,c:lin('M0 -6V6M-3 -4L0 -6' if b else 'M0 -6q-5 0 -5 6t5 6t5 -6t-5 -6',c,3)
act('chiffrer','Chiffrer','Robot qui chiffre des données','pluie de 0 et de 1, clé en main','half','side',r=(188,144),l=(62,180),back=''.join(at(x,y-10,A(bit(i%2,GREEN),'drift',2.4,0,62,d=q)) for i,(x,y,q) in enumerate(((14,20,0),(14,110,1.2),(36,60,.6),(36,150,1.8),(204,14,.9),(228,50,.3),(228,130,1.5),(206,176,2.1),(56,10,1.5),(184,176,.4)))),held=A(cir(0,-17,10,'none',sk(GOLD,6))+lin('M0 -28V-58M0 -56h11M0 -45h9',GOLD,6),'rot',2.4,-14,14,(0,0)),head=('rot',2.4,-4,4))
empreinte=lin('M108 190v-9a12 12 0 0 1 24 0v5M113 197v-15a7 7 0 0 1 14 0v11M120 182v18M103 182a17 17 0 0 1 34 0','glow',2.8)
act('authentifier','S\'authentifier','Robot qui s\'authentifie','lecture d\'empreinte puis accès accordé','open','smile',r=HR,l=HL,pose=LOOKDOWN,head=('rot',4,-3,3),P_=box(92,154,56,54,9,'screen',sk('#8794C2',3))+empreinte+A(box(95,170,50,3.5,1.5,'accent'),'my',1.6,-10,30)+check(148,158,4))
germe=''.join(lin('M0 -14v-8','#4FA36A',4,f'transform="rotate({a})"')+cir(0,-24,3.5,'#4FA36A',f'transform="rotate({a})"') for a in range(0,360,45))+cir(0,0,16,'#6CC788',sk('#4FA36A',2.5))+lin('M-9 -6l6 3M9 -6l-6 3',NAVY,2.8)+cir(-5,0,2.4,NAVY)+cir(5,0,2.4,NAVY)+lin('M-5 8q5 -5 10 0',NAVY,2.8)
act('antivirus','Antivirus','Robot qui élimine un virus','pulvérise un vilain virus','angry','side',r=(180,152),l=(60,176),shift=-38,pose={'eyes':'translateX(6px)'},held=box(-9,-12,17,34,5,'#4E9AD4',sk('#3A7FB5',2))+box(-6,-21,11,9,2,'#fff',sk(STEEL,2))+box(-9,0,17,7,0,'#fff'),mr=('rot',.5,-5,5),P_=at(208,96,A(A(germe,'rot',.3,-9,9),'sc',2.4,1.05,.7))+''.join(at(156,124,A(cir(0,0,4.5,'#9CD3F5'),'drift',.8,28,-14-i*8,d=i*.2)) for i in range(4)))
act('redemarrer','Redémarrer','Robot qui redémarre','s\'éteint puis se rallume','open','smile',r=HR,l=HL,look=('off',4),mouth=('off',4),led=('off',4),bulb=('off',4),torso=('bow',4,5,'0deg'),blink=None,P_=cir(120,182,25,'screen',sk('#8794C2',3))+A(lin('M111 173a13 13 0 1 0 18 0M120 167v14','accent',5),'sc',4,1,1.12,(120,182)))

# --- Dev, suite, et petites catégories ----------------------------------------
_inf=''.join(f'{k*6.25:g}%{{transform:translate({48*math.sin(k*math.pi/8):.1f}px,{17*math.sin(k*math.pi/4):.1f}px)}}' for k in range(16))+'to{transform:translate(0,0)}'
KF.update({'souffle':'0%,16%,90%,to{transform:scale(0);opacity:0}30%,72%{transform:scale(1);opacity:1}82%{transform:scale(1.05,.3);opacity:0}','inf':_inf,'scroll':'to{transform:translateY(var(--b))}','toggle':'0%,40%,to{transform:none}50%,90%{transform:translateX(var(--b))}','on':'0%,40%,to{opacity:0}50%,90%{opacity:1}'})
UNIT.update({'scroll':'px','toggle':'px'})
KF['dy']='0%{transform:translateY(var(--a))}70%,92%{transform:translateY(var(--b))}to{transform:translateY(var(--a))}'
UNIT['dy']='px'
# Code
act('pair-programming','Pair programming','Robot qui code à deux','un petit collègue à côté de lui','happy','smile',r=(172,176),l=(62,180),shift=-40,mr=('rot',.4,-6,6),look=('look',2.4,-5,6),P_=at(202,176,A(mini,'rot',1.6,-6,6,(0,20)),1.75)+box(176,196,52,22,4,STEEL,sk('#8794C2',2))+cir(202,207,3.5,'light')+at(170,24,A(bubble('prop-f','transform="scale(-1 1)"')+at(0,-1,lin(BRACE,'#fff',3.5)),'sc',2.4,.95,.7))+at(214,78,A(bubble('accent','')+at(0,-1,lin(TAG,'#fff',3.5)),'sc',2.4,.6,.8)))
colis=lambda c:box(-12,-10,24,20,3,c,sk(NAVY,2))+lin('M0 -10V-2M-12 -2H12','#fff',2.5,'opacity=".6"')
act('dependances','Dépendances','Robot et ses dépendances','l\'arbre des paquets se déploie','open','wow',**POINTE,P_=A(lin('M196 44V66M170 88V66H222V88M196 66V88M170 108v22M222 108v22M196 108v22','#8794C2',3.5,DASH),'dash2',4.4,100,0)+at(196,34,colis('accent'))+''.join(A(at(x,98,colis('prop-f'),.95),'pop',4.4,o=(x,98)) for x in(170,196,222))+''.join(A(at(x,140,colis(c),.85),'pop',4.4,o=(x,140),d=4.1) for x,c in((170,GREEN),(196,GOLD),(222,GREEN))))
nouilles=''.join(lin(d,c,5) for d,c in(('M88 172q8 -20 20 -4t22 -6t20 8','#FFD98A'),('M92 166q14 12 26 -6t28 10','#F2B84B'),('M98 176q4 -26 24 -16t24 14','#FFD98A'),('M90 178q20 -14 32 -4t28 -4','#F2B84B')))
act('spaghetti','Code spaghetti','Robot face à du code spaghetti','démêle un plat de code emmêlé','spiral','zig',css='\n@ .rbt-spi{animation:rbt-k-spin 2.4s linear infinite;--b:360deg}',r=(172,152),l=(80,186),held=lin('M10 -28L-14 14',STEEL,4)+lin('M-18 8l-5 9M-14 12l-4 9M-10 13l-3 9',STEEL,2.5),mr=('rot',.9,-8,12),head=('rot',2.4,-5,5),P_=nouilles+A(at(112,160,lin(BRACE,'accent',3),.8),'my',1.4,2,-4)+A(at(136,164,lin(TAG,'prop',3),.8),'my',1.7,-4,2)+pth('M78 176h84q-4 32 -30 34h-24q-26 -2 -30 -34z','#fff',sk(STEEL,2.5))+lin('M86 187h68','accent',4))
act('debordement','Débordement de pile','Robot et sa pile qui déborde','la pile vacille et perd des blocs','open','wow',r=(170,122),l=(70,122),shift=-38,pose={'eyes':'translate(7px,-4px) scale(1.08)'},torso=('mx',.16,-1,1),P_=A(''.join(A(box(180+(-1)**i*3,190-i*22,48,20,4,c,sk(NAVY,2))+lin(f'M{188+(-1)**i*3} {200-i*22}h{w}','#fff',2.5,'opacity=".7"'),'mx',1.2,-i*.5,i*.6) for i,(c,w) in enumerate((('prop-f',24),(GREEN,18),('accent',28),(GOLD,20),('prop-f',24),(GREEN,16),('accent',26)))),'rot',1.2,-2.5,2.5,(204,212))+at(204,40,A(box(-22,-9,44,18,4,RED,sk(NAVY,2)),'drift',2.2,30,120))+A(lin('M160 26l-6 -8M176 16l-2 -10','accent',4),'op',.5,1,.1))
act('boucle-infinie','Boucle infinie','Robot dans une boucle infinie','un point qui tourne sans fin','spiral','o',r=(176,182),l=(64,182),css='\n@ .rbt-spi{animation:rbt-k-spin 1.6s linear infinite;--b:360deg}',head=('rot',3.2,-6,6),torso=('rot',3.2,-3,3),P_=box(60,156,120,52,14,'screen',sk('#8794C2',3))+lin('M120 182C136 156 170 158 170 182S136 208 120 182S70 158 70 182S104 208 120 182','prop',6)+at(120,182,A(cir(0,0,7,'accent',sk('#fff',2.5)),'inf',1.6,e='linear')))
crt=box(168,150,62,48,6,'#D8CDB4',sk('#A89B7C',2.5))+box(175,156,48,32,5,'#1F3A2E')+lin('M180 165h16M180 173h24','#5FE08F',2.5)+A(box(180,178,7,4,0,'#5FE08F'),'op',.9,1,0)+box(160,200,78,14,4,'#C9BD9F',sk('#A89B7C',2.5))+lin('M168 207h34','#A89B7C',2.5)+cir(226,207,2.5,RED)
act('legacy','Code legacy','Robot face à du vieux code','époussette un ordinateur antique','half','zig',r=(176,144),l=(62,180),shift=-40,pose={'eyes':'translate(6px,3px)'},held=lin('M-10 14L10 -8','#8A5A3C',5)+''.join(cir(x,y,8,c) for x,y,c in((16,-14,'#F7A8B8'),(24,-8,'#F3BECB'),(20,-24,'#F3BECB'),(28,-19,'#F7A8B8'))),mr=('rot',.5,-10,12),head=('rot',2,-3,4),P_=crt+lin('M230 120q-4 26 -30 30M230 150L206 126M230 134L212 150M230 120v32M200 150h30','#B4C1E6',1.6)+A(lin('M186 92v26','#8794C2',1.6)+cir(186,124,6,NAVY)+cir(184,123,1.3,'#fff')+cir(188,123,1.3,'#fff')+lin('M181 121l-6 -4M181 126l-6 3M191 121l6 -4M191 126l6 3',NAVY,1.8),'my',2.4,-10,10)+''.join(at(x,146,A(cir(0,0,4,'#B8B29F','opacity=".7"'),'drift',1.6,x-196,-22,d=q)) for x,q in((184,0),(200,.5),(214,1))))
act('publier','Publier une version','Robot qui publie une version','le paquet part, étiquette au vent','star','grin',r=HR,l=HL,mr=('rot',2.2,6,-24),ml=('rot',2.2,-6,24),hop=('jump',2.2,-7,0),P_=A(box(90,160,60,44,5,'#D9A860',sk(WOOD,2.5))+box(112,160,16,44,0,'#F0CB8E')+lin('M90 174h60',WOOD,2)+A(lin('M146 164l10 8',NAVY,2)+pth('M154 170h24v14h-24l-6 -7z','accent')+lin('M160 174l3 6l3 -6M171 174v6','#fff',2.2),'rot',1.1,-8,12,(148,166)),'jump',2.2,-26,4,(120,182))+up(STAR,2.2,((28,70,.8),(212,64,.8))))
feuille=lambda c:box(0,0,36,44,4,'#fff',sk(c,3))+lin('M8 11h20M8 19h20M8 27h12',STEEL,3)
act('copier-coller','Copier-coller','Robot qui copie-colle','une feuille devient deux','wink','grin',r=(178,180),l=(62,180),head=('rot',2.4,-4,5),mr=('rot',2.4,4,-12),P_=A(at(84,158,feuille('#FF6B5E')),'toggle',2.6,0,38)+at(80,160,feuille('#8794C2')))
# DevOps
lignes=[(38,'#8794C2'),(52,'glow'),(30,'#8794C2'),(46,RED),(40,'#8794C2'),(54,GREEN),(26,'#8794C2'),(44,GOLD)]
act('logs','Journaux','Robot qui lit les journaux','les lignes de log défilent','open','flat',r=(134,131),l=(110,176),shift=-36,pose={'eyes':'translateX(7px)','head':'rotate(-3deg)'},look=('my',.8,-3,4),P_=mur('',84)+f'<svg x="160" y="31" width="74" height="70" viewBox="160 31 74 70">{A("".join(lin(f"M167 {38+i*10}h{w}",c,3.5) for i,(w,c) in enumerate(lignes*2)),"scroll",3.2,0,-80,e="linear")}</svg>')
act('feature-flag','Feature flag','Robot et son interrupteur','active une fonctionnalité, drapeau levé','open','smile',r=(188,150),l=(66,182),pose=LOOKDOWN,held=lin('M0 16V-54','#8794C2',4.5)+A(pth('M0 -54q12 -7 22 0t20 0v24q-10 6 -20 0t-22 0z','accent'),'sc',1.2,1,.9,(0,-42)),mr=('rot',2.4,-5,5),ml=('rot',2.4,4,-6),P_=box(74,164,76,36,18,'#8794C2',sk('#5B6A97',3))+A(box(74,164,76,36,18,GREEN,sk('#27A677',3)),'on',2.8)+A(cir(93,182,14,'#fff',sk(STEEL,2)),'toggle',2.8,0,38))
oiseau=pth('M-24 6L-6 -4L-8 10z','#F2C200')+ell(0,2,16,13,'#FFE45C')+cir(11,-11,10,'#FFE45C')+cir(14,-13,2,NAVY)+pth('M20 -13l9 3l-9 4z',ORANGE)+lin('M-3 14v7M4 14v7',ORANGE,2.5)
act('canari','Déploiement canari','Robot et son canari','le canari teste en premier','happy','smile',r=(180,152),l=(62,180),shift=-34,look=None,head=('rot',2,-3,5),P_=lin('M206 214V126M188 126h36M192 214h28',WOOD,5)+at(204,104,A(A(oiseau+A(pth('M-8 0q-2 12 10 9q-1 -9 -10 -9z','#F2C200'),'rot',.4,-14,16,(-6,0)),'rot',1.6,-7,7,(0,20)),'my',.8,0,-3))+''.join(at(218,74,A(NT,'drift',2,q,-34,d=t),.8) for q,t in((4,0),(-12,1)))+box(170,40,62,12,6,'#8794C2')+A(box(172,42,58,8,4,GREEN),'sx',4,.08,1,(172,46)))
act('infra-code','Infra as code','Robot qui dessine son infra','le plan se trace tout seul','open','side',r=(182,132),l=(62,180),shift=-38,pose={'eyes':'translate(7px,-2px)'},head_=pth('M76 62a44 32 0 0 1 88 0z',GOLD)+box(66,58,108,8,4,'#EE9328')+box(114,30,12,28,4,'#EE9328'),held=lin('M-8 12L10 -14','accent',5.5)+lin('M10 -14l3 -4',NAVY,4),mr=('rot',.9,-6,8),P_=box(156,20,80,88,5,'#3A6FC4',sk('#8FB4F0',3))+lin('M176 20v88M196 20v88M216 20v88M156 42h80M156 64h80M156 86h80','#6E9AE0',1)+A(lin('M180 52a9 9 0 0 1 3 -17a13 13 0 0 1 25 0a8.5 8.5 0 0 1 4 17zM196 52v14M174 78V66h44v12M164 78h20v18h-20zM208 78h20v18h-20zM169 84h10M213 84h10','#fff',2.6,DASH),'dash2',4.6,100,0))
piece=cir(0,0,8,GOLD,sk('#EE9328',2))+lin('M0 -3.5v7','#EE9328',2.5)
act('budget','Coût du cloud','Robot devant la facture du cloud','il pleut des pièces','sad','zig',r=(182,162),l=(66,178),shift=-32,head=('rot',2,-4,4),mr=('rot',1,-6,6),held=pth('M-16 -8h34a4 4 0 0 1 4 4v20a4 4 0 0 1 -4 4h-34a4 4 0 0 1 -4 -4v-20a4 4 0 0 1 4 -4z','#8A5A3C','transform="translate(8 -4)"')+cir(22,3,3,GOLD),P_=at(200,26,A(cloudb,'sc',1.2,1.25,1.35))+''.join(at(x,52,A(piece,'fall',1.8,q,132,d=t)) for x,q,t in((180,-2,0),(200,3,.6),(220,0,1.2),(192,2,1.5)))+ell(202,212,26,6,'#EE9328')+ell(202,208,24,6,GOLD))
# Données et IA
bulle=lambda x,y,w,c,g:box(x,y,w,17,7,c)+g
act('chatbot','Chatbot','Robot qui discute par écrit','messages et points de suspension','open','voice',r=(182,138),l=(60,172),shift=-36,css=VOICE,pose={'eyes':'translateX(6px)'},mr=('rot',1.8,8,-8),P_=box(158,16,78,96,10,'#fff',sk('#8794C2',3))+bulle(165,25,44,'#E4E9F7',lin('M171 33.5h30','#8794C2',3))+A(bulle(183,47,46,'prop-f',lin('M190 55.5h30','#fff',3)),'pop',4.8,o=(228,64),d=.6)+A(bulle(165,69,50,'#E4E9F7',lin('M171 77.5h36','#8794C2',3)),'pop',4.8,o=(166,86))+''.join(A(cir(176+i*9,99,3,'accent'),'op',1,.2,1,d=1-i*.2) for i in range(3)))
act('etl','ETL','Robot qui transforme des données','du vrac entre, du propre ressort','open','smile',r=(172,166),l=(68,166),pose=LOOKDOWN,look=('mx',2.4,-7,7),P_=''.join(at(34,178+y,A(g,'drift',1.8,46,-y,d=q)) for y,g,q in((-12,cir(0,0,6,'accent'),0),(6,pth('M-6 5L0 -7L7 5z',GOLD),.6),(16,box(-5,-5,10,10,1,GREEN,'transform="rotate(25)"'),1.2)))+''.join(at(160,182,A(box(-6,-6,12,12,3,'prop-f',sk('#fff',1.5)),'drift',1.8,54,0,d=q)) for q in(0,.6,1.2))+box(76,158,88,50,9,NAVY,sk('#8794C2',3))+at(104,183,A(pth(gear(0,0,12,17)+'M5 0a5 5 0 1 0 -10 0a5 5 0 1 0 10 0Z',STEEL,'fill-rule="evenodd"'),'spin',2.4,0,360))+at(134,183,A(pth(gear(0,0,9,14)+'M4 0a4 4 0 1 0 -8 0a4 4 0 1 0 8 0Z','accent','fill-rule="evenodd"'),'spin',2.4,0,-360)))
# Réseau, sécurité, matériel
act('cabler','Câbler','Robot emmêlé dans les câbles','branche un commutateur','open','zig',r=(180,158),l=(58,170),shift=-34,front=lin('M84 146Q120 176 156 146','#4E9AD4',5)+lin('M86 152Q120 192 154 152',GREEN,5)+lin('M88 140Q112 164 152 142','accent',5),held=lin('M-2 2Q-30 26 -44 58','#4E9AD4',5)+box(-4,-7,18,14,3,'#fff',sk(STEEL,2))+lin('M14 -3h5M14 3h5',GOLD,2.5),mr=('mx',1.6,-6,5),head=('rot',1.6,-4,4),P_=box(196,134,40,52,5,NAVY,sk('#8794C2',2.5))+''.join(box(201,140+i*11,14,7,1.5,'#5B6A97')+A(cir(226,143.5+i*11,2.6,c),'op',.5+i*.13,1,.1) for i,c in enumerate(('glow',GREEN,GOLD,'glow')))+lin('M216 186v28','#8794C2',5))
act('imprimer','Imprimer','Robot qui imprime','la feuille sort de l\'imprimante','open','smile',r=(182,150),l=(62,180),shift=-38,pose={'eyes':'translate(7px,4px)'},mr=('rot',2.4,6,-6),P_=box(178,136,44,30,3,'#fff',sk(STEEL,2))+box(162,158,76,40,7,'#5B6A97',sk(NAVY,2.5))+A(cir(228,168,3,'glow'),'op',.6,1,.1)+box(170,164,40,5,2.5,NAVY)+f'<svg x="160" y="186" width="80" height="42" viewBox="160 186 80 42">{A(box(178,150,44,36,2,"#fff",sk(STEEL,2))+lin("M185 160h30M185 168h30M185 176h18","prop",3),"dy",3,0,38)}</svg>'+box(170,184,60,5,2.5,NAVY))
act('plantage','Plantage','Robot dont l\'écran a planté','écran figé, main sur le visage','closed','frown',r=(140,103),l=(70,184),shift=-36,pose={'head':'translateY(5px) rotate(5deg)','ant':'rotate(-30deg)'},head=('rot',2.4,-2,3),mr=('rot',2.4,-2,2),P_=A(box(158,30,78,60,7,'#4E6FD0',sk('#8794C2',3.5))+lin('M176 48l8 8M184 48l-8 8M210 48l8 8M218 48l-8 8','#fff',3.5)+lin('M180 76l6 -5l6 5l6 -5l6 5l6 -5l5 5','#fff',3),'mx',.2,-1,1)+A(box(162,62,70,5,0,'#fff','opacity=".5"'),'my',1.1,-24,18)+lin('M197 92v18M182 111h30','#8794C2',5))
hood=f'<path fill="#2F3B5E" fill-rule="evenodd" d="M120 26q64 0 68 66q2 40 -30 50H82q-32 -10 -30 -50q4 -66 68 -66zM94 62a22 22 0 0 0 -22 22v18a22 22 0 0 0 22 22h52a22 22 0 0 0 22 -22V84a22 22 0 0 0 -22 -22z"/>'+lin('M108 142v14M132 142v14','#fff',3)
act('hacker','Hacker éthique','Robot en capuche','pianote dans la pénombre verte','angry','side',r=(134,167),l=(106,167),pose={'noant':1,'eyes':'translateY(3px)'},head_=hood,mr=('rot',.24,-6,10),ml=('rot',.28,-10,6),back=''.join(at(x,y-10,A(bit(i%2,GREEN),'drift',2.4,0,62,d=q)) for i,(x,y,q) in enumerate(((18,20,0),(18,110,1.2),(38,60,.6),(34,160,1.8),(204,14,.9),(222,50,.3),(222,130,1.5),(206,170,2.1)))),P_=portable.replace(STEEL,'#3A466B').replace('#8794C2','#2B3553')+A(lin('M114 183l-6 6l6 6M126 183l6 6l-6 6',GREEN,3.5),'op',1,1,.5))
act('hameconnage','Hameçonnage','Robot méfiant','un courriel au bout d\'un hameçon','half','flat',r=(178,150),l=(62,178),shift=-36,pose={'eyes':'translateX(8px)','head':'rotate(-5deg)'},mr=('rot',1.6,-8,8),head=('rot',3,-3,2),P_=clip(A(lin('M204 -60V62','#8794C2',2)+lin('M204 62v40a9 9 0 0 1 -18 0v-5',STEEL,4)+box(166,96,56,38,4,'#fff',sk('#8794C2',3))+lin('M168 99l26 19l26 -19','#8794C2',3)+cir(222,96,8,'accent')+lin('M222 91v5M222 100v.1','#fff',2.8),'my',2.6,-8,12))+A(at(204,166,pth('M0 -15l17 29h-34z',GOLD,sk('#EE9328',3)+' stroke-linejoin="round"')+lin('M0 -4v8M0 9v.1',NAVY,3.5)),'sc',.9,1,1.12,(204,170)))
act('mot-de-passe','Mot de passe','Robot qui saisit un mot de passe','des points, puis c\'est bon','half','side',r=(172,184),l=(68,184),look=('look',3.6,-8,8),head=('rot',3.6,-4,4),P_=box(62,166,116,34,9,'#fff',sk('#8794C2',3))+''.join(A(cir(78+i*14,183,4.5,'screen'),'pop',3.6,o=(78+i*14,183),d=(3.6-i*.16) if i else 0) for i in range(5))+lin('M154 180v-4a6 6 0 0 1 12 0v4','#8794C2',3.5)+box(150,179,20,14,3,GOLD))
# Gourmandises
nigiri=box(-13,-2,26,12,6,'#fff',sk(STEEL,1.5))+pth('M-15 -1q2 -10 15 -10t15 10q-15 5 -30 0z','#FF8A5C')+lin('M-6 -8l-3 6M2 -9l-3 7M9 -7l-2 6','#FFD0B5',2)
act('sushi','Sushi','Robot qui mange des sushis','baguettes et plateau','happy','wow',r=(152,134),l=(72,184),held=lin('M10 14L-20 -8M14 8L-18 -14','#8A5A3C',3)+at(-24,-12,nigiri,.8),mr=('rot',2,-14,14),mouth=('sc',2,1.2,.4),head=('rot',2,4,-2),P_=''.join(at(x,190,nigiri,.95) for x in(92,122,150))+box(72,200,96,7,3,'#8A5A3C')+box(82,207,8,5,1,'#6E452C')+box(150,207,8,5,1,'#6E452C'))
miam=pth('M16 -9a19 19 0 1 0 1 19a7 7 0 0 1 -5 -9a7 7 0 0 1 4 -10z','#D9A05B',sk('#B07A3A',2))+''.join(cir(x,y,3,'#5A3A22') for x,y in((-8,-7),(3,-10),(-10,5),(0,3),(6,12),(-2,13)))
act('biscuit','Biscuit','Robot qui grignote un biscuit','croque et fait des miettes','happy','grin',r=(146,138),l=(62,182),held=at(-4,-10,miam),head_=BLUSH,mr=('rot',1,-7,7),head=('rot',1,-2,4),mouth=('sc',.5,.5,1.1),P_=''.join(at(124+x,128,A(cir(0,0,2.8,'#B07A3A'),'drift',1.3,x,34,d=q)) for x,q in((-10,0),(2,.35),(12,.7),(20,1))))
act('soupe','Soupe','Robot qui mange de la soupe','bol fumant et cuillère','closed','o',r=(148,133),l=(76,186),held=lin('M8 16L-10 -8',STEEL,4)+ell(-15,-14,8,5.5,STEEL,'transform="rotate(50 -15 -14)"'),mr=('rot',2.4,18,-6),mouth=('sc',2.4,.6,1.5),head=('rot',2.4,-2,4),P_=''.join(at(x,160,A(lin('M0 0q-6 -7 0 -14t0 -14','prop',3.5),'drift',2.4,0,-22,d=q)) for x,q in((102,0),(120,.8),(138,1.6)))+pth('M80 176h80q-4 32 -28 34h-24q-24 -2 -28 -34z','#4E9AD4',sk('#3A7FB5',2.5))+ell(120,176,40,7,'#FF9F1C',sk('#3A7FB5',2.5))+cir(108,175,3,GREEN)+cir(128,177,3,GREEN))
# Loisirs et voyages
pz=lambda c,flip:f'<g transform="scale({-1 if flip else 1} 1)">'+(pth('M-26 -18H6v11a7 7 0 1 1 0 14v11H-26z',c,sk('#fff',2.5)+' stroke-linejoin="round"') if not flip else pth('M-26 -18H8v11a7 7 0 1 0 0 14v11H-26z',c,sk('#fff',2.5)+' stroke-linejoin="round"'))+'</g>'
act('puzzle','Puzzle','Robot qui fait un puzzle','les deux pièces s\'emboîtent','open','grin',r=(170,180),l=(70,180),pose=LOOKDOWN,mr=('rot',2.2,-8,6),ml=('rot',2.2,8,-6),P_=at(112,182,A(pz('accent',0),'mx',2.2,-16,2))+at(126,182,A(pz('prop-f',1),'mx',2.2,18,0))+A(at(120,150,STAR),'op',2.2,-.3,1.2))
pion=lambda c,s:cir(0,-14,5,c,sk(s,1.5))+pth('M-3 -10h6l3 10h-12z',c,sk(s,1.5))+box(-8,-1,16,4,1.5,c,sk(s,1.5))
dame=lambda c,s:pth('M-7 -20l3 6l4 -8l4 8l3 -6l-2 11h-10zM-4 -9h8l3 9h-14z',c,sk(s,1.5)+' stroke-linejoin="round"')+box(-9,-1,18,4,1.5,c,sk(s,1.5))
act('echecs','Échecs','Robot joueur d\'échecs','avance sa dame, mûrement réfléchie','open','side',r=(148,166),l=(112,168),pose={'eyes':'translateY(6px) scaleY(.8)','head':'rotate(-4deg)'},mr=('rot',4,8,-10),P_=box(50,190,140,18,3,WOOD)+''.join(box(54+i*16.5,192,16.5,7,0,'#FFF1D6' if i%2 else '#6E452C') for i in range(8))+at(66,189,pion(NAVY,'#8794C2'))+at(88,189,pion(NAVY,'#8794C2'))+at(176,189,pion('#fff',STEEL))+at(154,189,pion('#fff',STEEL))+A(at(134,189,dame('#fff',STEEL),1.15),'jump',4,-16,0))
act('randonnee','Randonnée','Robot en randonnée','sac à dos, bâton et montagnes','open','smile',r=(182,150),l=(60,170),pose={'noant':1,'eyes':'translateX(5px)','torso':'rotate(3deg)'},back=pth('M-4 214L44 96L78 160L96 128L130 214z','#B9C8EA')+pth('M44 96l-13 32l12 -6l9 8l7 -8z','#fff')+pth('M120 214L188 84L246 214z','#9FB2E0')+pth('M188 84l-17 33l14 -6l8 9l12 -4z','#fff'),torso_=box(66,132,108,58,16,GREEN,sk('#27A677',3)),front=lin('M96 138V176M144 138V176','#27A677',7),head_=pth('M82 58q4 -32 38 -32t38 32z','#D9A860')+pth('M62 60q58 -14 116 0q-10 8 -58 6t-58 -6z',WOOD),held=lin('M0 -24V64',WOOD,5),hop=('my',.6,0,-4),fl=('rot',.6,-14,8),fr=('rot',.6,8,-14),mr=('rot',1.2,-6,8),ml=('rot',1.2,14,-14))
act('train','Train','Robot conducteur de train','locomotive qui fume','happy','grin',r=(150,166),l=(56,142),pose={'torso':'translateY(6px)','noant':1},css='\n@ .rbt-shadow{opacity:0}\n@ .rbt-a-fl,@ .rbt-a-fr,@ .rbt-a-ll,@ .rbt-a-lr{opacity:0}',hop=('my',.4,0,-2),ml=('rot',.8,-14,12),head_=pth('M78 58q2 -28 42 -28t42 28z','#4E6FB8')+box(74,54,92,9,4,NAVY)+lin('M96 34v20M120 30v24M144 34v20','#8FA8E0',3),P_=''.join(at(204,128,A(cir(0,0,9,'#B4C1E6'),'drift',1.6,-26-i*8,-56,d=i*.4)) for i in range(4))+A(box(62,160,110,46,6,RED)+box(160,172,64,34,14,RED)+pth('M196 172l-4 -34h24l-4 34z',NAVY)+box(188,132,32,8,3,GOLD)+box(62,160,110,8,3,GOLD)+cir(222,186,6,'#FFE27A')+box(74,176,60,14,4,'#B93A30'),'my',.4,0,-2)+''.join(at(x,208,A(cir(0,0,r_,NAVY)+cir(0,0,r_*.4,GOLD)+lin(f'M{-r_+3} 0h{2*r_-6}M0 {-r_+3}v{2*r_-6}',STEEL,2),'spin',.8,0,360)) for x,r_ in((88,14),(130,14),(176,10),(204,10)))+lin('M0 224h240','#8794C2',3.5))

# --- Actions propres à un personnage ------------------------------------------
pelote=cir(0,0,15,'accent')+lin('M-12 -5q12 6 23 -3M-10 6q10 2 20 -8M-3 -13q8 12 2 26','#D9483C',2.5)
act('griffer','Faire ses griffes','Chat qui fait ses griffes','s\'attaque au griffoir','happy','grin',r=(186,132),l=(132,146),shift=-18,mr=('rot',.36,-16,18),ml=('rot',.36,14,-12),torso=('rot',.72,1,5),P_=box(178,208,60,10,4,'#8A5A3C')+box(197,62,22,148,5,'#D9B98A',sk(WOOD,2))+''.join(lin(f'M198 {y}l20 5',WOOD,2.5) for y in range(70,204,10))+cir(208,54,13,'accent')+A(lin('M200 104l6 22M208 102l6 22M200 140l5 18','#8A5A3C',3),'op',.72,1,.2)+''.join(at(196,130,A(lin('M0 0l6 -3',WOOD,2.5),'drift',.9,-14-i*7,30,d=i*.3)) for i in range(3)))
act('carton','Dans le carton','Chat dans un carton','surgit de sa boîte préférée','open','smile',r=(166,164),l=(74,164),css='\n@ .rbt-a-fl,@ .rbt-a-fr,@ .rbt-a-ll,@ .rbt-a-lr{opacity:0}',hop=('my',3,20,-2),look=('look',3,-6,6),P_=pth('M46 172L24 156l14 -12l24 24zM194 172l22 -16l-14 -12l-24 24z','#C98F50',sk(WOOD,2)+' stroke-linejoin="round"')+box(46,170,148,48,3,'#D9A860',sk(WOOD,2.5))+box(108,170,24,18,0,'#F0CB8E')+at(170,200,HEARTP,.8))
act('pelote','Pelote de laine','Chat qui joue avec une pelote','patte levée, la pelote roule','happy','smile',r=(182,134),l=(70,184),shift=-14,mr=('rot',.8,-14,12),head=('rot',1.6,-5,6),P_=A(lin('M200 214q-20 6 -34 0t-30 2','accent',2.5)+at(204,202,A(pelote,'spin',3.2,0,360)),'mx',1.6,-8,6))
act('ronger','Ronger','Castor qui ronge un rondin','grignote, les copeaux volent','happy','none',r=(162,126),l=(78,126),head=('my',.22,1,-2),front=A(box(62,117,116,22,8,'#9C6B42',sk('#6E452C',2.5))+ell(178,128,6,11,'#E3BE8C',sk('#6E452C',2.5))+lin('M74 125h22M140 131h24M84 133h12','#6E452C',2.2)+pth('M106 115h28l-7 9h-14z','#E3BE8C'),'mx',1.1,-7,7),P_=''.join(at(118+i*4,132,A(box(-3,-2,7,4,1,'#E3BE8C'),'fall',1.1,(-1)**i*(14+i*6),66,d=i*.22)) for i in range(5)))
rondin=lambda x,y,w:box(x,y,w,16,8,'#9C6B42',sk('#6E452C',2.2))+cir(x+w-8,y+8,5,'#E3BE8C',sk('#6E452C',1.5))+lin(f'M{x+10} {y+6}h{w*.35:.0f}','#6E452C',1.8)
act('barrage','Construire un barrage','Castor bâtisseur de barrage','empile les rondins face au courant','open','grin',r=(184,146),l=(56,146),pose=LOOKDOWN,mr=('rot',3,-14,10),ml=('rot',3,14,-10),css='\n@ .rbt-shadow{opacity:0}',P_=clip(A(pth(wave,BLUE,'transform="translate(0 -6)"'),'mx',2.4,-26,26)+rondin(28,204,92)+rondin(122,204,92)+rondin(52,188,80)+rondin(136,188,66)+A(rondin(78,172,88),'stack',3)+A(pth(wave,'#4E9AD4','transform="translate(8 14)"'),'mx',2,20,-24)))

souffle=pth('M0 0C22 -14 40 -22 62 -20Q56 -13 66 -12Q88 -14 104 -6Q92 -2 100 4Q84 14 62 13Q66 19 54 18Q28 14 0 0Z','accent')+pth('M4 0Q36 -13 74 -5Q64 0 72 5Q38 12 4 0Z','#FFC93D')+pth('M8 0Q30 -6 48 -1Q30 6 8 0Z','#FFF1C2')
act('cracher-feu','Cracher du feu','Dragon qui crache du feu','un grand jet de flammes','angry','wow',r=(176,176),l=(62,174),shift=-48,pose={'eyes':'translateX(6px)','head':'rotate(4deg)'},torso=('sc',2.4,1,1.05),head=('mx',.16,-1,1),mouth=('sc',2.4,.8,1.3),P_=at(92,122,A(A(souffle,'sc',.18,.94,1.05),'souffle',2.4))+''.join(at(180,118,A(cir(0,0,3,GOLD),'drift',1.2,20+i*8,-30-i*12,d=i*.4)) for i in range(3)))
act('tresor','Garder son trésor','Dragon qui garde son trésor','veille sur un tas d\'or','star','grin',r=(170,178),l=(70,178),head=('rot',2.4,-5,5),mr=('rot',2.4,-4,6),ml=('rot',2.4,4,-6),P_=pth('M30 216Q44 188 78 186Q96 176 120 180Q146 174 164 186Q198 190 210 216Z',GOLD,sk('#EE9328',2.5))+''.join(ell(x,y,9,5,'#FFDF7A',sk('#EE9328',1.8)) for x,y in((56,206),(80,196),(104,204),(128,192),(152,205),(176,198),(192,210),(100,188)))+pth('M136 196l7 -8l7 8l-7 9z','accent',sk('#fff',1.5))+pth('M70 208l6 -7l6 7l-6 8z','#4E9AD4',sk('#fff',1.5))+''.join(A(at(x,y,STAR,k),'op',1.8,-.2,1,d=d) for x,y,k,d in((44,182,.8,0),(196,178,.9,.6),(120,170,.6,1.2))))
act('guimauve','Griller une guimauve','Dragon qui grille une guimauve','à la flamme de son propre souffle','happy','o',r=(184,156),l=(62,180),shift=-42,held=lin('M-8 14L20 -22',WOOD,4)+box(13,-39,17,16,5,'#fff',sk(STEEL,2)),mr=('rot',2.4,-3,3),head=('rot',2.4,-2,3),P_=at(92,122,f'<g transform="scale(.62 .7)">{A(A(souffle,"sc",.2,.92,1.06),"souffle",2.4)}</g>')+at(166,100,A(cir(0,0,5,'#B4C1E6'),'drift',2.4,4,-46,d=.8)))

BOIS="M94 62Q84 53 72 53Q54 55 46 41Q39 28 42 11Q51 14 55 27Q54 12 62 1Q70 10 69 27Q73 12 83 7Q87 19 81 33Q91 29 98 35Q96 46 87 47Q98 50 104 60z M146 62 Q156 53 168 53 Q186 55 194 41 Q201 28 198 11 Q189 14 185 27 Q186 12 178 1 Q170 10 171 27 Q167 12 157 7 Q153 19 159 33 Q149 29 142 35 Q144 46 153 47 Q142 50 136 60 z"
feuille_erable=pth('M0 -13L3 -7L7 -9L6 -2L13 -4L11 1L14 3L6 8L7 11L1 10V16H-1V10L-7 11L-6 8L-14 3L-11 1L-13 -4L-6 -2L-7 -9L-3 -7Z','#E5533D',sk('#B93A30',1.5)+' stroke-linejoin="round"')
act('erabliere','À l\'érablière','Orignal à l\'érablière','l\'eau d\'érable coule goutte à goutte','happy','tongue',r=(180,166),l=(62,180),shift=-40,head=('rot',2.4,-3,5),mr=('rot',2.4,-5,5),P_=pth('M194 220Q202 190 198 120T196 -20H250V220z','#8A5A3C')+lin('M212 -10Q208 60 214 110T210 210M230 0Q226 70 232 130T228 212','#6E452C',3)+lin('M200 112h-20v6',STEEL,6)+at(180,122,A(pth(TEAR,'#F2B84B',sk('#D98E1F',1)),'drift',1.3,0,28))+pth('M163 152h34l-4 34h-26z',STEEL,sk('#8794C2',2.5))+ell(180,152,17,4.5,'#F2B84B',sk('#8794C2',2.5))+lin('M163 152Q180 132 197 152','#8794C2',2)+''.join(at(x,y,A(feuille_erable,'fall',3.2,q,h,d=d),.75) for x,y,q,h,d in((172,10,-24,190,0),(214,24,-10,180,1.1),(150,-6,-20,210,2.2))))
act('patauger','Patauger','Orignal dans l\'étang','broute des plantes aquatiques','closed','o',r=(148,132),l=(56,160),pose={'torso':'translateY(6px)'},css='\n@ .rbt-shadow{opacity:0}',held=lin('M-4 14Q4 -4 -14 -18T-20 -34',GREEN,4)+pth('M-14 -18q-16 2 -18 -10q14 -4 18 10zM-6 -4q14 -2 16 -14q-14 0 -16 14z',GREEN),head=('rot',1.2,-3,3),mouth=('sc',.6,.6,1.3),mr=('rot',1.2,-5,6),ml=('rot',2.4,-8,8),P_=clip(A(pth(wave,BLUE,'transform="translate(0 -18)"'),'mx',3.2,-20,20)+A(ell(38,196,24,7,GREEN,sk('#27A677',2))+pth('M38 196l14 -7l4 6z',BLUE),'my',2,-2,2)+A(ell(206,200,24,7,GREEN,sk('#27A677',2))+pth('M206 200l-16 -5l-1 6z',BLUE)+pth('M206 196q-12 -4 -10 -13q6 2 8 6q-1 -8 4 -12q5 4 4 12q3 -5 8 -6q2 9 -14 13z','#F7A8B8',sk('#E07BA6',1.5)),'my',2.4,2,-2)+A(pth(wave,'#4E9AD4','transform="translate(8 -2)"'),'mx',2.6,20,-24)))
act('panneau','Passage d\'orignal','Orignal et son panneau','attention, ralentissez !','wink','grin',r=(180,146),l=(56,160),shift=-36,mr=('rot',1.6,-6,8),ml=('rot',1.2,-14,10),P_=box(198,116,8,100,2,'#8794C2')+A(box(178,60,48,48,7,GOLD,sk(NAVY,4)+' transform="rotate(45 202 84)"')+f'<g transform="translate(169.6 62) scale(.27)">{pth(BOIS,NAVY)}</g>'+ell(202,84,8.5,8,NAVY)+ell(202,94,6.5,7,NAVY)+pth('M195 80l-10 -2l7 7zM209 80l10 -2l-7 7z',NAVY),'rot',1.6,-4,4,(202,150)))

# --- Informatique, troisième série ----------------------------------------------
KF.update({'etapes':'0%,22%{transform:none}32%,55%{transform:translateX(25px)}65%,93%{transform:translateX(50px)}to{transform:none}',
'tri':'0%,14%,to{transform:scaleY(var(--a))}50%,88%{transform:scaleY(var(--b))}',
'tiers':'0%,30%{opacity:1}34%,96%{opacity:0}to{opacity:1}',
'attire':'0%{transform:translate(var(--a),var(--b)) rotate(200deg);opacity:0}20%{opacity:1}80%,to{transform:none;opacity:1}',
'tombe':'0%,38%{transform:none;opacity:1}52%{transform:translateX(24px)}60%{transform:translate(32px,8px) rotate(50deg)}76%{transform:translate(38px,84px) rotate(150deg);opacity:1}80%,94%{transform:translate(38px,84px) rotate(150deg);opacity:0}95%{transform:none;opacity:0}to{transform:none;opacity:1}',
'abat':'0%,45%{transform:none}50%{transform:rotate(-2deg)}85%,94%{transform:rotate(20deg)}to{transform:none}'})
UNIT.update({'attire':'px'})
KF['algo']='0%,8%{transform:none}25%,33%{transform:translateY(36px)}50%,60%{transform:translateY(71px)}75%,94%{transform:translateY(100px)}to{transform:none}'
KF['jauge']='0%,8%,to{transform:rotate(-68deg)}55%{transform:rotate(62deg)}65%,80%{transform:rotate(56deg)}72%{transform:rotate(66deg)}'
KF.update({'fill2':'0%,4%{transform:scaleY(.04)}78%,96%{transform:scaleY(1)}to{transform:scaleY(.04)}','monte':'0%,4%{transform:translate(197px,192px)}78%,96%{transform:translate(197px,104px)}to{transform:translate(197px,192px)}'})
KF['sx2']='0%,to{transform:scaleX(1)}50%{transform:scaleX(-1)}'
KF['bond']='0%,to{transform:translateY(5px) scale(1.05,.94);animation-timing-function:ease-out}50%{transform:translateY(-30px) scale(.97,1.03);animation-timing-function:ease-in}'
KF['point']='0%,to{transform:none}18%{transform:translate(-8px,-70px)}34%{transform:translate(-168px,-6px)}50%{transform:translate(-160px,-120px)}66%{transform:translate(12px,-150px)}82%{transform:translate(-90px,10px)}'
KF['pousse']='0%,34%,90%,to{transform:none}50%,62%{transform:translateX(15px)}'
def T(x,y,t,c,z=12): return f'<text x="{x}" y="{y}" font-family="system-ui,sans-serif" font-weight="800" font-size="{z}" text-anchor="middle" {F(c)}>{t}</text>'
carte=lambda x,y,c:box(x,y,19,14,2.5,c)+lin(f'M{x+4} {y+5}h11M{x+4} {y+9}h7','#fff',1.8)
act('kanban','Kanban','Robot devant son kanban','un ticket passe de colonne en colonne','open','smile',**POINTE,P_=mur(lin('M184.5 34v62M209.5 34v62','#5B6A97',2)+carte(162,36,'prop-f')+carte(162,74,GOLD)+carte(187,36,GREEN)+carte(212,74,GREEN)+A(carte(162,55,'accent'),'etapes',4.5),84))
act('daily','Mêlée quotidienne','Robot en mêlée quotidienne','chacun son tour de parole','happy','voice',css=VOICE,mr=('rot',1.6,-20,4),head=('rot',2.4,-4,4),P_=at(28,196,A(mini,'my',1.2,0,-3),1.15)+at(212,196,A(mini,'my',1.2,-3,0),1.15)+''.join(at(x,y,A(g,'op',2.4,-.4,1.2,d=d)) for x,y,g,d in((34,132,bubble('prop-f','transform="scale(-.7 .7)"')+lin('M-9 -6h18M-9 1h11','#fff',2.5),0),(206,132,bubble('accent','transform="scale(.7)"')+lin('M-9 -6h18M-9 1h11','#fff',2.5),1.2))))
cpk=lambda n,c,a:f'<g transform="rotate({a}) translate(0 -26)">'+box(-11,-16,22,32,4,'#fff',sk(c,2.5))+T(0,6,n,c,17)+'</g>'
act('estimer','Estimer','Robot qui estime une tâche','cartes de planning poker','open','side',r=(186,146),l=(110,176),pose={'eyes':'translateX(4px)'},held=cpk('3','#4E9AD4',-26)+cpk('5','#2FBF8A',0)+cpk('8','#E5533D',26),mr=('rot',2.4,-6,8),head=('rot',2.4,-4,5),P_=at(40,54,A(Q,'sc',1.6,.9,1.15)))
act('ticket','Ticket','Robot qui ferme un ticket','tamponné, réglé','wink','grin',r=HR,l=HL,head=('rot',2.6,-4,4),P_=pth('M74 162h92v12a7 7 0 0 0 0 14v14H74v-14a7 7 0 0 0 0 -14z',GOLD,sk('#EE9328',2.5))+lin('M142 166v32','#EE9328',2.5,'stroke-dasharray="1 6"')+lin('M84 174h34M84 183h46M84 191h26','#A9692B',3)+A(at(124,182,cir(0,0,15,'none',sk(GREEN,3.5))+lin('M-7 0l5 6l9 -11',GREEN,4),1,-14),'pop',2.6,o=(124,182)))
act('regex','Expression régulière','Robot face à une regex','des symboles plein la tête','spiral','side',css='\n@ .rbt-spi{animation:rbt-k-spin 3s linear infinite;--b:360deg}',r=(164,122),l=(70,182),head=('rot',2.8,-6,6),mr=('rot',.6,-5,5),P_=''.join(at(x,y,A(T(0,0,t,c,16),'drift',3.2,q,-38,d=d)) for x,y,t,c,q,d in((26,80,'.*','prop-f',2,0),(214,70,'[a-z]','accent',-2,.8),(28,146,'\\d+','accent',4,1.6),(212,136,'^$','prop-f',-4,2.4),(206,196,'(?:)','prop-f',0,.4))))
act('trier','Trier','Robot qui trie','les barres se rangent par taille','open','smile',r=HR,l=HL,pose=LOOKDOWN,look=('mx',3,-6,6),P_=panel+''.join(A(box(87+i*14,162,10,38,2.5,c),'tri',3,a,b,(0,200)) for i,(a,b,c) in enumerate(((.8,.2,'accent'),(.4,.4,GOLD),(1,.6,GREEN),(.2,.8,'prop-f'),(.6,1,'glow')))))
cadre=lambda g:box(-38,-30,76,56,7,'screen',sk('#8794C2',3))+g
act('recursivite','Récursivité','Robot dans la récursivité','un écran dans un écran dans un écran','open','wow',r=(184,140),l=(62,180),shift=-36,pose={'eyes':'translate(7px,-3px)'},mr=('rot',2.4,6,-8),P_=at(197,56,A(cadre(at(-19,7,mini,.75)+at(16,0,cadre(at(-19,7,mini,.75)+at(16,0,cadre(at(-10,6,mini,.75)),.5)),.5)),'sc',2.4,.94,1.06))+lin('M197 84v18M182 103h30','#8794C2',5))
act('algorithme','Algorithme','Robot et son algorithme','le schéma se parcourt pas à pas','open','smile',**POINTE,P_=lin('M197 36V52M197 76v14M213 64h12v34M197 108v12','#8794C2',3)+box(177,20,40,17,8,GREEN)+pth('M197 48l19 16l-19 16l-19 -16z',GOLD)+T(197,69,'?',NAVY,14)+box(176,90,34,18,3,'prop-f')+box(214,98,22,18,3,'accent')+box(180,120,34,16,8,NAVY)+A(cir(197,28,4.5,'#fff',sk(NAVY,2)),'algo',4))
act('pomodoro','Pomodoro','Robot et son minuteur','vingt-cinq minutes de concentration','open','flat',r=HR,l=HL,pose=LOOKDOWN,head=('rot',4,-2,3),P_=A(cir(120,184,26,'#E5533D',sk('#B93A30',2.5))+pth('M120 164q-14 2 -18 -6q10 -4 14 0l4 -8l4 8q6 -4 14 0q-4 8 -18 6z',GREEN)+cir(120,186,15,'#fff',sk('#B93A30',2))+at(120,186,''.join(lin('M0 -12v2',STEEL,2,f'transform="rotate({a})"') for a in range(0,360,45))+A(lin('M0 2V-9',NAVY,3),'spin',5,0,360)+cir(0,0,2.5,NAVY)),'rot',.5,-1.5,1.5,(120,208)))
act('certificat','Certificat','Robot et son certificat','document scellé et valide','happy','smile',r=HR,l=HL,head=('rot',3,-4,4),P_=box(80,156,80,50,4,'#FFF8E6',sk(GOLD,3.5))+lin('M92 168h34M92 177h42M92 186h28',STEEL,3)+lin('M140 192l-4 16l7 -5l7 5l-4 -16','accent',5)+cir(143,188,11,GREEN,sk('#27A677',2))+lin('M138 188l4 4l7 -8','#fff',3)+A(at(92,160,STAR,.8),'flash',3,o=(92,160)))
act('mise-a-jour','Mise à jour','Robot qui se met à jour','la flèche monte, l\'anneau se remplit','open','smile',r=HR,l=HL,pose=LOOKDOWN,bulb=('op',1,1,.35),head=('rot',3,-3,4),P_=cir(120,182,26,'screen',sk('#46527A',5))+A('<circle class="rbt-l rbt-l-glow" stroke-width="5" cx="120" cy="182" r="26" pathLength="100" stroke-dasharray="100 100" transform="rotate(-90 120 182)"/>','dash',3.6,100,0)+A(lin('M120 193v-21M111 180l9 -9l9 9','accent',5),'my',1.2,3,-3))
escargot=pth('M-24 12H18q10 0 10 -10v-8','none',sk('#E3BE8C',10)+' stroke-linecap="round" stroke-linejoin="round"')+lin('M26 -6l-3 -9M30 -6l5 -8','#C99B66',2.5)+cir(23,-16,2.2,NAVY)+cir(35,-15,2.2,NAVY)+cir(-5,-1,14,'accent',sk('#D9483C',2.5))+lin('M-5 -1q5 -5 6 2t-9 6t-7 -9t12 -9','#fff',2.5)
act('latence','Latence','Robot face à la latence','le paquet arrive à dos d\'escargot','half','flat',r=(172,176),l=(110,174),shift=-42,pose={'eyes':'translate(7px,4px)'},fl=('rot',.8,0,-15),head=('rot',4,-3,3),P_=at(196,202,A(A(f'<g transform="scale(-1 1)">{escargot}</g>'+at(6,-24,box(-10,-9,20,17,3,'#D9A860',sk(WOOD,2))+lin('M0 -9v6',WOOD,3.5)),'sc',1.6,1,1.02),'mx',7,14,-14))+''.join(A(cir(188+i*12,120,3.5,'prop-f'),'op',1.8,.15,1,d=1.8-i*.3) for i in range(3)))
act('performance','Performance','Robot qui optimise','le compteur s\'emballe','star','grin',r=HR,l=HL,hop=('my',.5,0,-3),P_=pth('M84 202a36 36 0 0 1 72 0z','screen',sk('#8794C2',3))+lin('M92 200a28 28 0 0 1 8 -19',RED,6)+lin('M105 177a28 28 0 0 1 28 -1',GOLD,6)+lin('M140 181a28 28 0 0 1 8 19',GREEN,6)+A(lin('M120 200V180','#fff',4),'jauge',2.4,o=(120,200))+cir(120,200,5,'accent')+up(STAR,2,((26,80,.7),(214,72,.7))))
act('memoire','Barrette de mémoire','Robot qui ajoute de la mémoire','la barrette se clipse sur la carte','open','grin',r=(178,146),l=(62,180),shift=-36,pose={'eyes':'translate(7px,4px)'},mr=('my',2.4,-5,6),P_=box(160,186,78,28,4,'#27A677',sk('#1D7F5A',2.5))+lin('M168 208h16v-8M196 208h20M224 194v12','#8FE0C0',2.2)+box(170,184,58,7,2,NAVY)+A(box(172,150,54,30,3,GREEN,sk('#1D7F5A',2.5))+''.join(box(177+i*12,156,9,13,1.5,NAVY) for i in range(4))+lin('M176 178h46',GOLD,4,'stroke-dasharray="1 5.5"'),'my',2.4,-16,7)+A(at(230,172,STAR,.8),'flash',2.4,o=(230,172)))
act('surchauffe','Surchauffe','Robot dont le processeur chauffe','puce brûlante et gouttes de sueur','half','tongue',r=HR,l=HL,torso=('sc',1,1,1.02),head=('rot',2,-4,4),P_=''.join(lin(f'M{100+i*13} 154v-7M{100+i*13} 209v7M92 {162+i*13}h-7M148 {162+i*13}h7',STEEL,3.5) for i in range(4))+box(92,154,56,55,6,NAVY,sk('#8794C2',2.5))+box(102,164,36,35,4,'#46527A')+A(box(102,164,36,35,4,RED),'op',1.2,.35,1)+flame(120,196,.62)+''.join(at(x,146,A(lin('M0 0q-5 -6 0 -12t0 -12','accent',3),'drift',1.6,0,-22,d=d)) for x,d in((96,0),(144,.8)))+drops(((52,78),(190,82))))
fleche=lambda x,y,w,c,t,s:(pth(f'M{x} {y}h{w}l9 9l-9 9h-{w}z',c,sk('#fff',2)) if s>0 else pth(f'M{x+w} {y}h-{w}l-9 9l9 9h{w}z',c,sk('#fff',2)))+T(x+w/2,y+13.5,t,'#fff',11)
act('dns','DNS','Robot devant les panneaux DNS','quel chemin mène au bon serveur ?','open','side',r=(182,144),l=(62,180),shift=-38,look=('look',3,-3,8),mr=('rot',3,-6,8),head=('rot',3,-5,5),P_=lin('M200 34V216',WOOD,8)+fleche(172,42,50,'accent','.com',1)+A(fleche(176,68,48,'prop-f','.ca',-1),'rot',2.4,-2,3,(200,77))+fleche(176,94,42,GREEN,'.dev',1))
hexa=lambda c,g:pth('M0 -15L13 -7.5V7.5L0 15L-13 7.5V-7.5Z',c,sk('#fff',2)+' stroke-linejoin="round"')+g
act('microservices','Microservices','Robot et ses microservices','de petits modules qui se parlent','happy','smile',r=(190,144),l=(50,144),mr=('rot',2.4,8,-8),ml=('rot',2.4,-8,8),back=lin('M26 50L22 112L34 176M214 44L220 108L206 176M26 50Q120 -26 214 44','#8794C2',3,'stroke-dasharray="2 7"'),P_=''.join(at(x,y,A(hexa(c,cir(0,0,4,'#fff')),'sc',1.8,.9,1.12,d=d)) for x,y,c,d in((26,50,'accent',0),(22,112,'prop-f',.3),(34,178,GREEN,.6),(214,44,GOLD,.9),(220,108,'accent',1.2),(206,178,'prop-f',1.5))))
act('restaurer','Restaurer','Robot qui restaure une sauvegarde','la base de données est repêchée','happy','smile',r=(168,180),l=(72,180),head=('rot',2.8,-4,4),P_=A(cir(120,182,24,'none',sk('#fff',14))+cir(120,182,24,'none',sk('#FF6B5E',14)+' pathLength="8" stroke-dasharray="1 1"')+cir(120,182,31,'none',sk('#B4C1E6',1.5))+cir(120,182,17,'none',sk('#B4C1E6',1.5)),'rot',2.8,-10,10,(120,182))+at(83,37,A(cyl(178),'my',1.4,1,-2)).replace('translate(83 37)','translate(60 90) scale(.5)')+A(at(166,152,cir(0,0,11,GREEN)+lin('M-5 0l4 4l7 -8','#fff',3.5)),'pop',2.8,o=(166,152)))
act('vendredi','Déployer un vendredi','Robot qui hésite un vendredi','le doigt au-dessus du bouton rouge','open','zig',r=(143,163),l=(66,176),pose={'eyes':'translateY(4px)'},torso=('mx',.16,-.8,.8),look=('look',3,-5,6),mr=('rot',1,-14,4),css='\n@ .rbt-a-fl,@ .rbt-a-fr{opacity:0}',front=box(84,190,72,26,5,'#8794C2',sk('#5B6A97',2.5))+pth('M98 190a22 13 0 0 1 44 0z',RED,sk('#B93A30',2.5))+box(94,199,52,5,2,GOLD),P_=at(208,50,box(-24,-22,48,46,6,'#fff',sk(STEEL,2.5))+pth('M-24 -8v-8a6 6 0 0 1 6 -6h36a6 6 0 0 1 6 6v8z','accent')+T(0,14,'VEN',NAVY,16))+drops(((52,78),(66,50))))
ecr=lambda w,h,g:box(-w/2,-h/2,w,h,4,'screen',sk('#8794C2',3))+g
act('responsive','Responsive','Robot qui teste ses écrans','téléphone, tablette, ordinateur','open','smile',r=(172,182),l=(68,182),pose=LOOKDOWN,head=('rot',3.6,-3,4),P_=''.join(at(120,y,A(g,'tiers',3.9,d=d,e='linear')) for y,g,d in((182,ecr(30,48,box(-10,-19,20,9,2,'accent')+lin('M-10 -4h20M-10 3h20M-10 10h13',STEEL,3)),0),(182,ecr(54,48,box(-22,-19,44,9,2,'accent')+box(-22,-6,20,22,2,'prop-f')+lin('M4 -3h17M4 4h17M4 11h11',STEEL,3)),2.6),(178,ecr(88,46,box(-39,-18,78,8,2,'accent')+box(-39,-6,22,22,2,'prop-f')+box(-12,-6,22,22,2,GREEN)+box(15,-6,22,22,2,GOLD))+lin('M0 23v8M-14 34h28','#8794C2',5),1.3))))
act('maquette','Maquette','Robot designer','la maquette se compose, palette en main','open','smile',r=(182,130),l=(72,174),shift=-36,pose={'eyes':'translate(7px,-2px)'},held=lin('M-8 12L10 -14','accent',5.5)+lin('M10 -14l3 -4',NAVY,4),heldl=''.join(box(-20+i*9,-20,9,24,1.5,c) for i,c in enumerate(('accent',GOLD,GREEN,'prop-f'))),mr=('rot',.9,-6,8),P_=box(158,20,78,88,6,'#fff',sk('#8794C2',3))+A(box(165,28,64,12,2,'#C9D3EE'),'pop',4.6,o=(197,34))+A(box(165,46,30,28,2,'accent','opacity=".75"')+lin('M165 74L195 46M165 46L195 74','#fff',2),'pop',4.6,o=(180,60),d=4.3)+A(lin('M202 50h26M202 58h26M202 66h16','#8794C2',3.5),'pop',4.6,o=(215,58),d=4)+A(box(165,82,64,18,4,GREEN,'opacity=".8"')+lin('M184 91h26','#fff',3),'pop',4.6,o=(197,91),d=3.7))
tuile=lambda x,y,c,g:box(x,y,34,28,3,c)+g
act('visio','Visioconférence','Robot en visioconférence','toute l\'équipe à l\'écran','happy','grin',r=(184,134),l=(62,180),shift=-36,mr=('rot',.7,-16,10),P_=mur('',84)+''.join(tuile(x,y,c,at(x+17,y+19,A(mini,'my',t,0,-1.5),.62)) for x,y,c,t in((161,33,'#CFE6FA',1),(199,33,'#FBE3C0',1.3),(161,66,'#D8F1E3',1.1),(199,66,'#F6D5DF',.9)))+at(230,16,A(cir(0,0,6,RED),'op',1.2,1,.2)))
act('open-source','Open source','Robot libre et partageur','un grand cœur de code','happy','grin',r=HR,l=HL,head_=BLUSH,head=('rot',2,-5,5),P_=at(120,182,A(at(0,0,HEARTP,2.7)+at(0,-3,lin(TAG,'#fff',3.2),1.25),'sc',1,.96,1.08))+up(HEARTP,2.6,((28,70,.7),(212,64,.7))))
act('mode-sombre','Mode sombre','Robot qui passe en mode sombre','un clic et la nuit tombe','open','smile',r=(170,182),l=(70,182),pose=LOOKDOWN,back=A(cir(120,104,112,NAVY)+''.join(at(x,y,STAR,k) for x,y,k in((40,60,.6),(196,54,.7),(28,128,.45),(212,126,.5),(84,12,.5))),'on',4),P_=box(82,164,76,36,18,'#BFE0FA',sk('#8794C2',3))+A(box(82,164,76,36,18,'#46527A',sk('#8794C2',3)),'on',4)+A(cir(101,182,14,GOLD,sk('#EE9328',2)),'toggle',4,0,38)+A(cir(139,182,14,'#F4F6FF',sk(STEEL,2))+cir(134,178,3,STEEL)+cir(143,186,4,STEEL),'on',4))
gob=lambda x,y,r_=0:f'<g transform="translate({x} {y}) rotate({r_})">'+pth('M-9 -12h18l-3 24h-12z','#fff',sk(STEEL,2))+box(-9.5,-5,19,9,1,WOOD)+box(-11,-16,22,5,2,'#6E452C')+'</g>'
act('nuit-blanche','Nuit blanche','Robot en pleine nuit blanche','trop de code, trop de café','half','yawn',r=(134,167),l=(106,167),pose={'head':'translateY(4px)','eyes':'translateY(3px)'},mr=('rot',.5,-5,8),ml=('rot',.6,-8,5),mouth=('sc',5,.25,1.1),head=('rot',5,-3,5),P_=portable+gob(192,202)+gob(214,203)+gob(203,175)+gob(38,210,82)+pth('M206 10a19 19 0 1 0 16 30a16 16 0 0 1 -16 -30z','#FFE27A',sk('#E9C46A',1.5))+A(at(30,40,STAR,.6),'op',2,.1,1)+A(at(52,18,STAR,.45),'op',2,1,.1))
casq=box(72,70,96,42,14,NAVY,sk('#8794C2',3))+lin('M62 82h10M168 82h10','#5B6A97',9)+box(82,80,76,20,9,'#46527A')+A(lin('M90 90h22','glow',5),'mx',1.8,0,38)
act('realite-virtuelle','Réalité virtuelle','Robot en réalité virtuelle','attrape des formes imaginaires','none','wow',r=(190,140),l=(50,140),head_=casq,mr=('rot',1.8,-22,16),ml=('rot',2.2,18,-18),head=('rot',3,-8,8),torso=('rot',3,4,-4),P_=''.join(at(x,y,A(A(g,'spin',5,0,360),'my',t,-7,7)) for x,y,g,t in((34,58,box(-12,-12,24,24,2,'none',sk('#7DD3C8',3.5)),2.2),(208,48,pth('M0 -15l14 25h-28z','none',sk('#FF6B5E',3.5)+' stroke-linejoin="round"'),1.8),(212,190,cir(0,0,12,'none',sk('#7F8FD0',3.5))+lin('M-12 0h24','prop',3),2.6),(26,186,pth('M0 -14l12 14l-12 14l-12 -14z','none',sk('#FFC93D',3.5)+' stroke-linejoin="round"'),2))))
act('impression-3d','Impression 3D','Robot qui imprime en 3D','sa propre figurine, couche par couche','open','grin',r=(174,166),l=(62,180),shift=-38,pose={'eyes':'translate(7px,3px)'},P_=box(158,86,78,8,3,'#5B6A97')+box(158,86,8,128,3,'#5B6A97')+box(228,86,8,128,3,'#5B6A97')+box(154,206,86,11,4,NAVY,sk('#8794C2',2))+at(197,186,A(at(0,-20,mini,1.25),'fill2',5,o=(0,18)))+A(A(box(-9,-10,18,14,3,'accent',sk('#D9483C',2))+pth('M-5 4h10l-5 8z',STEEL),'mx',.7,-15,15),'monte',5))
drone=box(-16,-7,32,14,7,NAVY,sk('#8794C2',2.5))+lin('M-14 -4L-30 -10M14 -4L30 -10M-10 7l-5 8M10 7l5 8','#8794C2',3.5)+cir(0,1,4,'accent')+A(ell(-30,-13,14,3,STEEL),'eq2',.14,1,-.2,(-30,-13),e='linear')+A(ell(30,-13,14,3,STEEL),'eq2',.14,1,-.2,(30,-13),e='linear')
act('drone','Drone','Robot pilote de drone','manette en main, les yeux au ciel','open','grin',r=(158,176),l=(82,176),shift=-20,look=('mx',3.2,1,8),pose={'eyes':'translateY(-6px)','head':'rotate(4deg)'},mr=('rot',.5,-5,5),ml=('rot',.6,5,-5),P_=box(94,168,52,24,9,NAVY,sk('#8794C2',2.5))+lin('M142 170V154','#8794C2',3)+cir(107,180,5,STEEL)+cir(133,180,5,'accent')+at(196,34,A(A(drone,'rot',3.2,-9,9),'my',1.6,-8,14)))
# --- Exclusivités, deuxième série ------------------------------------------------
# robot
ecrou=pth('M0 -8L7 -4V4L0 8L-7 4V-4Z',STEEL,sk('#5B6A97',2))+cir(0,0,2.8,'#5B6A97')
act('huiler','Se huiler','Robot qui se huile','une goutte dans les rouages','happy','smile',r=(140,162),l=(50,146),held=pth('M-10 -4h22v22h-22z','accent',sk('#D9483C',2))+pth('M-8 -4L0 -14L10 -4z','#D9483C')+lin('M-2 -12L-30 -24',STEEL,4),mr=('rot',1.6,-3,5),ml=('rot',1.6,-12,14),head=('rot',2,-8,-2),P_=at(106,140,A(pth(TEAR,NAVY),'drift',1.6,-6,20))+A(at(46,120,STAR,.7),'flash',2.4,o=(46,120)))
act('tete-volante','Tête volante','Robot qui perd la tête','elle décolle sur son ressort','open','wow',r=(182,126),l=(58,126),pose={'eyes':'translateY(3px)'},head=('my',2,2,-27),mr=('rot',.6,-8,8),ml=('rot',.6,8,-8),torso_=lin('M120 138l-17 -4l34 -7l-34 -7l34 -7l-34 -7l17 -4',STEEL,5),css='\n@ .rbt-a-torso>.rbt-limb{opacity:0}',P_=''.join(A(lin(d,'accent',4),'op',1,1,0) for d in('M84 128l-9 -5','M156 128l9 -5')))
act('hologramme','Hologramme','Robot projecteur','un cube bleu jaillit de son plastron','open','smile',r=(178,176),l=(62,176),shift=-40,pose={'eyes':'translate(8px,-4px)'},led=('op',.5,1,.5),P_=A(pth('M82 165L162 24H236L88 168z','glow','opacity=".35"'),'op',.9,.7,1)+at(198,62,A(lin('M0 -28L25 -14V14L0 28L-25 14V-14ZM0 0V28M0 0L25 -14M0 0L-25 -14','#2FA9B8',3.5),'sx2',3))+A(at(166,112,STAR,.5),'op',1,0,1))
act('aimant','Aimant','Robot magnétique','attire boulons et écrous','open','grin',r=(184,140),l=(62,180),shift=-24,held=at(8,-14,lin('M-13 -14V2a13 13 0 0 0 26 0V-14','#E5533D',10)+lin('M-13 -14v-4M13 -14v-4','#fff',10),1,48),mr=('rot',.3,-2,2),P_=''.join(at(196+x,112+y,A(at(0,0,ecrou,k),'attire',1.6,a,b,d=d)) for x,y,k,a,b,d in((6,-6,1,30,-70,0),(12,6,.8,24,60,.4),(2,10,.9,-10,90,.8),(-4,-12,.8,-20,-80,1.2))))
act('ressort','Sur ressort','Robot monté sur ressort','boing, boing','happy','grin',r=(188,134),l=(52,134),torso=('bond',1),css='\n@ .rbt-a-ll,@ .rbt-a-lr{opacity:0}',ant=('rot',.5,-16,16),mr=('rot',.5,-14,14),ml=('rot',.5,14,-14),back=lin('M120 210l-16 -5l32 -7l-32 -7l32 -7l-32 -7l32 -7l-16 -5',STEEL,5.5))
act('solaire','Énergie solaire','Robot qui se recharge au soleil','panneau déployé, plein d\'énergie','closed','smile',r=(166,176),l=(74,176),led=('op',1,.3,1),bulb=('op',1,.3,1),head=('rot',3.6,-3,3),back=sun,P_=A(pth('M76 162h88l12 44H64z','#3A6FC4',sk('#DCE2F5',3.5)+' stroke-linejoin="round"')+lin('M72 177h96M68 191h104M98 162l-7 44M120 162v44M142 162l7 44','#8FB4F0',2)+A(pth('M84 166l20 0l-12 36l-20 0z','#fff','opacity=".35"'),'mx',3,0,66),'rot',3.6,-2,2,(120,184)))
boule=cir(0,0,20,STEEL)+lin('M-19 -6h38M-19 6h38M-7 -19v38M7 -19v38','#fff',1.8)+''.join(box(x,y,8,8,1,c) for x,y,c in((-5,-4,'accent'),(8,-14,GOLD),(-16,8,'glow'),(9,8,'prop-f')))
act('disco','Mode disco','Robot en mode disco','boule à facettes et pas de danse','happy','grin',r=(184,118),l=(58,176),mr=('rot',1,-8,30),ml=('rot',1,-30,10),torso=('rot',1,-6,6),head=('rot',.5,-5,5),fl=('rot',.5,0,-14),fr=('rot',.5,14,0),led=('op',.25,1,.2),bulb=('op',.25,.2,1),back=''.join(A(pth(f'M40 26L{a} 226H{b}z',c,'opacity=".3"'),'op',1.2,1,.05,d=d) for a,b,c,d in((-10,50,'accent',0),(70,120,GOLD,.4),(150,210,'glow',.8)))+lin('M40 -16V6','#8794C2',3)+at(40,24,A(boule,'rot',1.2,-10,10)))
# chat
act('souris','Chasser la souris','Chat qui chasse une souris','d\'ordinateur, évidemment','open','grin',r=(180,166),l=(66,176),shift=-34,pose={'eyes':'translate(6px,4px) scale(1.1)','torso':'translateY(6px)'},torso=('rot',.5,-2,4),mr=('throw',1.6,-34,16),P_=A(lin('M212 190Q238 160 214 130T226 60','#8794C2',3)+pth('M184 208q0 -22 22 -22t22 22q0 6 -6 6h-32q-6 0 -6 -6z','#fff',sk('#8794C2',2.5))+lin('M206 187v10','#8794C2',2.5)+box(203,190,6,9,3,'accent'),'mx',1.6,-8,9))
act('clavier','Dormir sur le clavier','Chat couché sur le clavier','« jjjjjjjjjj » envoyé en production','closed','smile',r=(164,178),l=(76,178),pose={'torso':'translateY(12px)','head':'translateY(9px) rotate(5deg)'},css='\n@ .rbt-a-fl,@ .rbt-a-fr{opacity:0}',torso=('sc',3.6,1,1.025),head=('rot',3.6,0,2),P_=box(34,192,172,26,6,NAVY,sk('#8794C2',2.5))+''.join(box(40+i*12.4+(j%2)*3,196+j*9.5,10,7.5,1.5,'#DCE2F5' if (i+j)%5 else 'accent') for j in range(2) for i in range(13))+at(192,40,A(bubble('prop-f','transform="scale(1.35 1.05)"')+T(0,2,'jjjjjjjj','#fff',14),'sc',1.8,.94,1.06)))
act('laser','Point laser','Chat qui poursuit un laser','impossible à attraper','open','o',r=(178,150),l=(62,168),pose={'eyes':'scale(1.12)'},look=('mx',1.6,7,-7),hop=('my',.4,0,-6),mr=('rot',.4,-24,14),ml=('rot',.4,-14,24),head=('rot',1.6,6,-6),P_=A(cir(204,196,14,'#FF2D3F','opacity=".25"')+cir(204,196,6,'#FF2D3F')+cir(202,194,2,'#fff'),'point',3.2))
act('renverser','Pousser la tasse','Chat qui pousse une tasse','sans la quitter des yeux','half','side',r=(176,156),l=(62,180),shift=-44,pose={'eyes':'translateX(7px)'},mr=('pousse',3.2),P_=box(150,170,54,7,2,WOOD)+box(156,177,7,39,1,'#8A5A3C')+A(at(172,158,box(-11,-12,21,24,4,'#fff',sk(STEEL,2.5))+lin('M10 -6q9 0 9 7t-9 6',STEEL,3.5)+box(-11,-4,21,5,0,'accent')),'tombe',3.2,o=(172,158))+A(''.join(lin(d,'accent',4) for d in('M200 206l-7 -7','M212 202v-9','M224 206l7 -7')),'flash',3.2,o=(212,214),d=-.4))
act('ronronner','Ronronner','Chat qui ronronne','moteur de tendresse','closed','smile',r=(158,184),l=(82,184),sit=True,head_=BLUSH,torso=('mx',.12,-.7,.7),head=('rot',3.4,-4,4),P_=up(T(0,0,'rrr','prop-f',17),2.6,((30,80,1),(208,70,1.1)))+up(HEARTP,3.2,((48,40,.6),(204,130,.7))))
# castor
act('claquer-queue','Claquer de la queue','Castor qui claque de la queue','le signal d\'alerte des castors','open','wow',r=(180,140),l=(60,140),ant=('throw',1.2,34,-6),css='\n@ .rbt-p-ant{transform:none}',hop=('my',1.2,0,-2),pose={'eyes':'translateX(-7px)'},P_=A(''.join(lin(d,'accent',4.5) for d in('M16 206l-9 5','M22 218l-6 8','M14 190l-10 -2')),'op',1.2,0,1,d=.3)+''.join(at(30,206,A(cir(0,0,3.5,BLUE),'drift',1.2,x,y,d=d)) for x,y,d in((-16,-40,.7),(4,-52,.75),(20,-36,.8))))
act('abattre','Abattre un arbre','Castor qui abat un arbre','quelques coups de dents, et timber !','happy','none',r=(176,160),l=(62,180),shift=-36,pose={'head':'rotate(7deg) translateX(4px)'},head=('mx',.2,-2,3),P_=A(box(194,70,24,104,3,'#8A5A3C',sk('#6E452C',2.5))+''.join(pth(f'M206 {y}l{w} 34h-{2*w}z',GREEN,sk('#27A677',2)+' stroke-linejoin="round"') for y,w in((58,30),(34,25),(10,19)))+pth('M194 174h24l-12 14z','#E3BE8C'),'abat',4,o=(206,186))+pth('M206 190l14 -10v36h-28v-36z','#8A5A3C',sk('#6E452C',2.5)+' stroke-linejoin="round"')+''.join(at(190,180,A(box(-3,-2,7,4,1,'#E3BE8C'),'fall',.9,-8-i*9,34,d=i*.3)) for i in range(3)))
act('hutte','Dans sa hutte','Castor dans sa hutte','pointe le bout du museau','open','smile',r=(166,168),l=(74,168),css='\n@ .rbt-a-fl,@ .rbt-a-fr,@ .rbt-a-ll,@ .rbt-a-lr,@ .rbt-shadow{opacity:0}',hop=('my',3.6,26,2),look=('look',3.6,-6,6),P_=clip(pth('M18 222Q30 172 84 164Q120 156 156 164Q210 172 222 222z','#7A5233',sk('#4F331D',3))+lin('M40 200L92 176M34 214L70 184M148 174L204 200M168 180L212 212M60 212L120 172M110 212L166 172M96 170L150 206M130 214L190 186M80 182L112 210','#A9764B',5)+lin('M52 206L86 190M156 206L190 196','#E3BE8C',4)+A(pth(wave,BLUE,'transform="translate(0 10)"'),'mx',2.6,-24,24)))
act('flotter','Flotter','Castor qui flotte','fait la planche avec son rondin','closed','smile',r=(166,164),l=(74,164),pose={'torso':'translateY(10px)'},css='\n@ .rbt-shadow{opacity:0}',hop=('my',2.6,2,-6),head=('rot',2.6,-3,3),front=box(56,158,128,22,10,'#9C6B42',sk('#6E452C',2.5))+cir(174,169,7,'#E3BE8C',sk('#6E452C',2))+lin('M70 165h26M104 172h36','#6E452C',2.2),P_=clip(A(pth(wave,BLUE,'transform="translate(0 -14)"'),'mx',2.6,-26,26)+A(pth(wave,'#4E9AD4','transform="translate(8 0)"'),'mx',2,20,-24)))
act('plan-barrage','Plan du barrage','Castor ingénieur','casque et plans, tout est calculé','open','side',r=HR,l=HL,pose=dict(LOOKDOWN,noant=1),look=('mx',2.4,-5,5),head_=pth('M76 62a44 32 0 0 1 88 0z',GOLD)+box(66,58,108,8,4,'#EE9328')+box(114,30,12,28,4,'#EE9328'),P_=box(76,154,88,54,4,'#3A6FC4',sk('#8FB4F0',3))+A(lin('M84 196q9 -8 18 0t18 0M108 190h44M112 182h36M116 174h28M120 166h20M84 166h14M84 173h10','#fff',2.8,DASH),'dash2',4,100,0))
branche=lin('M-34 0H34','#8A5A3C',6)+''.join(pth('M0 0q10 -12 22 -6q-6 12 -22 6z',GREEN,f'transform="translate({x} 0) scale({k} {v})"') for x,k,v in((-22,.9,1),(-4,.9,-1),(12,.9,1),(28,.7,-1)))
act('provisions','Faire ses provisions','Castor et ses provisions','des branches plein les bras','happy','grin',r=(158,178),l=(82,178),hop=('my',.6,0,-5),fl=('rot',.6,-14,6),fr=('rot',.6,6,-14),torso=('rot',1.2,-3,3),P_=A(at(120,184,branche,1,-7)+at(118,172,branche,1,6)+at(122,162,branche,.92,-3),'rot',1.2,-3,3,(120,198)))
# dragon
act('envol','Prendre son envol','Dragon qui s\'envole','grands battements d\'ailes','happy','grin',r=(186,166),l=(54,166),css='\n@ .rbt-aile-g,@ .rbt-aile-d{animation-duration:.36s}',hop=('my',1.8,-8,-26),shadow=('sc',1.8,.75,.5),torso=('rot',1.8,-4,4),fl=('rot',.9,-10,12),fr=('rot',.9,12,-10),mr=('rot',.9,-12,12),ml=('rot',.9,12,-12),P_=''.join(at(x,y,A(at(0,0,cloudb.replace('class="rbt-prop-f"','fill="#C3CFEE"'),.7),'drift',2.4,0,60,d=d)) for x,y,d in((22,60,0),(218,70,.8),(28,150,1.6))))
coq='M92 188Q94 150 120 148Q146 150 148 188Q148 216 120 216Q92 216 92 188Z'
act('oeuf','L\'œuf éclot','Dragon qui couve un œuf','un petit pointe le museau','star','grin',r=(170,186),l=(70,186),head=('rot',2,-5,5),P_=at(120,166,A(at(0,0,mini,1.1),'my',3.4,18,-9))+pth('M92 186l9 -8l9 9l10 -10l10 10l9 -9l9 8q0 30 -28 30t-28 -30z','#FFF1D6',sk('#D9B98A',2.5)+' stroke-linejoin="round"')+cir(106,199,4,'#8FD0C4')+cir(132,204,5,'#8FD0C4')+cir(128,192,2.5,'#8FD0C4')+A(at(60,140,STAR,.7),'op',1.6,0,1)+A(at(182,136,STAR,.8),'op',1.6,1,0))
act('ronds-de-fumee','Ronds de fumée','Dragon qui souffle des ronds','pause bien méritée','half','o',r=(172,184),l=(68,184),sit=True,head=('rot',3.6,-2,4),mouth=('sc',1.8,.7,1.5),P_=''.join(at(152,104,A(ell(0,0,11,6,'none',sk('#A9B5DA',4.5)),'drift',3.6,34+i*9,-92+i*12,d=i*.9)) for i in range(4)))
act('forge','À la forge','Dragon forgeron','martèle une lame rougeoyante','angry','grin',r=(180,150),l=(62,180),shift=-36,pose={'eyes':'translate(6px,4px)'},held='<g transform="rotate(-18)">'+lin('M-6 0h32',WOOD,6)+box(20,-13,15,26,4,'#8794C2')+'</g>',mr=('throw',.9,-46,20),torso=('throw',.9,-3,4),P_=pth('M166 188h62q-4 12 -20 13l4 15h-34l4 -15q-14 -1 -16 -13z','#5B6A97',sk(NAVY,2.5)+' stroke-linejoin="round"')+A(lin('M172 183h56','#FF9F1C',7)+lin('M176 183h48','#FFE27A',2.5),'op',.9,1,.7)+lin('M172 183h-6',WOOD,7)+''.join(at(204,178,A(cir(0,0,2.6,GOLD),'drift',.9,x,y,d=.55)) for x,y in((-22,-28),(-6,-40),(12,-36),(26,-22))))
act('chateau','Sur le donjon','Dragon perché sur un donjon','veille sur son royaume','open','smile',r=(164,168),l=(76,168),css='\n@ .rbt-a-fl,@ .rbt-a-fr,@ .rbt-a-ll,@ .rbt-a-lr,@ .rbt-shadow{opacity:0}',look=('look',4,-6,6),head=('rot',4,-5,5),P_=pth('M50 226V176h20v12h18v-12h20v12h24v-12h20v12h18v-12h20v50z','#A9B0C4',sk('#7C849C',3)+' stroke-linejoin="round"')+lin('M62 200h22M96 206h24M140 200h26M172 210h14M74 214h18','#7C849C',2.5)+pth('M112 226v-12a8 8 0 0 1 16 0v12z',NAVY)+lin('M204 186V104','#8A5A3C',4.5)+A(pth('M204 104q-14 -8 -34 2l8 11l-8 11q20 -8 34 0z','accent'),'sc',1.4,1,.9,(204,116))+at(28,60,cloudb.replace('class="rbt-prop-f"','fill="#C3CFEE"'),.8))
# orignal
act('crepes','Crêpes au sirop','Orignal et ses crêpes','une bonne coulée de sirop d\'érable','happy','tongue',r=(168,186),l=(72,186),head_=BLUSH,head=('rot',2,-4,5),P_=''.join(box(88+(i%2)*3,190-i*8,60,9,4.5,'#E9B565',sk('#C98B3C',1.8)) for i in range(4))+pth('M92 166q28 -10 54 0q3 5 0 8q-3 12 -7 0q-3 -3 -6 0q-3 20 -8 0q-3 -3 -6 0q-4 14 -8 0q-12 2 -19 -8z','#A8551E')+box(113,155,14,9,2,'#FFE27A',sk('#E9C46A',1.5))+ell(120,204,48,7,'#fff',sk(STEEL,2.5))+at(150,136,A(pth(TEAR,'#A8551E'),'drift',1.4,-6,24))+up(HEARTP,2.8,((30,80,.7),(212,96,.7))))
act('aurore','Aurore boréale','Orignal sous les aurores','le ciel danse au-dessus de lui','star','wow',r=(182,160),l=(58,160),pose={'eyes':'translateY(-4px)','head':'rotate(-3deg)'},head=('rot',5,-4,4),back='<clipPath id="rbt-nuit"><circle cx="120" cy="104" r="118"/></clipPath><g clip-path="url(#rbt-nuit)">'+(cir(120,104,118,'#1B2547')+''.join(A(pth(f'M-20 {y}Q30 {y-34} 80 {y-6}T180 {y-10}T260 {y-22}V{y+34}Q210 {y+20} 160 {y+44}T60 {y+42}T-20 {y+60}z',c,'opacity=".5"'),'mx',t,-12,12) for y,c,t in((22,GREEN,5),(48,'#7DF3E1',6.5),(78,'#9A6BE0',8)))+''.join(A(at(x,y,STAR,k),'op',2.4,.2,1,d=d) for x,y,k,d in((30,20,.4,0),(212,34,.5,.8),(18,120,.4,1.5),(222,110,.35,.4))))+'</g>')
ampoules=((46,14,'accent'),(62,4,GOLD),(82,10,'glow'),(74,34,'prop-f'),(52,38,GREEN),(194,14,GOLD),(178,4,'accent'),(158,10,GREEN),(166,34,'glow'),(188,38,'prop-f'))
act('guirlande','Bois illuminés','Orignal en habits de fête','une guirlande dans les bois','happy','grin',r=(182,150),l=(58,150),head=('rot',1.6,-4,4),mr=('rot',1.6,-10,10),ml=('rot',1.6,-10,10),head_=lin('M44 22Q54 26 62 12T84 18T72 40T50 44Q80 60 120 52T190 44Q160 48 168 40T156 18T178 12T196 22',GREEN,2.5)+''.join(A(cir(x,y,5.5,c,sk('#fff',1.5)),'op',1,1,.25,d=(i%3)*.33) for i,(x,y,c) in enumerate(ampoules)),P_=flakes(),css='\n@ .rbt-sn{animation:rbt-snow 5s linear infinite both}\n@keyframes rbt-snow{0%{transform:translate(0,-10px);opacity:0}10%,88%{opacity:1}35%{transform:translate(8px,66px)}70%{transform:translate(-4px,144px)}to{transform:translate(5px,212px);opacity:0}}')
merle=oiseau.replace('#FFE45C','#6FB7EA').replace('#F2C200','#4E8FC4')
act('perchoir','Perchoir à oiseaux','Orignal et ses oiseaux','ses bois affichent complet','open','smile',r=(178,176),l=(62,176),pose={'eyes':'translateY(-5px)','torso':'translateY(5px)'},look=('look',3,-6,6),head=('rot',4,-1.5,1.5),head_=at(50,3,A(merle,'my',.7,0,-3),.62)+f'<g transform="translate(192 4) scale(-.62 .62)">{A(oiseau,"my",.9,0,-3)}</g>'+pth('M142 36h26q-3 12 -13 12t-13 -12z','#8A5A3C')+lin('M142 38l24 5M146 45l20 -7','#C99B66',1.8)+cir(150,34,4.5,'#DCEBF7')+cir(159,34,4.5,'#DCEBF7'),P_=up(NT,2.4,((26,60,.6),(216,56,.6))))
act('canot','En canot','Orignal en canot','pagaie sur le lac','open','grin',r=(176,150),l=(110,160),pose={'torso':'translateY(6px)'},css='\n@ .rbt-shadow{opacity:0}\n@ .rbt-a-hop{transform-origin:120px 200px}',hop=('rot',2.4,-3,3),mr=('rot',2.4,-14,14),ml=('rot',2.4,-8,8),held=lin('M-22 -34L20 40',WOOD,5)+pth('M14 34l14 -7l12 24q-10 10 -20 2z',WOOD,sk('#8A5A3C',2)),P_=clip(A(pth('M12 170Q36 186 120 186T228 170Q222 210 186 214H54Q18 210 12 170z',RED,sk('#B93A30',3)+' stroke-linejoin="round"')+lin('M24 186Q60 198 120 198T216 186','#FFF1D6',4),'rot',2.4,-3,3,(120,200))+A(pth(wave,BLUE,'transform="translate(0 0)"'),'mx',2.6,-26,26)+A(pth(wave,'#4E9AD4','transform="translate(8 12)"'),'mx',2,20,-24)))

# --- Informatique, quatrième série ----------------------------------------------
KF.update({'crans':'0%,20%{transform:none}24%,44%{transform:translateY(11px)}48%,68%{transform:translateY(22px)}72%,94%{transform:translateY(33px)}to{transform:none}',
'aspire':'0%{transform:translate(var(--a),var(--b));opacity:0}15%{opacity:1}80%{transform:translate(0,0) scale(.12) rotate(400deg);opacity:1}85%,to{transform:scale(0);opacity:0}',
'usb':'0%,8%{transform:none}14%,18%{transform:translateX(9px)}24%{transform:none}34%{transform:rotate(180deg)}40%,44%{transform:translateX(9px) rotate(180deg)}50%{transform:rotate(180deg)}62%{transform:rotate(360deg)}70%,92%{transform:translateX(20px) rotate(360deg)}to{transform:rotate(360deg)}',
'main':'0%,12%,to{transform:translateY(34px)}45%,80%{transform:none}'})
UNIT.update({'aspire':'px'})
KF['electron']='0%{transform:translate(34px,0px)}12.5%{transform:translate(24px,8px)}25%{transform:translate(0px,12px)}37.5%{transform:translate(-24px,8px)}50%{transform:translate(-34px,0px)}62.5%{transform:translate(-24px,-8px)}75%{transform:translate(-0px,-12px)}87.5%{transform:translate(24px,-8px)}to{transform:translate(34px,0)}'
KF['ligne']='0%,6%{opacity:0}10%,92%{opacity:1}to{opacity:0}'
# Code
act('hello-world','Hello, world !','Robot qui dit bonjour au monde','le tout premier programme','happy','grin',r=(186,132),l=(62,180),shift=-26,mr=('rot',.8,-16,14),hop=None,P_=A(box(126,-8,110,34,10,'screen',sk('#8794C2',3))+pth('M164 25h16l-18 14z','screen')+T(177,14,'Hello, world!','glow',13)+A(box(224,3,3,14,1,'accent'),'op',.8,1.4,-.4),'sc',2,.96,1.03,(170,30)))
act('pas-a-pas','Pas à pas','Robot qui débogue pas à pas','point d\'arrêt, puis ligne par ligne','open','side',r=(134,131),l=(110,176),shift=-36,pose={'eyes':'translateX(7px)'},look=('my',4,-2,4),P_=mur(A(box(161,37,72,11,2,GOLD,'opacity=".45"'),'crans',4)+''.join(lin(f'M{174+x} {43+i*11}h{w}',c,3.5) for i,(x,w,c) in enumerate(((0,40,'glow'),(8,34,'#C9D3EE'),(8,26,'accent'),(8,38,'#C9D3EE'),(0,20,'glow'))))+A(cir(166,43,4,RED),'sc',1,1,1.25,(166,43)),80))
act('autocompletion','Autocomplétion','Robot et l\'autocomplétion','la bonne suggestion apparaît','open','grin',**POINTE,P_=mur(lin('M166 46h22','glow',4)+A(box(190,40,2.5,12,1,'accent'),'op',.8,1.4,-.4)+A(box(182,56,50,44,4,'#fff')+box(182,56,50,14,4,'prop-f')+lin('M188 63h30','#fff',3)+lin('M188 78h34M188 90h24',STEEL,3),'pop',3.4,o=(184,56)),92))
touche=lambda t,c,w:box(-w/2,-34,w,26,5,'#fff',sk(c,3))+box(-w/2,-13,w,6,3,c)+T(0,-17,t,NAVY,11)
act('indentation','Tabulation ou espaces','Robot face au grand débat','tabulation ou espaces ?','open','zig',r=(186,150),l=(54,150),held=touche('Espace','#E5533D',50),heldl=touche('Tab','#4E9AD4',34),look=('look',2.4,-8,8),head=('rot',2.4,-6,6),mr=('rot',2.4,10,-10),ml=('rot',2.4,10,-10))
act('dette-technique','Dette technique','Robot qui traîne sa dette technique','un boulet bien lourd','half','zig',r=(172,182),l=(56,166),shift=-34,pose={'torso':'rotate(-8deg)'},torso=('mx',1.2,-3,2),fl=('rot',1.2,-14,4),P_=lin('M104 212Q128 224 146 214T176 206',STEEL,5,'stroke-dasharray="7 6"')+A(cir(202,190,29,NAVY,sk('#8794C2',2.5))+lin('M184 176q6 -9 16 -10','#8794C2',4)+T(202,197,'DETTE','#fff',14),'mx',1.2,2,-2)+drops(((52,76),(66,52))))
pans=box(-22,-7,44,14,7,'#F0B98A',sk('#C98B5C',2))+box(-8,-7,16,14,1,'#F8D9BC')+''.join(cir(x,y,1.2,'#C98B5C') for x in(-4,4) for y in(-3,3))
act('hotfix','Correctif d\'urgence','Robot qui pose un correctif','un pansement sur le serveur','open','side',r=(180,144),l=(62,180),shift=-36,pose={'eyes':'translate(7px,4px)'},held=at(8,-10,pans,.7,-25),mr=('rot',1.2,-8,6),P_=rack(206,142,5,56)+at(206,172,pans,1.05,38)+at(206,172,pans,1.05,-38)+''.join(at(x,138,A(cir(0,0,6,'#9AA3BF','opacity=".7"'),'drift',2,x-206,-44,d=d)) for x,d in((196,0),(214,1))))
act('bug-cravate','C\'est une fonctionnalité','Robot qui présente un bug','« ce n\'est pas un bug »','wink','grin',r=(180,146),l=(56,158),shift=-34,mr=('rot',1.6,-6,8),ml=('rot',1.6,-10,10),P_=pth('M176 168h56l-7 48h-42z','#5B6A97',sk(NAVY,2.5))+box(170,160,68,11,4,'#8794C2')+T(204,199,'V2',GOLD,17)+at(204,140,A(''.join(lin(d,NAVY,3) for d in('M-13 -4l-9 -5M-14 3h-10M-12 10l-7 7','M13 -4l9 -5M14 3h10M12 10l7 7','M-4 -24l-5 -9M4 -24l5 -9'))+ell(0,2,15,17,'accent')+lin('M0 -4V18',NAVY,2.2)+cir(-7,8,2.6,NAVY)+cir(7,8,2.6,NAVY)+cir(0,-17,10,NAVY)+cir(-4,-19,2.6,'#fff')+cir(4,-19,2.6,'#fff')+pth('M0 -5l-10 -5v10zM0 -5l10 -5v10z',GOLD)+cir(0,-5,2.4,'#EE9328'),'rot',1.6,-5,5,(0,18)))+up(STAR,2,((178,104,.6),(230,100,.6))))
act('monolithe','Monolithe','Robot qui pousse un monolithe','un seul bloc, rien ne bouge','closed','zig',r=(184,142),l=(134,166),shift=-40,pose={'torso':'rotate(8deg)'},torso=('mx',1,-2,3),fl=('rot',.5,-10,2),fr=('rot',.5,2,-10),P_=A(pth('M156 216V34q0 -14 14 -16l50 -8q14 0 14 14v192z','#7C849C',sk('#5B6385',3)+' stroke-linejoin="round"')+pth('M156 216V34q0 -14 14 -16l6 -1v199z','#959DB5')+lin('M196 60l-8 22l12 14l-6 20M222 150l-10 14l6 18','#5B6385',3)+''.join(box(x,y,9,9,1.5,GOLD if (x+y)%3 else NAVY) for x in(190,206) for y in(126,196)),'rot',1,0,.8,(234,216))+drops(((44,74),(58,52))))
act('bac-a-sable','Bac à sable','Robot dans son bac à sable','un environnement sans danger','happy','smile',r=(178,172),l=(62,172),css='\n@ .rbt-a-fl,@ .rbt-a-fr{opacity:0}',held=lin('M0 -8L6 22',WOOD,4.5)+pth('M0 20l14 -3l1 12q-6 8 -13 2z','accent'),mr=('throw',1.8,-26,8),head=('rot',2.4,-4,4),P_=pth('M30 204Q52 186 84 194Q120 182 152 194Q186 186 212 204z','#F2D08A')+pth('M36 198v-24h7v5h6v-5h8v5h6v-5h7v24z','#E3B968',sk('#C99B45',2))+pth('M49 198v-8a4 4 0 0 1 8 0v8z','#A9782E')+lin('M53 174V152',WOOD,2.5)+A(pth('M53 152l18 6l-18 6z','accent'),'sx',1,1,.75,(53,158))+pth('M196 178h22l-4 20h-14z','#4E9AD4',sk('#3A7FB5',2))+box(20,202,200,15,4,WOOD,sk('#8A5A3C',2.5))+lin('M60 203v13M180 203v13','#8A5A3C',2)+''.join(at(176,196,A(cir(0,0,2.2,'#E3B968'),'drift',1.8,x,-26,d=d)) for x,d in((-14,.3),(6,.5))))
# DevOps
def baie(x,c): return box(x-22,150,44,62,5,c,sk(NAVY,2.5))+''.join(box(x-17,156+i*18,34,13,2.5,'#fff','opacity=".28"')+cir(x+11,162.5+i*18,2.6,'#fff') for i in range(3))
act('bleu-vert','Déploiement bleu-vert','Robot qui bascule la production','du bleu au vert, sans coupure','open','grin',r=(182,126),l=(58,126),look=('look',4,-7,7),mr=('rot',4,14,-10),ml=('rot',4,10,-14),P_=baie(28,'#4E9AD4')+baie(212,GREEN)+A(at(28,132,lin('M0 -12V6M-7 -1l7 8l7 -8','accent',5)),'toggle',4,0,184))
act('chaos','Ingénierie du chaos','Robot du chaos','coupe un câble, juste pour voir','half','grin',r=(182,132),l=(62,180),shift=-36,pose={'eyes':'translateX(6px)'},held=A(lin('M-6 6L26 -10','#C9D3EE',5)+cir(-9,9,6,'none',sk('#E5533D',4)),'rot',.8,-10,14,(4,2))+A(lin('M-6 -6L26 10','#C9D3EE',5)+cir(-9,-9,6,'none',sk('#E5533D',4)),'rot',.8,10,-14,(4,-2)),P_=lin('M214 -14V118M214 138V164',NAVY,6)+lin('M214 118l-4 6M214 118l4 7M214 138l-5 -6M214 138l4 -7',GOLD,2.5)+rack(214,164,4,46)+A(at(214,128,STAR,1.5),'flash',1.6,o=(214,128)))
act('sla','99,9 %','Robot fier de sa disponibilité','trois neuf, et ça tient','star','smile',r=HR,l=HL,head=('rot',2.4,-4,4),P_=panel+T(120,183,'99,9 %','glow',19)+A(lin('M88 195h10l4 -7l6 12l5 -8l3 3h36',GREEN,3,DASH),'dash',2.6,100,0)+up(STAR,2.4,((28,72,.7),(212,66,.7))))
act('coffre-fort','Coffre à secrets','Robot et son coffre à secrets','les mots de passe sous clé','wink','smile',r=HR,l=HL,head=('rot',3,-4,4),P_=box(84,152,72,56,6,'#8794C2',sk('#5B6A97',3.5))+box(91,159,58,42,4,'#A9B5DA')+box(94,208,10,7,1,NAVY)+box(136,208,10,7,1,NAVY)+at(114,180,cir(0,0,14,NAVY,sk('#DCE2F5',2.5))+A(lin('M-9 0H9M0 -9V9',GOLD,3.5)+cir(0,-9,2.8,'accent'),'rot',3,-120,150))+box(136,170,6,20,3,GOLD)+A(at(150,158,STAR,.8),'flash',3,o=(150,158)))
act('post-mortem','Post-mortem','Robot qui rend hommage à un serveur','srv-01, parti trop tôt','closed','frown',r=(174,176),l=(110,176),shift=-36,pose={'head':'translateY(7px)'},held=lin('M0 10V-20',GREEN,3.5)+''.join(cir(round(7*math.cos(a*1.2566),1),round(-24+7*math.sin(a*1.2566),1),5,'#fff',sk(STEEL,1)) for a in range(5))+cir(0,-24,4,GOLD),head=('rot',4,-2,2),P_=pth('M172 214V150a31 31 0 0 1 62 0v64z','#A9B0C4',sk('#7C849C',3))+T(203,154,'RIP','#5B6385',17)+T(203,172,'srv-01','#5B6385',12)+lin('M190 184h26','#7C849C',3)+ell(203,215,42,6,GREEN)+lin('M176 212l-3 -9M182 212l1 -8M226 212l4 -9','#27A677',3)+A(at(203,122,cir(0,0,5,'#fff',sk(STEEL,1.5))+ell(0,-13,9,3,'none',sk(GOLD,2.5))+pth('M-5 1q-9 -8 -13 0q6 5 13 3zM5 1q9 -8 13 0q-6 5 -13 3z','#fff',sk(STEEL,1.5))),'my',2.8,4,-10))
def nuage(c): return cloudb.replace('class="rbt-prop-f"',f'fill="{c}"')
act('multi-cloud','Multicloud','Robot qui jongle avec les nuages','trois nuages, deux mains','open','o',r=(178,166),l=(62,166),pose={'eyes':'translateY(-5px)'},mr=('rot',.8,8,-12),ml=('rot',.8,12,-8),look=('mx',1.6,-6,6),P_=''.join(at(120,0,A(at(0,0,nuage(c),.72),'juggle',2.4,d=i*.8,e='linear')) for i,c in enumerate(('#7F8FD0','#FF8A7E','#6CC9A1'))))
act('zombie','Processus zombie','Robot face à un processus zombie','il refuse de mourir','open','wow',r=(166,124),l=(74,124),shift=-32,pose={'eyes':'translate(7px,4px) scale(1.08)'},torso=('mx',.14,-1,1),P_=clip(at(202,214,A(A(lin('M0 20V-40','#6CC788',13)+lin('M-9 -44l-7 -12M-3 -48l-2 -15M4 -48l5 -14M10 -42l10 -8','#6CC788',6.5)+cir(0,-42,11,'#6CC788')+lin('M-5 -14l10 5M-5 -4l10 4','#4FA36A',2.5),'rot',.8,-7,7,(0,20)),'main',3.4)))+pth('M160 226q6 -22 26 -20q16 -10 30 0q18 0 22 20z','#6E5138')+box(168,88,64,24,6,'screen',sk('#8794C2',2.5))+T(200,105,'PID 1313','#6CC788',12))
robinet=box(196,18,44,13,4,'#8794C2')+pth('M196 18h-12q-14 0 -14 16v10h13v-8q0 -5 5 -5h8z','#8794C2')+box(206,4,20,7,3,'accent')+box(213,9,6,10,1,'#5B6A97')
act('fuite-memoire','Fuite de mémoire','Robot face à une fuite de mémoire','les octets s\'échappent goutte à goutte','open','zig',r=(182,170),l=(62,178),shift=-20,pose={'eyes':'translate(6px,-3px)'},held=pth('M-15 -8h32l-5 26h-22z','#4E9AD4',sk('#3A7FB5',2.5))+lin('M-15 -8Q1 -28 17 -8','#8794C2',2.5),head=('rot',2,-3,4),P_=robinet+''.join(at(176,54,A(bit(i%2,'#2FA9B8'),'fall',1.5,(-1)**i*3,98,d=i*.5)) for i in range(3))+ell(196,217,34,6,'#8CCBF2')+''.join(at(x,215,bit(i%2,'#2FA9B8'),.55) for i,x in enumerate((180,196,212))))
page_=box(-8,-10,16,20,2,'#fff',sk(STEEL,1.8))+lin('M-4 -4h8M-4 1h8M-4 6h5',STEEL,1.6)
act('dev-null','/dev/null','Robot devant le trou noir','tout ce qui entre disparaît','open','wow',r=(172,176),l=(56,160),shift=-40,pose={'eyes':'translate(7px,2px) scale(1.06)','torso':'rotate(4deg)'},ml=('rot',.4,-6,8),ant=('rot',.4,2,14),P_=at(202,112,A(ell(0,0,36,36,NAVY)+lin('M-34 0A34 34 0 0 1 0 -34M34 0A34 34 0 0 1 0 34','#9A6BE0',5)+lin('M-25 0A25 25 0 0 0 0 25M25 0A25 25 0 0 0 0 -25','#7F8FD0',4)+lin('M-16 0A16 16 0 0 1 0 -16M16 0A16 16 0 0 1 0 16','glow',3),'spin',2.2,0,360)+cir(0,0,10,'#0B1022'))+''.join(at(202,112,A(page_,'aspire',2.4,a,b,d=d)) for a,b,d in((-70,-90,0),(24,-104,.8),(-20,96,1.6)))+T(202,172,'/dev/null','prop-f',13))
# Données et IA
ventil=lambda x:at(x,180,cir(0,0,17,'#1E2943',sk('#8794C2',2))+A(''.join(pth('M0 0q-3 -12 6 -14q6 6 -6 14z','#A9B5DA',f'transform="rotate({a})"') for a in range(0,360,60)),'spin',.6,0,360)+cir(0,0,3.5,'accent'))
act('gpu','Carte graphique','Robot et sa carte graphique','deux ventilateurs à plein régime','star','grin',r=(174,180),l=(66,180),hop=('my',.6,0,-2),P_=box(66,158,108,44,6,NAVY,sk('#8794C2',3))+ventil(94)+ventil(146)+box(82,202,50,7,1,GOLD)+lin('M88 202v7M96 202v7M104 202v7M112 202v7M120 202v7','#C98A1A',1.5)+''.join(A(box(114+i*5,164,3,32,1.5,c),'op',.9,1,.2,d=i*.3) for i,c in enumerate(('accent',GOLD,'glow'))))
drole=ell(0,0,20,13,'#F7A8B8',sk('#E07BA6',2))+pth('M-17 0l-15 -10v20z','#F7A8B8',sk('#E07BA6',2)+' stroke-linejoin="round"')+cir(10,-4,3,NAVY)+cir(11,-5,1,'#fff')+lin('M-6 12v13h6M7 12v13h6','#E07BA6',3.5)+pth('M0 -12h18v-11h-13v11z',NAVY)+lin('M-4 -12h26',NAVY,3)
act('hallucination','Hallucination','Robot dont l\'IA hallucine','un poisson à pattes, évidemment','star','smile',r=(176,150),l=(62,178),shift=-34,head=('rot',3,-6,5),mr=('rot',2,-8,8),P_=cir(152,84,4,'#E9D9FA')+cir(163,72,6,'#E9D9FA')+pth('M168 60a17 17 0 0 1 4 -32a24 22 0 0 1 42 -10a18 18 0 0 1 22 22a17 17 0 0 1 -8 28a24 14 0 0 1 -36 6a18 14 0 0 1 -24 -14z','#E9D9FA',sk('#9A6BE0',3))+at(202,44,A(drole,'rot',1.2,-9,9),.92))
act('big-data','Big data','Robot face au big data','une montagne de données','open','wow',r=(172,122),l=(62,178),shift=-42,pose={'eyes':'translate(7px,-6px)'},mr=('rot',2,-5,5),P_=''.join(at(x,y,f'<g transform="scale(.42) translate(-120 -185)">{cyl(178)}</g>') for x,y in((172,206),(200,206),(228,206),(172,188),(200,188),(228,188),(186,170),(214,170),(186,152),(214,152),(200,134),(200,116)))+''.join(at(200,96,A(cir(0,0,3.5,c),'drift',2.4,x,-60,d=d)) for x,c,d in((-22,'accent',0),(4,GOLD,.8),(24,GREEN,1.6))))
act('prompt','Rédiger un prompt','Robot qui rédige un prompt','quelques mots et la magie opère','open','smile',r=(170,184),l=(70,184),pose=LOOKDOWN,look=('mx',3.6,-6,6),P_=box(64,160,112,44,12,'#fff',sk('#9A6BE0',3))+lin('M76 175l5 5l-5 5','#9A6BE0',3.5)+A(lin('M90 180h52','#8794C2',4),'sx',3.6,.03,1,(90,180))+at(160,182,cir(0,0,10,'#9A6BE0')+lin('M0 5V-5M-4 -1l4 -4l4 4','#fff',2.8))+''.join(A(at(x,y,STAR,k),'op',1.6,-.2,1.1,d=d) for x,y,k,d in((58,154,.7,0),(182,152,.9,.5),(176,206,.6,1))))
# Réseau, sécurité et matériel
act('deni-de-service','Déni de service','Robot submergé de requêtes','erreur 503, revenez plus tard','spiral','zig',css='\n@ .rbt-spi{animation:rbt-k-spin 1.6s linear infinite;--b:360deg}',r=(166,178),l=(74,178),torso=('mx',.14,-1.2,1.2),head=('rot',.5,-4,4),P_=''.join(at(120,110,A(box(-7,-5,14,10,2.5,c,sk('#fff',1.5)),'aspire',1.6,a,b,d=d)) for a,b,c,d in((-112,-70,'accent',0),(104,-90,'prop-f',.2),(-114,30,GOLD,.4),(112,10,'accent',.6),(-90,-110,'prop-f',.8),(108,70,GOLD,1),(-106,86,'accent',1.2),(80,-114,GREEN,1.4)))+box(82,158,76,44,6,'#fff',sk('#E5533D',4))+T(120,190,'503','#E5533D',28))
masque=f'<path fill="{NAVY}" fill-rule="evenodd" d="M72 84q24 -12 48 -4q24 -8 48 4q2 26 -20 28q-18 0 -28 -12q-10 12 -28 12q-22 -2 -20 -28zM88 94a12 11 0 1 0 24 0a12 11 0 1 0 -24 0zM128 94a12 11 0 1 0 24 0a12 11 0 1 0 -24 0z"/>'
act('proxy','Proxy','Robot intermédiaire masqué','fait passer le message sans dire d\'où','open','side',r=(180,170),l=(60,170),head_=masque,look=('look',3,-5,5),mr=('rot',3,6,-6),ml=('rot',3,-6,6),P_=A(at(64,176,box(-18,-13,36,26,4,'#fff',sk('#8794C2',2.8))+lin('M-16 -11L0 2L16 -11','#8794C2',2.8)+cir(0,4,4.5,'accent')),'toggle',3,0,112))
act('double-facteur','Double authentification','Robot qui confirme son identité','le code arrive sur le téléphone','open','smile',r=(178,150),l=(64,182),pose={'eyes':'translate(5px,2px)'},held=at(4,-14,box(-18,-28,36,58,6,NAVY,sk('#8794C2',3))+box(-14,-21,28,42,2,'#fff')+A(T(0,-5,'482','#4E9AD4',14)+T(0,11,'913','#4E9AD4',14),'op',1.6,1,.35)),mr=('rot',2.4,-4,4),front=lin('M89 170v-7a11 11 0 0 1 22 0v7','#8794C2',5)+box(80,169,40,30,6,GOLD,sk('#EE9328',2.5))+cir(100,181,4,'screen')+lin('M100 183v7','#1E2943',3.5),P_=check(122,166,3.4))
_qr=[(x,y) for x in range(9) for y in range(9) if not((x<3 and y<3) or (x>5 and y<3) or (x<3 and y>5)) and (x*7+y*5+x*y)%3==0]
coin=lambda x,y:box(x,y,19,19,2,'none',sk(NAVY,4))+box(x+6,y+6,7,7,1,NAVY)
act('code-qr','Code QR','Robot qui scanne un code','bip, c\'est lu','open','smile',r=(180,130),l=(62,180),shift=-38,pose={'eyes':'translate(7px,-2px)'},held=at(4,-10,box(-11,-19,22,38,4,NAVY,sk('#8794C2',2.5))+cir(-4,-12,2.5,'#8794C2'),1,14),mr=('rot',2.4,-4,4),P_=box(158,20,78,78,6,'#fff',sk('#8794C2',3))+coin(166,28)+coin(209,28)+coin(166,71)+''.join(box(164+x*7.4,26+y*7.4,6.6,6.6,1,NAVY) for x,y in _qr)+A(lin('M160 34h74','accent',3.5),'my',2.4,0,50))
act('cle-usb','Clé USB','Robot qui branche une clé USB','jamais dans le bon sens du premier coup','half','flat',r=(170,166),l=(62,178),shift=-34,pose={'eyes':'translate(7px,3px)'},head=('rot',4.5,-4,4),P_=box(206,132,34,62,5,NAVY,sk('#8794C2',3))+box(207,156,8,16,1.5,'#0B1022')+lin('M220 142h12M220 184h12','#8794C2',3)+A(cir(226,164,3.5,GREEN),'op',4.5,.1,.1)+A(box(150,154,26,20,4,'accent',sk('#D9483C',2))+box(176,157,13,14,1,STEEL,sk('#8794C2',1.5))+box(180,160,3,3,.5,NAVY)+cir(157,159,1.8,'#fff'),'usb',4.5,o=(168,164)))
ecran=lambda x,c:box(x,42,68,50,5,'screen',sk('#8794C2',3))+lin(f'M{x+34} 92v14M{x+20} 108h28','#8794C2',5)+''.join(A(lin(f'M{x+9} {54+i*9}h{w}',k,3.2),'sx',3.4,.05,1,(x+9,54+i*9),d=c+i*.2) for i,(w,k) in enumerate(((40,'glow'),(28,'#C9D3EE'),(46,'accent'),(22,GREEN))))
act('ecrans-multiples','Écrans multiples','Robot entouré d\'écrans','il en manque sûrement un','open','read',r=(134,167),l=(106,167),mr=('rot',.28,-6,10),ml=('rot',.32,-10,6),look=('look',3,-7,7),head=('rot',3,-6,6),back=ecran(-2,0)+ecran(174,1.2),P_=portable)
sat=box(-9,-8,18,16,3,STEEL,sk('#5B6A97',2))+box(-32,-6,19,12,1.5,'#3A6FC4',sk('#DCE2F5',1.8))+box(13,-6,19,12,1.5,'#3A6FC4',sk('#DCE2F5',1.8))+lin('M-23 -6v12M22 -6v12','#8FB4F0',1.5)+lin('M0 8v5',STEEL,3)+cir(0,15,3,'accent')
act('satellite','Liaison satellite','Robot en liaison satellite','la parabole accroche le signal','open','smile',r=(178,152),l=(62,180),shift=-34,pose={'eyes':'translate(6px,-5px)'},P_=at(192,18,A(A(sat,'rot',4,-10,10),'mx',4,-10,12))+''.join(A(lin(f'M{198-w} {58+i*14}q{w} 9 {2*w} 0','accent',4),'op',1.5,.1,1,d=i*.3) for i,w in enumerate((8,14,20)))+lin('M204 170L188 216M204 170L222 216M196 196h16','#5B6A97',5)+A(pth('M170 132Q176 172 214 174Q236 172 238 148z','#DCE2F5',sk('#8794C2',3)+' stroke-linejoin="round"')+lin('M206 154L200 126','#8794C2',3.5)+cir(199,124,5,'accent'),'rot',4,-5,5,(204,170)))
orb=lambda a,c,t,d:f'<g transform="rotate({a})">'+ell(0,0,34,12,'none',sk('#7F8FD0',2.8))+A(cir(0,0,5,c),'electron',t,d=d,e='linear')+'</g>'
act('quantique','Informatique quantique','Robot quantique','ici et là à la fois','open','wow',r=(182,144),l=(58,160),shift=-34,pose={'eyes':'translate(6px,-3px)'},css='\n@ .rbt-a-hop{animation:rbt-k-superpose 2.4s ease-in-out infinite}\n@keyframes rbt-k-superpose{0%,40%,60%,to{opacity:1;transform:translateX(-34px)}46%,54%{opacity:.35;transform:translateX(-46px)}50%{opacity:.35;transform:translateX(-22px)}}',P_=at(200,64,orb(0,'accent',1.6,0)+orb(60,GREEN,1.9,.6)+orb(120,GOLD,2.2,1.1)+A(cir(-4,-2,6,'accent')+cir(4,-1,6,'#4E9AD4')+cir(0,5,6,GOLD),'sc',1.2,.92,1.1))+A(T(200,136,'|0⟩ + |1⟩','prop-f',14),'op',2.4,1,.3))
# Équipe et design
act('cookies','Bandeau de cookies','Robot face au bandeau de cookies','accepter ? refuser ? grignoter !','open','side',r=(168,170),l=(72,170),look=('look',3,-6,6),pose=LOOKDOWN,head=('rot',3,-4,4),P_=box(22,176,196,40,10,'#fff',sk('#8794C2',3))+at(46,196,miam,.72)+T(88,193,'Cookies',NAVY,13)+lin('M66 203h44',STEEL,3)+box(122,184,42,24,7,'#E4E9F7',sk('#8794C2',2))+T(143,200.5,'Non',NAVY,12)+A(box(170,184,40,24,7,GREEN)+T(190,200.5,'OK','#fff',13),'sc',1.2,1,1.08,(190,196)))
act('captcha','Test anti-robot','Robot face au test anti-robot','moment de malaise','open','zig',r=(172,184),l=(68,184),look=('look',2.4,-9,9),head=('rot',2.4,-3,3),P_=box(56,160,128,46,6,'#fff',sk('#8794C2',3))+box(67,171,24,24,4,'#fff',sk('#8794C2',3))+T(136,180,'Je ne suis',NAVY,13)+T(136,196,'pas un robot',NAVY,13)+A(lin('M71 183l7 8l14 -18',GREEN,5.5),'pop',4,o=(80,183))+drops(((52,78),(190,82))))
_px=['.XX.XX.','XXXXXXX','XXXXXXX','XXXXXXX','.XXXXX.','..XXX..','...X...']
act('pixel-art','Pixel art','Robot qui dessine en pixels','un cœur, carré par carré','open','smile',r=(182,130),l=(62,180),shift=-38,pose={'eyes':'translate(7px,-2px)'},held=lin('M-8 12L10 -14','accent',5.5)+lin('M10 -14l3 -4',NAVY,4),mr=('rot',.6,-6,8),P_=box(158,20,78,78,6,'#fff',sk('#8794C2',3))+lin(''.join(f'M{162+i*10} 24v70M162 {24+i*10}h70' for i in range(8)),'#E4E9F7',1.2)+''.join(A(''.join(box(162.5+x*10,24.5+y*10,9,9,1,'#F78B80' if (x,y) in((1,1),(2,1),(1,2)) else '#E5533D') for x in range(7) if _px[y][x]=='X'),'ligne',4.4,d=4.4-y*.3 if y else 0) for y in range(7)))

KF['roule']='0%,6%{transform:translateX(-34px)}46%,54%{transform:translateX(34px) rotate(360deg)}94%,to{transform:translateX(-34px)}'
tige=lambda h:lin(f'M0 0V-{h}','#7CB342',8)+''.join(lin(f'M-5 -{y}h10','#558B2F',2.5) for y in range(12,h,17))
feuilles=pth('M0 0q14 -12 28 -4q-10 12 -28 4zM0 0q-14 -10 -26 0q10 10 26 0z','#8BC34A',sk('#558B2F',1.5))
act('bambou','Croquer du bambou','Panda qui croque du bambou','une tige après l\'autre','happy','grin',r=(150,134),l=(66,182),held=f'<g transform="translate(2 16) rotate(-24)">{tige(52)}{at(2,-40,feuilles,.8)}</g>',mr=('rot',.7,-5,6),head=('rot',.7,-1,4),mouth=('sc',.35,.7,1.1),P_=''.join(at(126,122,A(box(-3,-1.5,6,3,1,'#8BC34A'),'fall',1.2,x,70,d=d)) for x,d in((-16,0),(8,.4),(20,.8)))+''.join(at(204+x,214,tige(h)) for x,h in((-10,46),(6,70),(20,34)))+at(210,150,feuilles,.9)+at(224,184,feuilles,.6))
act('roulade','Roulade','Panda qui fait une roulade','et une de plus pour la route','happy','grin',r=(150,184),l=(90,184),css='\n@ .rbt-a-hop{transform-origin:120px 138px;animation:rbt-k-roule 3.2s ease-in-out infinite}\n@ .rbt-shadow{animation:rbt-k-mx 3.2s ease-in-out infinite;--a:-34px;--b:34px}\n@keyframes rbt-k-roule{'+KF['roule']+'}\n@keyframes rbt-k-mx{'+KF['mx']+'}',torso=('sc',1.6,1,.97),back=lin('M8 218H232','#8BC34A',5)+''.join(lin(f'M{x} 216l-3 -9M{x+5} 216l3 -8','#7CB342',3) for x in(24,92,160,216)))
act('pneu','Balançoire','Panda sur sa balançoire','un vieux pneu, une corde, le bonheur','happy','smile',r=(180,120),l=(60,120),pose={'fl':'translate(-8px,-4px)','fr':'translate(8px,-4px)'},css='\n@ .rbt-a-hop{transform-origin:120px -40px}\n@ .rbt-a-ll,@ .rbt-a-lr{opacity:0}',hop=('rot',3,-8,8),shadow=('mx',3,28,-28),fl=('rot',1.5,-8,10),fr=('rot',1.5,-10,8),back=A(lin('M60 -40V180M180 -40V180','#B98352',4.5),'rot',3,-8,8,(120,-40)),P_=A(ell(120,184,66,20,'none',sk(NAVY,17))+lin('M58 178q8 -12 28 -14M154 199q18 -3 27 -11','#5B6A97',3),'rot',3,-8,8,(120,-40)))
theiere=pth('M-20 -2q0 -20 20 -20t20 20q0 16 -20 16t-20 -16z','#2FA89A',sk('#1F7F75',2.5))+lin('M18 -4q12 -2 16 -16','#2FA89A',6)+lin('M-18 -10q-15 0 -13 10t14 6','#1F7F75',4)+ell(0,-21,9,3,'#1F7F75')+cir(0,-26,3.5,GOLD)
act('the','L\'heure du thé','Panda qui sert le thé','versé doucement, sans rien renverser','closed','smile',r=(166,130),l=(62,180),shift=-34,held=A(theiere,'rot',4,0,22,(0,0)),head=('rot',4,-2,5),P_=box(178,190,58,7,3,WOOD)+box(184,197,6,19,2,'#8A5A3C')+box(224,197,6,19,2,'#8A5A3C')+A(lin('M205 128V176','#D9A441',3.5),'op',4,-1,1.2)+pth('M190 172h30q0 18 -15 18t-15 -18z','#fff',sk(STEEL,2.5))+ell(205,172,15,4,'#D9A441',sk(STEEL,2))+''.join(at(x,164,A(lin('M0 0q-5 -6 0 -12t0 -10','prop',3),'drift',2.6,0,-22,d=d)) for x,d in((197,0),(213,1.3))))
act('cerf-volant','Cerf-volant','Panda qui fait voler un cerf-volant','le vent est parfait','open','grin',r=(178,142),l=(62,180),shift=-36,pose={'eyes':'translate(7px,-6px)','head':'rotate(4deg)'},mr=('rot',2.4,-5,6),P_=lin('M142 142Q176 128 198 52','#8794C2',1.8)+A(pth('M200 -8L224 22L200 60L176 22Z','accent',sk('#fff',2)+' stroke-linejoin="round"')+pth('M200 -8L224 22H176Z',GOLD)+lin('M200 -8V60M176 22H224','#fff',2)+A(lin('M200 60q10 10 0 20t0 20','prop',3)+''.join(pth(f'M200 {y}l-7 -4v8zM200 {y}l7 -4v8z',c) for y,c in((74,'accent'),(90,GOLD),(102,GREEN))),'rot',1.2,-12,12,(200,60)),'rot',2.4,-6,7,(198,60)))
act('calligraphie','Peinture à l\'encre','Panda qui peint à l\'encre','un bambou, en quelques traits','open','side',r=(182,128),l=(62,180),shift=-36,pose={'eyes':'translate(7px,-2px)'},held=lin('M-10 18L8 -10',WOOD,5)+pth('M4 -8l8 4l6 -16z',NAVY),mr=('rot',1.2,-7,8),P_=box(154,14,82,7,3,WOOD)+box(160,20,70,92,1,'#FFF8E6',sk('#E3D3AE',2))+box(154,110,82,7,3,WOOD)+A(lin('M186 104V76M187 72V50M188 46V30',NAVY,6,DASH),'dash2',5,100,0)+A(pth('M188 48q16 -12 30 -4q-12 10 -30 4zM186 74q-14 -10 -22 0q8 8 22 0zM188 74q18 -4 26 8q-16 4 -26 -8z','#46527A'),'pop',5,o=(188,62))+box(216,94,9,11,1.5,RED))
lampion=lambda c:pth('M-10 -14h20v4h-20z',NAVY)+ell(0,2,17,14,c,sk('#fff',1.5))+lin('M-7 -10q-5 12 0 24M7 -10q5 12 0 24M0 -11V15','#fff',1.5,'opacity=".6"')+box(-8,14,16,4,1,NAVY)+lin('M0 18v9',GOLD,2.5)
act('lanternes','Fête des lanternes','Panda et ses lanternes','elles montent dans la nuit','star','smile',r=(184,146),l=(60,178),pose={'eyes':'translateY(-3px)'},held=lin('M0 0V12','#8794C2',2.5)+at(0,28,A(lampion('#FF8A4C'),'rot',2.4,-7,7,(0,-16))),mr=('rot',2.4,-5,5),head=('rot',3.6,-4,4),back=cir(120,104,112,'#26305A')+''.join(at(x,y,A(lampion(c),'drift',5,q,-70,d=d),k) for x,y,c,q,d,k in((46,120,'#FF8A4C',8,0,.8),(190,90,'#FFC93D',-8,1.3,.7),(74,60,'#FF6B5E',6,2.6,.6),(164,50,'#FF8A4C',6,3.8,.55))))
act('sieste','Sieste','Panda en pleine sieste','affalé sur le côté, sans remords','closed','o',r=(158,184),l=(82,184),css='\n@ .rbt-a-hop{transform-origin:120px 150px;transform:translate(8px,6px) rotate(-84deg)}\n@ .rbt-shadow{transform:scaleX(1.7)}',torso=('sc',3.6,1,1.04),mouth=('sc',3.6,.7,1.5),head=('rot',3.6,-2,2),back=lin('M4 219H236','#8BC34A',5),P_=''.join(at(46+i*6,72,A(lin('M-7 -8H7L-7 8H7','prop',4.5),'drift',3.6,22,-52,d=i*1.2),1) for i in range(3)))

# --- Présentation ----------------------------------------------------------------
KF.update({'ouvre':'0%,6%{transform:translateX(var(--a))}38%,94%{transform:none}to{transform:translateX(var(--a))}',
'grimpe':'0%,18%{transform:translate(-46px,-8px) scale(.86)}25%{transform:translate(-23px,-34px) scale(.86)}32%,46%{transform:translate(0,-20px) scale(.86)}53%{transform:translate(23px,-38px) scale(.86)}60%,92%{transform:translate(46px,-32px) scale(.86)}to{transform:translate(-46px,-8px) scale(.86)}',
'domino':'0%,16%,96%,to{transform:none}28%,88%{transform:rotate(var(--b))}',
'coupe':'0%,42%,97%,to{transform:none}58%,92%{transform:rotate(var(--b))}'})
UNIT.update({'ouvre':'px','domino':'deg','coupe':'deg'})
# Zone de texte vide, à remplir : document.querySelectorAll('.companion-texte')
def TX(x,y,z,l,c=NAVY): return f'<text class="companion-texte" data-l="{l}" data-z="{z}" x="{x}" y="{y}" dominant-baseline="central" font-family="system-ui,sans-serif" font-weight="800" font-size="{z}" text-anchor="middle" fill="{c}"></text>'
POINTE2=dict(r=(184,140),l=(62,180),shift=-36,mr=('rot',2.4,6,-8),pose={'eyes':'translate(7px,-3px)'})
tableau=lambda g,h=88:box(156,18,80,h,6,'#fff',sk('#8794C2',3))+g
def pan_rideau(x): return box(x,-16,124,236,0,'#C93F4A')+''.join(box(x+12+i*24,-16,9,236,0,'#A82F3B') for i in range(5))
act('bienvenue','Bienvenue','Robot qui ouvre le spectacle','le rideau s\'écarte','happy','grin',r=(190,140),l=(50,140),mr=('rot',1.8,-14,8),ml=('rot',1.8,14,-8),head=('rot',2.4,-4,4),P_=clip(A(pan_rideau(-98),'ouvre',5,94)+A(pan_rideau(214),'ouvre',5,-94)+box(-4,-16,248,15,0,'#A82F3B')+lin('M0 1q15 14 30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0',GOLD,4)))
act('sommaire','Sommaire','Robot qui présente le sommaire','les points s\'affichent un à un','open','smile',**POINTE2,P_=tableau(''.join(A(cir(170,34+i*19,7,c)+T(170,38.5+i*19,str(i+1),'#fff',11)+lin(f'M184 {34+i*19}h{w}','#8794C2',5),'pop',5,o=(170,34+i*19),d=(5-i*.35) if i else 0) for i,(c,w) in enumerate((('accent',42),('prop-f',32),(GREEN,40),(GOLD,26))))))
act('conference','Conférence','Robot à la tribune','au pupitre, micro ouvert','open','voice',css=VOICE,r=(180,146),l=(60,146),look=('look',4,-7,7),mr=('rot',2,-12,12),ml=('rot',2.6,12,-10),head=('rot',4,-4,4),P_=pth('M78 168h84l-9 50H87z','#A9713F',sk('#7D4F29',2.5)+' stroke-linejoin="round"')+box(72,160,96,12,4,'#C08A55',sk('#7D4F29',2.5))+at(120,196,STAR,1.1)+lin('M136 160q4 -14 -4 -22','#46527A',3.5)+cir(131,136,5.5,NAVY,sk('#8794C2',2)))
act('projecteurs','Sous les projecteurs','Robot sous les projecteurs','la scène est à lui','star','grin',r=(188,130),l=(52,130),head=('rot',2,-5,5),mr=('rot',2,-8,8),ml=('rot',2,8,-8),hop=('my',1,0,-4),back=A(pth('M14 -10L70 214H150z',GOLD,'opacity=".4"'),'rot',3,-5,7,(14,-10))+A(pth('M226 -10L90 214H170z','#8FD8F0','opacity=".4"'),'rot',3,5,-7,(226,-10))+ell(120,216,78,9,GOLD,'opacity=".45"')+box(2,-14,26,14,4,NAVY)+box(212,-14,26,14,4,NAVY))
act('compte-a-rebours','Compte à rebours','Robot qui lance le compte à rebours','trois, deux, un…','open','grin',r=HR,l=HL,hop=('my',1,0,-3),P_=cir(120,182,29,'screen',sk('#46527A',5))+A('<circle class="rbt-l rbt-l-accent" stroke-width="5" cx="120" cy="182" r="29" pathLength="100" stroke-dasharray="100 100" transform="rotate(-90 120 182)"/>','dash',3,100,0)+''.join(A(T(120,195,n,'#fff',36),'tiers',3,d=d,e='linear') for n,d in(('3',0),('2',2),('1',1))))
act('pancarte','Pancarte','Robot qui tient une pancarte','vide : écris-y ce que tu veux','open','smile',r=(166,178),l=(74,178),head=('rot',3,-4,4),P_=A(box(62,152,116,54,7,'#fff',sk('#FF6B5E',4))+TX(120,179.5,30,102),'rot',3,-1.5,1.5,(120,180)))
act('grand-panneau','Grand panneau','Robot à côté d\'un grand panneau','vide lui aussi, pour un chiffre ou un mot','happy','smile',**POINTE2,P_=lin('M197 108V214','#8794C2',7)+box(178,211,38,7,3,'#8794C2')+box(152,14,86,96,9,'#fff',sk('#7F8FD0',4))+TX(195,62.5,32,76))
doigt=lambda x,y,w,h:box(x,y,w,h,5,'shell','stroke="#EE9328" stroke-width="2"')
act('montrer-gauche','Montrer à gauche','Robot qui montre la gauche','regardez par ici','open','smile',l=(56,148),r=(178,180),heldl=doigt(-26,-5,20,10),pose={'eyes':'translateX(-9px)','torso':'translateX(7px)'},ml=('mx',1.2,3,-5),head=('rot',2.4,0,-4),P_=''.join(A(lin(f'M{x} 141l-7 8l7 8','accent',5),'op',1.2,.15,1,d=d) for x,d in((23,0),(14,1.05))))
act('montrer-haut','Montrer en haut','Robot qui montre le haut','levez les yeux','open','grin',r=(188,122),l=(62,180),held=doigt(-5,-28,10,22),pose={'eyes':'translate(4px,-7px)'},mr=('my',1.2,3,-4),head=('rot',2.4,-2,4),P_=''.join(A(lin(f'M180 {y}l8 -7l8 7','accent',5),'op',1.2,.15,1,d=d) for y,d in((82,0),(72,1.05))))
act('montrer-bas','Montrer en bas','Robot qui montre le bas','c\'est juste en dessous','open','smile',r=(190,164),l=(62,180),held=doigt(-5,6,10,22),pose={'eyes':'translate(5px,7px)'},mr=('my',1.2,-3,4),head=('rot',2.4,0,5),P_=''.join(A(lin(f'M182 {y}l8 7l8 -7','accent',5),'op',1.2,.15,1,d=d) for y,d in((202,0),(212,1.05))))
act('question','Des questions ?','Robot qui attend vos questions','grand point d\'interrogation','open','o',r=(184,132),l=(62,180),shift=-30,mr=('rot',1.6,-12,8),head=('rot',2.4,-7,7),pose={'eyes':'translateX(4px)'},P_=A(lin('M181 52a19 19 0 1 1 27 17q-8 4 -8 15','accent',11)+cir(200,104,7.5,'accent'),'rot',1.6,-7,7,(200,104)))
act('sondage','Sondage','Robot qui fait un sondage','les votes montent en direct','open','grin',r=HR,l=HL,pose=LOOKDOWN,head=('rot',3,-3,4),P_=box(74,152,92,56,7,'#fff',sk('#8794C2',3))+''.join(cir(86,165+i*15,4.5,c)+box(95,161+i*15,62,8,4,'#E4E9F7')+A(box(95,161+i*15,w,8,4,c),'sx',4,.04,1,(95,165+i*15),d=i*.15) for i,(c,w) in enumerate((('accent',56),('prop-f',36),(GREEN,22)))))
act('citation','Citation','Robot qui cite quelqu\'un','entre deux guillemets','closed','voice',css=VOICE,r=(134,168),l=(56,154),ml=('rot',2.4,-10,12),head=('rot',2.8,-5,5),P_=A(lin('M34 30L16 50L34 70M56 30L38 50L56 70','accent',9),'my',2.8,0,-5)+A(lin('M192 146L210 166L192 186M212 146L230 166L212 186','accent',9),'my',2.8,-5,0))
act('annoncer','Annonce','Robot au mégaphone','oyez, oyez !','open','none',r=(158,130),l=(58,168),shift=-34,held=lin('M-2 4v14','#8794C2',6)+pth('M-22 -12L30 -34V26L-22 4Z','accent',sk('#D9483C',2.5)+' stroke-linejoin="round"')+ell(30,-4,8,30,'#FFB1A8',sk('#D9483C',2.5))+box(-28,-13,9,18,3,'#fff',sk('#D9483C',2)),mr=('rot',.4,-3,3),torso=('sc',.8,1,1.03),P_=''.join(A(lin(f'M{182+i*14} {104-i*9}q{8+i*2} {22+i*9} 0 {44+i*18}','accent',5),'op',.9,.1,1,d=.9-i*.2) for i in range(3)))
note=lambda c,x,y,a:f'<g transform="translate({x} {y}) rotate({a})">'+box(-16,-16,32,32,2,c)+lin('M-9 -5h18M-9 3h13',NAVY,2.5,'opacity=".55"')+cir(0,-15,3.5,'accent')+'</g>'
act('post-it','À retenir','Robot qui colle des notes','les idées importantes au mur','open','smile',**POINTE2,P_=note('#FFE27A',176,40,-5)+note('#BFE9D3',216,42,4)+note('#CFE0FB',178,84,3)+A(note('#FFC4BC',216,86,-6),'pop',3.6,o=(216,86)))
act('demo','Démonstration','Robot qui lance une démo','place à la démo','wink','grin',**POINTE2,P_=mur(at(197,64,A(cir(0,0,20,'accent')+pth('M-6 -10L12 0L-6 10Z','#fff',sk('#fff',3)+' stroke-linejoin="round"'),'sc',1.2,.92,1.08)),84)+A(cir(197,64,24,'none',sk('#FF6B5E',2.5)),'ring',1.8,o=(197,64))+lin('M197 106v14M182 122h30','#8794C2',5))
act('pause','Pause','Robot qui annonce la pause','on souffle dix minutes','half','smile',r=HR,l=HL,head=('rot',4,-5,5),P_=cir(120,182,28,'prop-f',sk('#fff',4))+box(109,169,8,26,3,'#fff')+box(123,169,8,26,3,'#fff')+''.join(at(x,146,A(lin('M0 0q-5 -6 0 -12t0 -10','prop',3.5),'drift',2.6,0,-20,d=d)) for x,d in((58,0),(182,1.3))))
act('merci','Merci','Robot qui dit merci','une banderole et des cœurs','happy','grin',r=(178,162),l=(62,162),head_=BLUSH,mr=('rot',2,-3,3),ml=('rot',2,-3,3),P_=A(pth('M46 160Q120 172 194 160V200Q120 212 46 200Z','accent',sk('#fff',3)+' stroke-linejoin="round"')+T(120,195,'Merci !','#fff',28),'rot',2,-2,2,(120,182))+up(HEARTP,2.8))
act('clap-de-fin','Clap de fin','Robot au clap de fin','et… coupez !','wink','smile',r=HR,l=HL,head=('rot',2.4,-4,4),P_=box(80,170,80,38,4,NAVY,sk('#8794C2',2.5))+T(120,197,'FIN','#fff',22)+A(box(80,157,80,12,2,NAVY,sk('#8794C2',2.5))+''.join(pth(f'M{x} 157h9l-7 12h-9z','#fff') for x in(92,112,132,150)),'throw',2.4,-24,0,o=(82,168)))
# Idées et chiffres
act('comparer','Comparer','Robot qui compare deux options','la balance hésite','open','side',r=(188,134),l=(52,134),look=('look',4,-7,7),head=('rot',4,-5,5),P_=lin('M120 210V152','#8794C2',6)+box(98,208,44,8,3,'#8794C2')+A(lin('M66 156H174','#8794C2',6)+cir(120,156,6,GOLD)+''.join(lin(f'M{x} 156l-17 28M{x} 156l17 28','#A9B5DA',2.2)+pth(f'M{x-22} 184h44q-4 13 -22 13t-22 -13z','prop-f') for x in(66,174))+cir(66,173,10,'accent')+box(165,165,18,18,3,GREEN),'rot',4,-7,7,(120,156)))
act('avant-apres','Avant / après','Robot qui montre avant et après','du désordre à l\'ordre','happy','grin',r=(188,152),l=(52,152),look=None,mr=('rot',2.4,4,-8),ml=('rot',2.4,-3,3),held=box(-23,-50,46,56,5,'#fff',sk('#27A677',3))+T(0,-37,'Après','#27A677',12)+''.join(box(-15,-29+i*10,30,6,2,GREEN) for i in range(3)),heldl=box(-23,-50,46,56,5,'#fff',sk('#8794C2',3))+T(0,-37,'Avant','#5B6A97',12)+''.join(box(-14+x,-28+i*10,24,6,2,'#A9B5DA',f'transform="rotate({a} 0 {-25+i*10})"') for i,(x,a) in enumerate(((-3,-14),(5,12),(-2,-9)))))
act('croissance','Croissance','Robot devant une belle hausse','la flèche grimpe','star','grin',r=(182,132),l=(60,168),shift=-38,hop=None,torso=('my',1,0,-4),mr=('rot',1,-10,8),P_=''.join(box(x,216-h,15,h,2.5,'#C9D3EE') for x,h in((156,26),(176,46),(196,68),(216,96)))+A(lin('M150 176L172 152L190 160L226 88',GREEN,8,DASH),'dash2',3.6,100,0)+A(lin('M208 92L229 82L233 105',GREEN,8),'pop',3.6,o=(226,90)))
act('baisse','Baisse','Robot devant une courbe qui chute','aïe, ça descend','open','zig',r=(166,124),l=(74,124),shift=-38,pose={'eyes':'translate(7px,3px)'},torso=('mx',.3,-.8,.8),P_=''.join(box(x,216-h,15,h,2.5,'#C9D3EE') for x,h in((156,96),(176,72),(196,48),(216,26)))+A(lin('M152 88L174 112L190 106L222 172',RED,8,DASH),'dash2',3.6,100,0)+A(lin('M203 172L227 182L232 157',RED,8),'pop',3.6,o=(226,176)))
act('escalier','Étape par étape','Robot qui monte les marches','une marche après l\'autre','happy','smile',css='\n@ .rbt-shadow{opacity:0}\n@ .rbt-a-hop{transform-box:view-box;transform-origin:120px 214px;animation:rbt-k-grimpe 4.5s ease-in-out infinite}\n@keyframes rbt-k-grimpe{'+KF['grimpe']+'}',r=(182,160),l=(58,160),mr=('rot',1.1,-14,14),ml=('rot',1.1,-14,14),back=box(40,208,58,12,2,'prop-f')+box(96,196,48,24,2,GREEN)+box(142,184,58,36,2,GOLD)+T(69,218,'1','#fff',11)+T(120,213,'2','#fff',13)+T(171,208,'3','#fff',15))
act('feuille-de-route','Feuille de route','Robot et sa feuille de route','le chemin et ses jalons','open','smile',r=(180,180),l=(60,180),pose=LOOKDOWN,look=('mx',4.6,-7,7),P_=box(50,152,140,56,6,'#EAF6EE',sk('#8794C2',3))+lin('M64 194Q82 160 100 180T138 178T176 164','#C9D3EE',8)+A(lin('M64 194Q82 160 100 180T138 178T176 164','accent',3.5,DASH),'dash2',4.6,100,0)+cir(64,194,5,NAVY)+''.join(A(f'<g transform="translate({x} {y}) scale(.36)">{pin}</g>','pop',4.6,o=(x,y),d=d) for x,y,d in((100,180,0),(138,178,4.3),(176,164,4))))
act('sommet','Au sommet','Robot au sommet','drapeau planté, vue imprenable','star','grin',r=(184,156),l=(58,132),css='\n@ .rbt-shadow{opacity:0}\n@ .rbt-a-hop{transform-box:view-box;transform-origin:120px 214px;transform:translateY(-22px) scale(.9)}',held=lin('M0 42V-62','#8A5A3C',5)+A(pth('M0 -62q12 -7 22 0t18 0v24q-9 6 -18 0t-22 0z','accent'),'sc',1.2,1,.9,(0,-50)),ml=('rot',1.2,10,-10),head=('rot',2.4,-4,4),P_=pth('M-6 226L58 200Q74 190 92 194H156Q172 190 186 202L246 226z','#8D9BC4')+pth('M58 200Q74 190 92 194H156Q172 190 186 202L166 208L150 201L132 210L112 202L94 211L78 203z','#fff')+at(28,96,nuage('#C3CFEE'),.8)+at(216,130,nuage('#C3CFEE'),.65))
act('strategie','Stratégie','Robot stratège','le plan de jeu se dessine','open','side',**POINTE2,P_=tableau(lin('M168 34l10 10M178 34l-10 10M206 76l10 10M216 76l-10 10','accent',4.5)+cir(214,40,7,'none',sk('#4E9AD4',4.5))+cir(173,84,7,'none',sk('#4E9AD4',4.5))+A(lin('M180 84Q202 84 196 62T214 54',NAVY,3.5,DASH),'dash2',4,100,0)+A(lin('M207 57l7 -4l4 7',NAVY,3.5),'pop',4,o=(214,54))))
eng=lambda x,y,a,b,n,c,v:at(x,y,A(pth(gear(0,0,a,b,n)+f'M{a*.4:.1f} 0a{a*.4:.1f} {a*.4:.1f} 0 1 0 -{a*.8:.1f} 0a{a*.4:.1f} {a*.4:.1f} 0 1 0 {a*.8:.1f} 0Z',c,'fill-rule="evenodd"'),'spin',4*n/8,0,360*v))
act('engrenages','Rouages','Robot qui fait tourner les rouages','tout s\'entraîne','happy','smile',r=(180,146),l=(62,180),shift=-38,mr=('rot',1,-12,12),torso=('rot',1,-2,3),P_=eng(186,166,28,36,12,'prop-f',1)+eng(210,110,18,25,8,'accent',-1)+eng(172,84,15,21,8,GOLD,1))
act('equipe','L\'équipe','Robot et son équipe','photo de groupe','happy','grin',r=(190,138),l=(50,138),mr=('rot',1.4,-8,8),ml=('rot',1.4,8,-8),head=('rot',2,-4,4),P_=''.join(at(x,y,A(at(0,0,mini,k),'my',t,0,-6)) for x,y,k,t in((30,184,1.5,.9),(210,184,1.5,1.1),(80,198,1.05,1),(160,198,1.05,.8)))+A(pth('M120 -14L128 14L156 22L128 30L120 58L112 30L84 22L112 14Z','#FFE27A','opacity=".9"'),'flash',3.6,o=(120,22)))
act('partenariat','Partenariat','Robot qui serre une main','marché conclu','happy','smile',r=(186,170),l=(62,180),shift=-36,mr=('rot',.6,-6,6),P_=at(204,168,A(at(0,0,mini,2.1),'my',1.2,0,-2))+A(lin('M174 178L154 172','shade',8)+cir(151,171,7.5,'shell',sk('var(--shade)',2)),'my',.6,-3,3)+up(STAR,2.4,((120,120,.7),(152,120,.6))))
act('pont','Faire le pont','Robot qui construit un pont','planche après planche','open','grin',r=(172,176),l=(68,176),css='\n@ .rbt-shadow{opacity:0}',hop=('my',.9,0,-2),pose=LOOKDOWN,held=box(-52,-4,64,9,2,'#C08A55',sk('#8A5A3C',2)),P_=clip(pth('M-6 214H44L36 230H-6zM196 214H246V230H204z','#7CB07A')+''.join(A(box(45+i*25,214,24,8,2,'#C08A55',sk('#8A5A3C',2)),'pop',4,o=(57+i*25,218),d=(4-i*.14) if i else 0) for i in range(6))))
act('iceberg','Iceberg','Robot et l\'iceberg','le plus gros est sous l\'eau','open','wow',r=(182,166),l=(62,176),shift=-42,pose={'eyes':'translate(7px,5px)'},mr=('rot',2.4,-5,6),P_=clip(A(pth('M196 92L206 48L216 62L226 92z','#fff',sk('#B4C1E6',2.5)+' stroke-linejoin="round"')+pth('M174 96H238L246 140L226 196L204 210L184 184L166 134z','#DCEBFA',sk('#B4C1E6',2.5)+' stroke-linejoin="round"')+lin('M200 104l-8 40l14 30M222 104l-4 36','#B4C1E6',2.5),'my',3.6,0,4)+box(146,94,100,140,0,'#4E9AD4','opacity=".45"')+A(lin('M136 94q9 -7 18 0t18 0t18 0t18 0t18 0t18 0t18 0','#4E9AD4',4),'mx',2.4,-8,8)))
act('labyrinthe','Labyrinthe','Robot face à un labyrinthe','la sortie finit par se montrer','open','side',r=(134,131),l=(110,176),shift=-38,pose={'eyes':'translate(7px,-3px)','head':'rotate(-4deg)'},look=('mx',4.6,-3,3),P_=tableau(lin('M175 27v14M189 27v14M203 41h14M175 41v14M175 55h14M203 41v14M189 55h14M161 69h14M189 55v14M217 55v14M203 69h14M175 69v14M189 69v14M203 69v14M217 69v14M203 83v14M161 41V97H231M231 83V27H161',NAVY,3)+A(lin('M156 34H168L168 48L168 62L182 62L182 76L182 90L196 90L196 76L196 62L210 62L210 48L224 48L224 62L224 76L224 90H236','accent',3.5,DASH),'dash2',4.6,100,0)))
act('dominos','Effet domino','Robot qui pousse un domino','un seul suffit','half','grin',r=(182,160),l=(62,180),shift=-46,mr=('throw',3.4,-12,8),pose={'eyes':'translateX(7px)'},held=doigt(6,-5,18,10),P_=''.join(A(box(x,172,9,44,2,c,sk('#fff',1.5)),'domino',3.4,0,46 if i<5 else 24,o=(x+9,216),d=3.4-i*.1-.05) for i,(x,c) in enumerate(zip(range(158,236,14),('accent',GOLD,GREEN,'prop-f','accent',GOLD))))+lin('M150 218H238','#8794C2',3))
act('inaugurer','Inauguration','Robot qui coupe le ruban','c\'est ouvert !','happy','grin',r=(146,170),l=(60,172),mr=('rot',3.6,-3,4),held=A(lin('M8 8L-20 -8','#C9D3EE',5)+cir(12,11,6,'none',sk('#4E9AD4',4)),'rot',.9,-8,12)+A(lin('M8 -8L-20 8','#C9D3EE',5)+cir(12,-11,6,'none',sk('#4E9AD4',4)),'rot',.9,8,-12),P_=lin('M14 158V216M226 158V216','#8794C2',7)+cir(14,156,6,GOLD)+cir(226,156,6,GOLD)+A(box(14,172,106,13,2,RED)+pth('M96 166l-13 -8v18zM96 166l13 -8v18z',RED)+cir(96,168,4.5,'#B93A30'),'coupe',3.6,0,34,(14,176))+A(box(120,172,106,13,2,RED),'coupe',3.6,0,-34,(226,176))+conf(3.6))

# --- Intelligence artificielle, suite -------------------------------------------
KF.update({'quart':'0%,24%{opacity:1}25%,99%{opacity:0}to{opacity:1}','eteint':'0%,40%,to{opacity:1}50%,90%{opacity:0}',
'fente':'0%{transform:translateY(-34px);opacity:0}18%{transform:translateY(-26px);opacity:1}40%{transform:translateY(-22px);opacity:1}70%,to{transform:translateY(34px);opacity:1}',
'bis':'0%,14%{transform:none}24%,38%{transform:scaleX(.55)}48%,60%{transform:scaleX(.3)}70%,94%{transform:scaleX(.16)}to{transform:none}',
'passe':'0%{transform:translateX(var(--a));opacity:0}15%,85%{opacity:1}to{transform:translateX(var(--b));opacity:0}',
'rebond':'0%,to{transform:translate(34px,-30px);opacity:0}12%{opacity:1}42%{transform:none}80%{transform:translate(30px,34px) rotate(50deg);opacity:1}92%{transform:translate(34px,44px) rotate(60deg);opacity:0}'})
UNIT['passe']='px'
VIO='#9A6BE0'; SKY='#4E9AD4'
cerv=pth('M0 -15q-9 -6 -14 2q-9 2 -6 11q-4 8 4 12q5 8 16 4q11 4 16 -4q8 -4 4 -12q3 -9 -6 -11q-5 -8 -14 -2z','#F7B4C3',sk('#C9657E',2.5)+' stroke-linejoin="round"')+lin('M0 -14V13M-12 -6q6 0 5 6M12 -6q-6 0 -5 6M-13 6q5 -2 8 2M13 6q-5 -2 -8 2','#C9657E',2.2)
pan=lambda g,c='#8794C2',f='#fff':box(58,150,124,58,8,f,sk(c,3))+g
croix=lambda x,y,k=1:at(x,y,cir(0,0,13,RED)+lin('M-5 -5L5 5M5 -5L-5 5','#fff',4),k)
ok=lambda x,y,k=1:at(x,y,cir(0,0,13,GREEN)+lin('M-6 0l4.5 5l8 -9','#fff',4),k)
act('entrainer-modele','Entraîner un modèle','Robot qui entraîne un modèle','allez, encore une époque !','open','open',r=(184,146),l=(62,172),shift=-38,mr=('rot',.7,-12,8),head=('rot',1.4,-3,5),P_=ell(200,215,26,5,'#8794C2','opacity=".35"')+A(at(200,176,lin('M-19 0L-25 -34M19 0L25 -34','#C9657E',5)+lin('M-10 18v16M10 18v16','#C9657E',5)+at(0,0,cerv,1.35)+lin('M-20 -14Q0 -22 20 -14','accent',5)),'my',1.4,3,-1)+A(at(200,140,lin('M-34 0H34',STEEL,5)+box(-38,-14,9,28,3,NAVY)+box(29,-14,9,28,3,NAVY)),'my',1.4,6,-8))
act('agent-ia','Agent autonome','Robot agent autonome','réfléchir, agir, observer, recommencer','open','smile',**POINTE2,P_=cir(197,64,30,'none',sk('#C9D3EE',5))+A(cir(197,34,5,'accent')+pth('M197 27l10 7l-10 7z','accent'),'spin',3.6,0,360,o=(197,64),e='linear')+at(197,34,cir(0,0,14,VIO,sk('#fff',2.5))+lin('M-5 -2a5 5 0 1 1 7 5q-2 1 -2 3M0 9v.1','#fff',2.8))+at(223,79,cir(0,0,14,GOLD,sk('#fff',2.5))+pth('M2 -9l-8 11h6l-2 8l8 -11h-6z','#fff'))+at(171,79,cir(0,0,14,GREEN,sk('#fff',2.5))+ell(0,0,8.5,5.5,'#fff')+cir(0,0,3,NAVY)))
act('multi-agents','Équipe d\'agents','Robot qui coordonne des agents','chacun sa mission','open','grin',r=(180,146),l=(62,180),shift=-40,mr=('rot',1.6,-14,12),look=('my',3.6,-5,5),P_=''.join(lin(f'M146 {130+i*8}Q170 {y} 192 {y}','#C9D3EE',3.5)+A(lin(f'M146 {130+i*8}Q170 {y} 192 {y}',VIO,3.5,DASH),'dash2',3.6,100,0,d=(3.6-i*.35) if i else 0)+A(at(212,y,mini,1.15),'my',1.2,0,-3,d=i*.4) for i,y in enumerate((52,118,184))))
def _tuile(x,y,c,g,d): return box(x,y,34,34,6,'#EEF2FC')+A(box(x,y,34,34,6,c),'quart',4,d=d,e='linear')+at(x+17,y+17,g)
act('appel-outils','Appeler un outil','Robot qui appelle un outil','le bon outil au bon moment','open','smile',**POINTE2,P_=tableau(_tuile(160,25,GOLD,cir(-2,-2,7,'none',sk(NAVY,3.2))+lin('M4 4l6 6',NAVY,4),0)+_tuile(198,25,GREEN,box(-10,-8,20,18,3,'#fff',sk(NAVY,2.8))+lin('M-10 -2H10M-5 -11v5M5 -11v5',NAVY,2.8),3)+_tuile(198,63,'#FF9A8F',box(-11,-8,22,16,3,'#fff',sk(NAVY,2.8))+lin('M-10 -6L0 2L10 -6',NAVY,2.8),2)+_tuile(160,63,'#8FD8F0',lin('M-7 -7h6M-4 -10v6M4 -7h6M-9 4l6 6M-3 4l-6 6M4 5h6M4 9h6',NAVY,2.6),1),88))
act('rag','Recherche augmentée (RAG)','Robot qui répond avec ses sources','il vérifie dans ses documents avant de répondre','open','voice',css=VOICE,**POINTE2,P_=box(154,14,84,48,4,WOOD)+box(158,18,76,40,2,'#6E452C')+''.join(box(161+i*10,24+h,8,34-h,1.5,c) for i,(c,h) in enumerate((('accent',0),(GREEN,5),(GOLD,2),(SKY,7),(GREEN,4),('accent',6),(VIO,1))) if i!=3)+A(box(191,24,8,34,1.5,SKY)+lin('M193.5 30h3','#fff',2),'dy',3.6,0,-12)+A(pth('M160 74h70a7 7 0 0 1 7 7v26a7 7 0 0 1 -7 7h-58l-14 10l2 -10a7 7 0 0 1 -7 -7v-26a7 7 0 0 1 7 -7z','#fff',sk(SKY,3))+lin('M164 86h62M164 95h40',STEEL,3.5)+box(208,92,20,13,3,SKY)+T(218,102.5,'[1]','#fff',10),'pop',3.6,o=(160,114)))
act('tokens','Découper en tokens','Robot qui découpe une phrase en tokens','la phrase devient des petits morceaux','open','side',r=HR,l=HL,pose=LOOKDOWN,look=('mx',3.6,-7,7),P_=box(46,160,148,40,9,'#fff',sk(VIO,3))+''.join(A(box(x,168,w,24,5,c)+T(x+w/2,184.5,t,'#fff',12),'pop',3.6,o=(x+w/2,180),d=(3.6-i*.2) if i else 0) for i,(x,w,c,t) in enumerate(((52,30,'accent','Bon'),(85,33,SKY,'jour'),(121,20,GREEN,'le'),(144,44,VIO,'monde')))))
def _ligne(y,w,c): return lin(f'M8 {y}h{w}',c,5)
act('fenetre-contexte','Fenêtre de contexte','Robot dont la fenêtre de contexte défile','les vieux messages sortent du cadre','open','o',**POINTE2,P_=box(156,30,80,72,7,'screen',sk('#8794C2',3))+'<svg x="158" y="32" width="76" height="68" viewBox="0 0 76 68">'+A(''.join(_ligne(8+i*13,w,c) for i,(w,c) in enumerate([(50,'accent'),(34,'glow'),(56,GOLD),(28,GREEN),(46,VIO)]*3)),'scroll',4.5,0,-65,e='linear')+'</svg>'+''.join(at(x,24,A(lin(f'M0 0h{w}',c,4),'drift',2.4,8*s,-22,d=d)) for x,w,c,s,d in((166,18,'accent',-1,0),(190,14,GOLD,1,.8),(210,16,VIO,1,1.6))))
act('embeddings','Vecteurs','Robot qui range les mots par ressemblance','les idées proches se regroupent','open','smile',**POINTE2,P_=tableau(lin('M164 98V26M164 98H230',STEEL,2.5)+''.join(cir(x,y,4,c) for c,l in ((SKY,((176,40),(186,34),(184,46))),('accent',((214,42),(222,50),(211,54))),(GREEN,((184,82),(196,88),(178,90)))) for x,y in l)+A(lin('M200 64L212 52M200 64L195 86M200 64L185 45',STEEL,2),'op',2.4,.1,1)+A(cir(200,64,5.5,GOLD,sk(NAVY,2)),'sc',1.2,1,1.25,(200,64))))
act('temperature-ia','Température du modèle','Robot qui règle la température du modèle','de sage à très créatif','star','grin',r=(182,150),l=(62,180),shift=-38,mr=('rot',2,-10,8),head=('rot',2,-5,6),P_=box(192,34,22,138,11,'#fff',sk('#8794C2',3.5))+cir(203,184,21,'#fff',sk('#8794C2',3.5))+cir(203,184,14,'accent')+A(box(197,48,12,132,6,'accent'),'fill',4,o=(203,178))+''.join(lin(f'M220 {y}h9','#8794C2',3) for y in(58,84,110,136))+at(172,48,A(at(0,14,flame(0,0,.6)),'sc',.9,.85,1.1))+at(172,196,A(lin('M0 -9V9M-8 -4.5L8 4.5M-8 4.5L8 -4.5',SKY,3),'spin',5,0,360)))
act('attention','Mécanisme d\'attention','Robot et le mécanisme d\'attention','chaque mot regarde les autres','open','smile',r=HR,l=HL,pose=LOOKDOWN,look=('mx',3.6,7,-7),P_=box(44,142,152,66,9,'#fff',sk(VIO,3))+''.join(T(x,199,t,NAVY,13) for x,t in((66,'Chat'),(104,'dort'),(140,'car'),(172,'il')))+lin('M172 184Q156 168 140 184M172 184Q138 158 104 184','#D9C9F7',2.5)+A(lin('M172 184Q119 128 66 184',VIO,4.5,DASH),'dash2',3.6,100,0)+A(cir(66,184,4.5,VIO),'pop',3.6,o=(66,184))+cir(172,184,4.5,'accent'))
act('ajustement-fin','Ajustement fin','Robot qui ajuste finement un modèle','un poil plus à gauche…','half','side',r=(150,176),l=(90,176),mr=('my',1.8,-5,6),ml=('my',2.6,5,-4),P_=box(56,162,128,46,8,NAVY,sk('#8794C2',3))+''.join(lin(f'M{x} 170v30','#5B6A97',4)+A(box(x-8,181,16,8,3,c),'my',t,a,b) for x,c,t,a,b in((72,'accent',2.6,8,-8),(96,GOLD,1.8,-7,5),(120,GREEN,3.2,7,-7),(144,VIO,1.8,-6,7),(168,SKY,2.2,8,-5))))
pomme=pth('M0 -12q-6 -6 -14 -2q-9 5 -6 18q4 15 13 15q4 0 7 -2q3 2 7 2q9 0 13 -15q3 -13 -6 -18q-8 -4 -14 2z','accent',sk('#B93A30',2.5))+lin('M0 -12q0 -8 5 -12','#6E452C',3.5)+pth('M4 -18q8 -9 15 -3q-7 8 -15 3z',GREEN)
act('vision-ia','Vision par ordinateur','Robot qui reconnaît une pomme','pomme, sûr à 98 %','open','smile',**POINTE2,P_=at(196,82,pomme,1.25)+A(lin('M160 60V46H174M218 46H232V60M232 100V114H218M174 114H160V100',GREEN,5),'sc',1.6,1,1.06,(196,80))+A(box(158,20,78,19,4,GREEN)+T(197,34,'pomme 98 %','#fff',11.5),'pop',3.6,o=(160,38)))
act('commande-vocale','Reconnaissance vocale','Robot qui transcrit la voix','la voix devient du texte','open','voice',css=VOICE,**POINTE2,P_=tableau(''.join(A(box(163+i*9,42-h/2,5,h,2.5,VIO),'eq',.6+i%3*.2,.25,1,(165+i*9,42),d=i*.13) for i,h in enumerate((14,26,34,20,30,36,24,12)))+''.join(A(lin(f'M166 {72+i*11}h{w}',NAVY,4),'sx',3.6,.03,1,(166,72+i*11),d=-i*.25) for i,w in enumerate((58,44,52)))))
def _img(x,y,g): return box(x,y,34,28,3,'#E6EFFB',sk(STEEL,2))+at(x+17,y+14,g)
act('etiqueter','Étiqueter les données','Robot qui étiquette des images','une par une, avec patience','half','flat',**POINTE2,held=at(4,-12,pth('M-9 -8H6l8 8l-8 8H-9z',GOLD,sk('#C98A1B',2))+cir(6,0,2,'#fff')),P_=tableau(''.join(_img(x,y,g)+A(box(x+3,y+27,28,9,2.5,c),'pop',3.6,o=(x+17,y+31),d=(3.6-i*.3) if i else 0) for i,(x,y,g,c) in enumerate(((160,25,at(0,0,pomme,.6),'accent'),(198,25,at(0,2,CLOUD,.8),SKY),(160,65,at(0,1,leaf(GREEN),1.1),GREEN),(198,65,at(0,0,STAR,.9),GOLD))))))
act('compresser-modele','Compresser un modèle','Robot qui compresse un modèle','presque aussi malin, deux fois plus petit','open','zig',r=(184,140),l=(62,180),shift=-38,mr=('rot',1.8,-10,14),torso=('my',1.8,0,3),P_=box(166,206,70,10,3,'#5B6A97')+A(at(201,180,cerv,1.25),'eq',1.8,1,.5,(201,206))+lin('M172 206V92M230 206V92','#8794C2',5)+A(box(195,62,12,84,2,STEEL)+box(174,144,54,12,3,'accent'),'my',1.8,-2,26)+box(164,84,74,11,3,'#5B6A97'))
act('garde-fous','Garde-fous','Robot protégé par des garde-fous','ça, ça ne passera pas','angry','smile',r=(178,150),l=(62,172),shift=-40,held=at(6,-6,box(-4,-22,14,44,7,GREEN)),P_=lin('M168 216V134M192 216V134','#8794C2',5)+box(160,138,40,16,3,'#fff',sk(RED,2.5))+box(160,170,40,16,3,'#fff',sk(RED,2.5))+''.join(pth(f'M{x} {y}h8l-7 13h-8z',RED) for y in(139.5,171.5) for x in(170,187))+A(at(204,112,cir(0,0,14,RED)+lin('M0 -6v7M0 7v.1','#fff',4)),'rebond',2.2,o=(204,112)))
act('injection-prompt','Injection de prompt','Robot qui repère une consigne cachée','bien essayé','angry','side',**POINTE2,P_=tableau(lin('M166 32h56M166 43h44M166 86h50M166 97h36',STEEL,4)+A(box(163,53,66,22,4,RED)+T(196,68,'obéis-moi','#fff',11.5)+pth('M166 54q-5 -6 -1 -11q2 6 9 9zM226 54q5 -6 1 -11q-2 6 -9 9z',RED),'rot',.5,-2,2,(196,64)))+A(croix(226,106,.95),'pop',3,o=(226,106)))
act('humain-boucle','Validation humaine','Robot qui demande une validation humaine','il attend ton feu vert','puppy','smile',r=HR,l=HL,head=('rot',3,-5,5),P_=pan(T(120,166,'On y va ?',NAVY,13)+box(66,176,50,24,7,'#E4E9F7')+T(91,192.5,'Non','#5B6A97',12)+A(box(124,176,50,24,7,GREEN)+T(149,192.5,'Oui','#fff',12),'sc',1.4,1,.93,(149,188)),VIO)+at(158,196,A(pth('M0 0l3 17l4 -5l5 8l4 -2l-4 -8l6 -1z','#fff',sk(NAVY,2.2)+' stroke-linejoin="round"'),'my',1.4,5,-2)))
act('boite-noire','Boîte noire','Robot devant une boîte noire','ça marche, mais comment ?','open','side',r=(182,146),l=(62,180),shift=-38,pose={'eyes':'translate(7px,4px)'},head=('rot',3,2,9),mr=('rot',2.4,-8,8),P_=''.join(at(203,132,A(g,'drift',2.7,dx,-62,d=d)) for g,dx,d in((at(0,0,STAR,1.1),-20,0),(cir(0,0,8,GREEN),6,.9),(box(-7,-7,14,14,2,'accent'),24,1.8)))+pth('M168 150L182 134H238L228 150z','#46527A')+pth('M228 150L238 134V198L228 214z','#1E2943')+box(168,150,60,64,2,NAVY)+A(T(198,195,'?','#fff',36),'sc',1.4,.92,1.08,(198,184)))
def _radar(v,c,o): return pth('M'+'L'.join(f'{196+34*k*math.sin(i*2*math.pi/5):.1f} {65-34*k*math.cos(i*2*math.pi/5):.1f}' for i,k in enumerate(v))+'z',c,f'fill-opacity="{o}" stroke="{c}" stroke-width="2.5" stroke-linejoin="round"')
act('evaluer-modele','Évaluer un modèle','Robot qui compare deux modèles','fort ici, un peu moins là','open','smile',**POINTE2,P_=tableau(''.join(_radar((k,)*5,STEEL,0) for k in(1,.55))+A(_radar((.9,.5,.7,.95,.45),SKY,.35),'sc',3.6,.35,1,(196,65))+A(_radar((.55,.95,.85,.4,.8),'#FF6B5E',.35),'sc',3.6,1,.5,(196,65))))
ampoule=pth('M-9 6a14 14 0 1 1 18 0q-3 3 -3 7h-12q0 -4 -3 -7z',GOLD,sk('#EE9328',2.5))+box(-6,14,12,7,2,'#8794C2')
act('chaine-pensee','Chaîne de pensée','Robot qui raisonne étape par étape','une idée en amène une autre','closed','smile',r=(146,136),l=(62,180),shift=-34,mr=('rot',2,-4,4),head=('rot',4,2,7),pose={'eyes':'translate(3px,-3px)'},P_=lin('M168 122L184 96L202 74L208 50',STEEL,3.5,'stroke-dasharray="1 7"')+''.join(A(cir(x,y,r,c,sk('#fff',2.5))+T(x,y+4.5,t,'#fff',12.5),'pop',4.2,o=(x,y),d=(4.2-i*.35) if i else 0) for i,(x,y,r,c,t) in enumerate(((168,122,10,SKY,'1'),(184,96,11.5,VIO,'2'),(203,73,13,GREEN,'3'))))+A(at(210,26,ampoule,1.2)+lin('M184 22h-7M187 6l-5 -5M232 6l3 -4',GOLD,3.5),'pop',4.2,o=(210,30),d=3.15))
act('memoire-agent','Mémoire à long terme','Robot qui range un souvenir','c\'est noté, pour de bon','happy','smile',r=(182,170),l=(58,170),head=('rot',2.7,-2,2),torso=('sc',1.35,1,1.02),back=''.join(A(box(x,22,34,28,4,c,sk('#fff',2.5))+lin(f'M{x+8} 32h18M{x+8} 41h11','#fff',3),'fente',2.7,d=d) for x,c,d in((88,VIO,0),(118,SKY,1.35))),P_='')
act('surapprentissage','Surapprentissage','Robot dont le modèle apprend tout par cœur','la courbe passe par tous les points, même les faux','half','flat',**POINTE2,P_=tableau(lin('M164 98V26M164 98H230',STEEL,2.5)+lin('M170 88Q196 70 226 36',GREEN,3,'stroke-dasharray="6 6"')+A(lin('M172 90C176 60 180 62 184 80S194 94 197 56S204 44 208 66S218 72 226 34',RED,3.5,DASH),'dash2',4,100,0)+''.join(cir(x,y,4,NAVY) for x,y in((172,90),(184,80),(197,56),(208,66),(226,34)))))
act('ia-locale','IA locale','Robot et son IA locale','elle tourne à la maison, sans nuage','happy','smile',r=(182,152),l=(62,176),shift=-38,mr=('rot',2.4,-6,8),P_=at(203,48,nuage('#C3CFEE'),1.05)+lin('M180 66L228 28',RED,6)+pth('M170 146V212H236V146L203 116z','#FFF3DC',sk('#8A5A3C',3)+' stroke-linejoin="round"')+lin('M162 152L203 114L244 152','accent',8)+A(at(203,172,cerv,1.1),'sc',1.4,.94,1.06,(203,172))+A(lin('M186 201h34',GREEN,4),'op',1,.25,1))
act('vibe-coding','Coder au feeling','Robot qui laisse l\'IA coder','casque sur les oreilles, le code s\'écrit tout seul','closed','smile',r=(180,176),l=(60,176),shift=-36,head=('rot',1.2,-6,6),torso=('rot',1.2,3,-3),pose={'noant':1},head_=lin('M58 92Q56 38 120 38T182 92',NAVY,8)+box(46,76,20,36,9,'accent')+box(174,76,20,36,9,'accent'),P_=mur(''.join(A(lin(f'M{x} {40+i*11}h{w}',c,4),'sx',3.6,.03,1,(x,40+i*11),d=-i*.2) for i,(x,w,c) in enumerate(((166,40,'accent'),(174,48,'glow'),(174,34,GOLD),(182,40,'glow'),(166,24,'accent')))))+at(196,128,A(NT,'drift',2.4,10,-20)))
# --- Code, suite --------------------------------------------------------------
env=box(-19,-13,38,27,4,'#fff',sk(SKY,3))+lin('M-17 -10L0 4L17 -10',SKY,3)
act('webhook','Webhook','Robot qui reçoit un webhook','ça mord !','open','grin',r=(184,138),l=(62,176),shift=-38,mr=('rot',1.8,-12,8),pose={'eyes':'translate(7px,-2px)'},P_=A(lin('M204 -60V72a11 11 0 0 1 -21 4','#8794C2',5)+pth('M183 66l-6 12h10z','#8794C2')+A(at(190,96,env,1.15),'rot',1.2,-7,7,(186,78)),'dy',3.6,-90,8))
act('websocket','WebSocket','Robot en liaison continue','ça circule dans les deux sens','happy','voice',css=VOICE,r=(178,166),l=(62,180),shift=-42,mr=('rot',1.6,-4,4),P_=rack(214,146,5,40)+box(142,150,54,32,8,'#E4E9F7',sk('#8794C2',2.5))+''.join(A(cir(169,159,4.5,'accent'),'passe',1.5,-20,20,d=d,e='linear')+A(cir(169,173,4.5,GREEN),'passe',1.5,20,-20,d=d+.3,e='linear') for d in(0,.75)))
eclair=pth('M4 -18l-15 21h11l-4 16l15 -21h-11z',GOLD,sk('#EE9328',2)+' stroke-linejoin="round"')
act('cache','Mise en cache','Robot qui met en cache','déjà prêt, servi tout de suite','wink','grin',r=(184,150),l=(62,180),shift=-38,mr=('rot',.9,-10,10),P_=A(at(183,116,feuille(SKY)),'my',.9,14,-8)+box(166,156,70,58,6,'#5B6A97',sk(NAVY,2.5))+box(162,152,78,11,4,'#8794C2')+at(201,189,eclair)+A(lin('M172 138V124M230 138V124M172 112V104M230 112V104',GOLD,4),'op',.9,.1,1))
def TL(x,y,t,c,z=12): return T(x,y,t,c,z).replace('text-anchor="middle"','text-anchor="start"')
act('json','JSON','Robot qui lit du JSON','des clés, des valeurs, des accolades','open','smile',r=HR,l=HL,pose=LOOKDOWN,look=('mx',3.2,-6,6),P_=pan(TL(66,165,'{',GOLD,15)+A(TL(76,178,'nom:','#8FD8F0')+TL(111,178,'"Pixel"','#9BE3C0'),'sx',3.6,.03,1,(76,178))+A(TL(76,193,'actif:','#8FD8F0')+TL(114,193,'true','#FFB1A8'),'sx',3.6,.03,1,(76,193),d=-.3)+TL(66,204.5,'}',GOLD,15),'#8794C2',NAVY))
act('typage','Typage','Robot qui vérifie les types','chaque valeur dans sa case','open','side',**POINTE2,held=at(4,-14,pth('M0 -11L12 10H-12z',GREEN,sk('#fff',2)+' stroke-linejoin="round"')),P_=tableau(''.join(t for t in(cir(177,43,12,'none',sk(STEEL,2.5)+' stroke-dasharray="5 4"'),box(204,31,24,24,2,'none',sk(STEEL,2.5)+' stroke-dasharray="5 4"'),pth('M196 70L211 95H181z','none',sk(STEEL,2.5)+' stroke-dasharray="5 4"')))+A(cir(177,43,12.5,'accent',sk('#FF6B5E',3)),'pop',3.6,o=(177,43))+A(box(204,31,24,24,2,SKY,sk(SKY,3)),'pop',3.6,o=(216,43),d=3.3)+A(pth('M196 70L211 95H181z',GREEN,sk(GREEN,3)),'pop',3.6,o=(196,86),d=3)))
act('asynchrone','Asynchrone','Robot qui attend plusieurs tâches','tout avance en même temps','happy','smile',**POINTE2,P_=tableau(''.join(cir(168,34+i*19,4.5,c)+box(178,29+i*19,50,10,5,'#E4E9F7')+A(box(178,29+i*19,50,10,5,c),'sx',t,.12,1,(178,34+i*19),d=i*.6) for i,(c,t) in enumerate((('accent',2.1),(GOLD,3.4),(GREEN,1.5),(VIO,4.6))))))
act('concurrence','Accès concurrent','Robot face à deux écritures simultanées','qui a écrit en dernier ?','spiral','zig',r=HR,l=HL,css='\n@ .rbt-spi{animation:rbt-k-spin 1.2s linear infinite;--b:360deg}\n@keyframes rbt-k-spin{to{transform:rotate(var(--b))}}',P_=box(98,158,44,44,6,'#fff',sk(NAVY,3.5))+A(T(120,190,'7','accent',28),'eteint',1)+A(T(120,190,'3',SKY,28),'on',1)+A(at(74,180,pth('M-26 -7h28v-8l18 15l-18 15v-8h-28z','accent',sk('#fff',2))),'mx',.5,-6,3)+A(at(166,180,pth('M26 -7h-28v-8l-18 15l18 15v-8h28z',SKY,sk('#fff',2))),'mx',.5,3,-6))
cad=lambda c:lin('M-7 -4v-6a7 7 0 0 1 14 0v6','#5B6A97',3.5)+box(-11,-5,22,18,4,c)+cir(0,4,2.8,'#fff')
act('interblocage','Interblocage','Robot devant deux tâches qui s\'attendent','après vous. Non, après vous…','half','flat',**POINTE2,P_=tableau(A(at(175,64,cad('accent'),1.1),'mx',1.6,0,3)+A(at(217,64,cad(SKY),1.1),'mx',1.6,0,-3)+A(lin('M177 46Q196 24 214 42M214 42l0 -10M214 42l-10 -1','accent',3.5),'op',1.6,.25,1)+A(lin('M215 84Q196 106 178 88M178 88l0 10M178 88l10 1',SKY,3.5),'op',1.6,.25,1,d=.8)))
act('null','Référence nulle','Robot devant une référence nulle','il n\'y a… rien','open','o',**POINTE2,P_=box(160,28,72,56,9,'none',sk('#8794C2',3.5)+' stroke-dasharray="9 7"')+A(T(196,64,'null','#8794C2',23),'op',2.4,.45,1)+A(lin('M172 118Q196 122 196 96M196 96l-8 9M196 96l8 9','accent',4.5),'op',1.2,.2,1))
act('linter','Linter','Robot qui corrige le style du code','plus aucun soulignement rouge','open','smile',**POINTE2,P_=mur(''.join(lin(f'M{x} {42+i*15}h{w}',c,4)+(A(lin(f'M{x} {48.5+i*15}q3 -4 6 0t6 0t6 0t6 0t6 0',RED,2.2),'eteint',3.6) if i in(0,2) else '') for i,(x,w,c) in enumerate(((166,46,'glow'),(174,38,GOLD),(174,32,'glow'),(166,26,'accent'))))+A(ok(222,92,.9),'on',3.6),84))
act('couverture','Couverture de tests','Robot fier de sa couverture de tests','de plus en plus de vert','happy','grin',**POINTE2,P_=tableau(''.join(box(162+(i%5)*14,24+i//5*14,12,12,2,'#E4E9F7')+(A(box(162+(i%5)*14,24+i//5*14,12,12,2,GREEN),'pop',3.6,o=(168+(i%5)*14,30+i//5*14),d=(3.6-i*.05) if i else 0) if i not in(8,) else '') for i in range(20))+T(196,100,'95 %','#1E9468',18)))
blocui=lambda x,y,w,c,g:box(x,y,w,24,5,c,sk('#fff',2))+g
act('composants','Composants','Robot qui assemble des composants','des blocs réutilisables','happy','smile',r=(180,144),l=(62,180),shift=-38,mr=('rot',1.8,-8,10),P_=blocui(160,190,76,VIO,T(198,206.5,'&lt;Page/&gt;','#fff',12.5))+''.join(A(g,'pop',3.6,o=o,d=d) for g,o,d in((blocui(160,164,37,'accent',T(178.5,180.5,'&lt;A/&gt;','#fff',12)),(178,188),0),(blocui(199,164,37,SKY,T(217.5,180.5,'&lt;B/&gt;','#fff',12)),(217,188),3.35),(blocui(172,138,52,GREEN,T(198,154.5,'&lt;Menu/&gt;','#fff',11)),(198,162),3.1))))
act('terminal','Terminal','Robot au terminal','la commande part, le curseur clignote','open','flat',r=HR,l=HL,pose=LOOKDOWN,mr=('my',.4,0,-4),ml=('my',.4,-4,0),P_=pan(box(58,150,124,11,4,'#5B6A97')+''.join(cir(66+i*7,155.5,2,c) for i,c in enumerate(('accent',GOLD,GREEN)))+TL(66,176,'$','#9BE3C0',14)+TL(78,176,'make',"#fff",14)+A(box(118,165,7,13,1,'#fff'),'op',.9,-.6,1.6)+A(lin('M68 187h54','#8794C2',4),'sx',3.6,.02,1,(68,187),d=-.2)+A(lin('M68 198h74',GREEN,4),'sx',3.6,.02,1,(68,198),d=-.5),'#8794C2',NAVY))
act('bissection','Bissection','Robot qui cherche le commit fautif','on coupe en deux, encore et encore','open','side',r=HR,l=HL,pose=LOOKDOWN,look=('mx',5,-7,6),P_=pan(A(box(64,164,112,32,8,'#FFE9B8',sk(GOLD,2.5)),'bis',5,o=(141,180))+lin('M70 180H170',STEEL,4)+''.join(cir(70+i*14.3,180,5.5,RED if i==5 else NAVY,sk('#fff',1.5)) for i in range(8))))
act('rebase','Rebase','Robot qui rejoue sa branche','la branche repart du bon endroit','open','smile',**POINTE2,P_=tableau(lin('M176 98V26',NAVY,4.5)+''.join(cir(176,y,5.5,NAVY,sk('#fff',2)) for y in(92,74,56,38))+A(lin('M176 74Q210 72 210 56V36','accent',4.5)+''.join(cir(210,y,5.5,'accent',sk('#fff',2)) for y in(56,40)),'dy',3.6,18,-10)))
act('semver','Versions','Robot qui passe à la version suivante','majeure, mineure, correctif','wink','smile',r=HR,l=HL,P_=''.join(box(x,154,38,48,6,c,sk('#fff',2.5)) for x,c in((58,'accent'),(101,SKY),(144,GREEN)))+T(77,188,'2','#fff',28)+T(120,188,'5','#fff',28)+''.join(A(T(163,188,n,'#fff',28),'tiers',3,d=d,e='linear') for n,d in(('1',0),('2',2),('3',1)))+cir(98.5,198,4,GOLD,sk(NAVY,1.5))+cir(141.5,198,4,GOLD,sk(NAVY,1.5)))
act('todo','TODO','Robot qui regarde un vieux TODO','on s\'en occupera… un jour','half','side',**POINTE2,P_=f'<g transform="rotate(4 196 60)">'+box(160,26,72,66,2,'#FFE27A')+T(196,58,'TODO',NAVY,20)+lin('M172 70h48M172 80h30',NAVY,2.8,'opacity=".5"')+'</g>'+lin('M158 24L186 30M158 24L176 46M158 24L162 54M170 27Q170 34 160 38M180 29Q176 42 161 48',STEEL,1.8)+A(lin('M222 90V112',STEEL,2)+cir(222,118,6.5,NAVY)+lin('M217 115l-8 -5M217 119l-9 1M218 122l-6 6M227 115l8 -5M227 119l9 1M226 122l6 6',NAVY,2)+cir(219.8,117,1.6,'#fff')+cir(224.2,117,1.6,'#fff'),'my',3.4,-12,14))
act('chez-moi','Ça marche chez moi','Robot qui jure que ça marche chez lui','sur son poste, oui…','open','side',r=(193,142),l=(47,142),look=('look',4,-7,7),mr=('rot',3,6,-8),ml=('rot',3,-6,8),head=('rot',3,-6,6),P_=box(4,168,46,32,4,'screen',sk('#8794C2',3))+box(0,202,54,7,3,'#8794C2')+A(ok(27,184,.8),'sc',1.4,.9,1.1,(27,184))+rack(214,152,4,44)+A(croix(214,180,.95),'sc',.8,.9,1.1,(214,180))+''.join(at(x,146,A(cir(0,0,6,'#8794C2'),'smoke',2.4,x_,-34,d=d)) for x,x_,d in((206,-4,0),(220,5,1.2))))
insecte=ell(0,0,10,13,'accent',sk('#8E2F27',2))+cir(0,-14,6,NAVY)+lin('M0 -10V12','#8E2F27',2)+lin('M-9 -6l-8 -5M-10 1h-9M-9 7l-7 6M9 -6l8 -5M10 1h9M9 7l7 6M-3 -19l-4 -6M3 -19l4 -6',NAVY,2.5)+cir(-4,-3,2,NAVY)+cir(4,4,2,NAVY)
act('heisenbug','Heisenbug','Robot et le bug qui disparaît','il file dès qu\'on le regarde','open','side',r=(180,160),l=(62,170),shift=-34,look=('look',4,9,-9),head=('look',4,2,-2),P_=A(at(206,120,A(insecte,'rot',.3,-6,6),1.25),'on',4)+A(''.join(lin(f'M206 120m{x} {y}l{x*.5:.0f} {y*.5:.0f}','prop',4) for x,y in((14,-14),(-14,-14),(14,14),(-14,14),(0,-20),(0,20))),'eteint',4))
act('complexite','Complexité','Robot qui compare des complexités','celle-là, il vaut mieux l\'éviter','open','wow',**POINTE2,P_=tableau(lin('M166 98V26M166 98H230',NAVY,3)+lin('M167 90H228',GREEN,3.5)+lin('M167 96L228 62',GOLD,3.5)+A(lin('M167 97Q196 94 204 28',RED,4,DASH),'dash2',3.6,100,0)+T(219,85,'O(1)','#1E9468',9.5)+T(222,55,'O(n)','#B57908',9.5)+T(183,38,'O(n²)',RED,10.5)))
act('accessibilite','Accessibilité','Robot attentif à l\'accessibilité','utilisable par tout le monde','happy','smile',**POINTE2,P_=cir(196,54,32,SKY,sk('#fff',3))+cir(196,37,5.5,'#fff')+lin('M180 48Q196 53 212 48M196 51V62M196 62L187 77M196 62L205 77','#fff',5.5)+A(T(178,122,'A',NAVY,20)+T(206,122,'A','accent',34),'sc',2,.92,1.06,(196,112)))

# --- Vers 500 : informatique --------------------------------------------------
KF.update({'serre':'0%,20%{transform:none;opacity:1}45%{transform:scaleX(.1);opacity:1}50%,96%{transform:scaleX(.1);opacity:0}to{transform:none;opacity:1}'})
CL='#8794C2'; PINK='#F7A8B8'; CREME='#FFF3DC'; BRUN='#8A5A3C'; RJ=' stroke-linejoin="round"'
def _fus(base,k):
    p=dict(base.get('pose',{})); p.update(k.pop('pose',{})); return {**base,**k,'pose':p}
# à côté du personnage, devant lui, ou sur un tableau
def cote(id,la,ti,de,g,eyes='open',face='smile',**k): act(id,la,ti,de,eyes,face,P_=g,**_fus(dict(r=(182,150),l=(62,178),shift=-38,mr=('rot',1.8,-9,9),head=('rot',2.8,-3,4),pose={'eyes':'translateX(6px)'}),k))
def devant(id,la,ti,de,g,eyes='open',face='smile',**k): act(id,la,ti,de,eyes,face,P_=g,**_fus(dict(r=HR,l=HL,head=('rot',2.8,-4,4),pose=LOOKDOWN),k))
def ecran(id,la,ti,de,g,eyes='open',face='smile',**k): act(id,la,ti,de,eyes,face,P_=tableau(g),**_fus(POINTE2,k))
def fut(x,y,w,h,c): return pth(f'M{x-w/2} {y}v{h}a{w/2} {w/7:.1f} 0 0 0 {w} 0v-{h}z',c,sk(NAVY,2))+ell(x,y,w/2,round(w/7,1),'#DCE4F7',sk(NAVY,2))
cle_=lambda c:cir(0,-9,7,'none',sk(c,4))+lin('M0 -2V14M0 8h6M0 14h5',c,4)
def horloge(x,y,r,h): return cir(x,y,r,'#fff',sk(NAVY,3))+lin(f'M{x} {y}V{y-r*.5:.1f}',NAVY,3,f'transform="rotate({h} {x} {y})"')+A(lin(f'M{x} {y}V{y-r*.7:.1f}','accent',2.2),'spin',5,0,360,(x,y))
ecran('reconciliation','Réconciliation','Robot qui ramène l\'état voulu','il en manque un ? Il revient',T(176,36,'voulu',NAVY,11)+T(216,36,'réel',NAVY,11)+lin('M196 26v72',STEEL,2)+''.join(t for t in(at(176,52+i*18,hexa(SKY,''),.6)+(at(216,52+i*18,hexa(GREEN,''),.6) if i<2 else A(at(216,88,hexa(GREEN,''),.6),'pop',3,o=(216,88))) for i in range(3))))
cote('sidecar','Side-car','Robot et son conteneur side-car','un petit compagnon collé au grand',A(boite(158,150,48,48,SKY)+boite(212,170,26,28,'accent')+lin('M206 190h6',NAVY,5),'my',.5,0,-2)+''.join(cir(x,208,r,NAVY)+cir(x,208,r*.4,STEEL) for x,r in((168,8),(196,8),(225,8))),'happy','grin')
cote('vider-noeud','Vider un nœud','Robot qui vide un nœud','tout le monde déménage avant la maintenance',rack(174,152,4,36)+rack(220,152,4,36)+''.join(A(at(197,134,colis(c),.8),'passe',2.4,-26,26,d=d,e='linear') for c,d in(('accent',0),(GOLD,.8),(GREEN,1.6)))+at(174,118,lin('M-7 -7L7 7M7 -7L-7 7',RED,4)),mr=('rot',1.2,-12,10))
cote('sonde-sante','Sonde de santé','Robot qui ausculte un serveur','respirez… ne respirez plus',lin('M146 152Q168 176 186 168',NAVY,4)+rack(210,150,5,46)+cir(188,168,7,STEEL,sk(NAVY,2.5))+at(210,122,A(HEARTP,'sc',.9,.9,1.25),1.4)+A(lin('M160 96h16l6 -14l8 26l6 -12h34',GREEN,4,DASH),'dash2',2.7,100,0),'open','o')
ecran('disjoncteur','Disjoncteur','Robot qui ouvre le circuit','on coupe avant que tout saute',box(172,28,48,68,6,NAVY,sk(CL,3))+cir(196,40,5,RED)+box(189,52,14,34,7,'#1E2943')+A(box(186,60,20,13,4,'accent'),'my',2.4,12,-10)+A(at(224,44,eclair,.7)+at(168,78,eclair,.6),'op',.6,.1,1),'open','flat')
ecran('reessayer','Réessayer','Robot qui réessaie','raté, raté… réussi',croix(174,44,.85)+A(croix(196,44,.85),'pop',3.6,o=(196,44),d=3.3)+A(ok(219,44,.85),'pop',3.6,o=(219,44))+at(196,80,A(lin('M-13 -5a14 14 0 1 1 -1 9M-15 -13l1 9l9 -1',SKY,4.5),'spin',1.8,0,360)),'open','side')
cote('test-charge','Test de charge','Robot qui met un serveur à l\'épreuve','encore, encore, encore',A(rack(216,140,6,40),'mx',.2,-1.5,1.5)+''.join(A(at(176,y,pth('M-14 -4h14v-6l12 10l-12 10v-6h-14z',c)),'passe',.9,-16,18,d=d,e='linear') for y,c,d in((148,'accent',0),(166,GOLD,.3),(184,GREEN,.6),(202,SKY,.15)))+A(at(210,128,cir(0,0,6,STEEL),.9),'smoke',1.6,0,0),'angry','grin')
cote('fuite-secret','Secret exposé','Robot qui découvre un secret exposé','la clé était dans le dépôt',pth('M160 84h26l7 9h43v46h-76z',GOLD,sk('#EE9328',2.5)+RJ)+T(198,121,'public',NAVY,14)+''.join(at(x,150,A(cle_(RED),'drift',2,0,46,d=d),.9) for x,d in((178,0),(200,.7),(222,1.35))),'open','wow',r=(166,124),l=(74,124),mr=None)
devant('squash','Regrouper les commits','Robot qui regroupe ses commits','douze « wip » deviennent un seul commit',pan(A(''.join(cir(76+i*22,179,8,c,sk('#fff',2)) for i,c in enumerate(('accent',GOLD,GREEN,SKY,VIO))),'serre',3.2,o=(120,179))+A(cir(120,179,15,NAVY)+lin('M113 179l5 6l10 -11','#fff',4.5),'pop',3.2,o=(120,179),d=2.9)),'happy')
cer=lin('M-9 0Q-6 -18 4 -26M9 2Q8 -14 4 -26','#4FA36A',3)+cir(-10,6,9,RED,sk('#B93A30',2))+cir(9,8,9,RED,sk('#B93A30',2))+cir(-13,3,2.2,'#fff')+cir(6,5,2.2,'#fff')
cote('cherry-pick','Cueillir un commit','Robot qui cueille un seul commit','juste celui-là, merci',lin('M240 22Q196 14 160 34',BRUN,7)+pth('M196 22q8 -18 26 -14q-6 16 -26 14zM176 27q-14 -14 -28 -6q10 14 28 6z',GREEN)+at(214,52,cer,.85)+A(at(182,60,cer),'my',2.4,0,60),'open','grin',mr=('rot',2.4,-14,10))
cote('stash','Remiser','Robot qui cache son travail en cours','ni vu ni connu',pth('M148 212Q170 206 180 196Q198 176 216 196Q224 208 240 212z','#C95A45')+lin('M160 210Q184 200 188 193M178 212Q198 188 220 207','#F2B84B',3)+box(150,210,90,6,2,'#A8443A')+at(168,186,box(-9,-9,18,18,2,'#fff',sk(SKY,2)),1,-24)+A(at(222,186,box(-9,-9,18,18,2,'#fff',sk(SKY,2)),1,20),'my',1.8,0,6),'open','side',look=('look',3,-12,2),r=(178,176))
act('fork','Forker un projet','Robot avec une fourche de branches','une copie, trois chemins','open','grin',r=(188,152),l=(62,178),mr=('rot',2.4,-7,7),head=('rot',2.4,-3,4),held=lin('M0 34V-14',CL,7)+lin('M-17 -44V-28Q-17 -14 0 -14Q17 -14 17 -28V-44M0 -14V-44',CL,6)+cir(-17,-48,7,'accent',sk('#fff',2))+cir(0,-50,7,GOLD,sk('#fff',2))+cir(17,-48,7,GREEN,sk('#fff',2)))
gigogne=lambda c:pth('M-15 0Q-19 -24 -10 -32Q-14 -52 0 -52Q14 -52 10 -32Q19 -24 15 0z',c,sk('#fff',2))+cir(0,-39,8,'#FFE3C9')+cir(-3,-40,1.5,NAVY)+cir(3,-40,1.5,NAVY)+lin('M-3 -35.5q3 2 6 0',NAVY,1.6)+cir(0,-15,6,GOLD)
cote('sous-modules','Sous-modules','Robot et ses modules emboîtés','un dépôt dans un dépôt dans un dépôt',''.join(at(x,214,A(at(0,0,gigogne(c),k),'rot',1.6,-4,4,d=i*.4)) for i,(x,c,k) in enumerate(((172,RED,1.15),(204,SKY,.85),(227,GREEN,.58)))))
ecran('test-instable','Test instable','Robot devant un test instable','vert, rouge, vert… on relance ?',T(196,40,'test 42',NAVY,13)+A(ok(196,72,1.5),'eteint',1.1)+A(croix(196,72,1.5),'on',1.1),'half','side')
act('mock','Doublure de test','Robot déguisé en API','je suis tout à fait la vraie API','open','none',r=(180,170),l=(60,170),head=('rot',2.4,-5,5),look=('look',3,-6,6),head_=''.join(cir(x,93,19,'none',sk(CL,5)) for x in(97,143))+lin('M115 90h10',CL,5)+pth('M112 98h16q8 14 -8 15q-16 -1 -8 -15z','#F0B98A',sk('#C98B5C',2))+pth('M120 116Q104 110 92 122Q110 130 120 122Q130 130 148 122Q136 110 120 116z','#A9713F'),front=box(94,154,52,27,4,'#fff',sk(RED,3))+T(120,174,'API',NAVY,18))
ecran('encodage','Encodage','Robot face à un texte mal encodé','les accents ont mal voyagé',A(T(196,56,'été',NAVY,24),'eteint',2.4)+A(T(196,56,'Ã©tÃ©',RED,20),'on',2.4)+lin('M172 80h48',STEEL,4)+lin('M178 91h36',STEEL,4),'open','zig')
ecran('fuseaux','Fuseaux horaires','Robot perdu entre les fuseaux','quelle heure est-il chez eux ?',''.join(horloge(x,46,17,h) for x,h in((177,40),(216,250)))+horloge(196,84,13,130),'spiral','flat',css='\n@ .rbt-spi{animation:rbt-k-spin 1.8s linear infinite;--b:360deg}\n@keyframes rbt-k-spin{to{transform:rotate(var(--b))}}')
cote('backlog','Backlog','Robot au pied du backlog','et un petit dernier par-dessus',A(''.join(at(200+dx,206-i*19,box(-26,-8,52,16,3,c,sk('#fff',1.5))+lin('M-19 0h24','#fff',3),1,r_) for i,(dx,r_,c) in enumerate(((0,0,SKY),(3,2,'accent'),(-4,-3,GREEN),(4,3,GOLD),(-2,-2,VIO),(5,4,SKY),(-3,-3,'accent'),(3,2,GREEN)))),'rot',2.6,-1.5,2.5,(200,214))+A(at(202,48,box(-26,-8,52,16,3,GOLD,sk('#fff',1.5))+lin('M-19 0h24','#fff',3)),'my',2.6,-22,0),'open','wow',pose={'eyes':'translate(6px,-5px)'})
ecran('retro','Rétrospective','Robot qui anime la rétrospective','ce qui va, ce qu\'on change',ok(177,38,.8)+croix(216,38,.8)+lin('M196 26v72',STEEL,2)+''.join(A(box(x,y,26,17,2,c)+lin(f'M{x+5} {y+6}h16M{x+5} {y+11}h10',NAVY,2,'opacity=".5"'),'pop',4,o=(x+13,y+8),d=(4-d) if d else 0) for x,y,c,d in((164,55,'#BFE9D3',0),(203,55,'#FFC4BC',.35),(164,77,'#BFE9D3',.7),(203,77,'#FFE27A',1.05))),'happy')
cote('partitionner','Partitionner','Robot qui partage une base','A à H ici, le reste là',''.join(A(fut(x,y,40,24,c)+T(x,y+21,t,'#fff',12),'mx',2.8,a,b) for x,y,c,t,a,b in((198,96,SKY,'A-H',0,-8),(198,136,'accent','I-P',0,8),(198,176,GREEN,'Q-Z',0,-8))))
cote('repliquer','Réplication','Robot qui réplique une base','trois copies valent mieux qu\'une',fut(174,130,36,34,SKY)+''.join(lin(f'M194 {150+i*0}Q208 150 {214} {y-12}',STEEL,3)+A(fut(220,y,30,24,SKY),'pop',3.4,o=(220,y+12),d=(3.4-i*.4) if i else 0) for i,y in enumerate((88,176)))+A(cir(200,150,4,'accent'),'op',.8,.2,1),'happy')
devant('transaction','Transaction','Robot qui valide une transaction','les deux, ou rien du tout',box(58,154,56,48,6,'#fff',sk(CL,3))+box(126,154,56,48,6,'#fff',sk(CL,3))+T(86,169,'débit',NAVY,12)+T(154,169,'crédit',NAVY,12)+lin('M114 178h12',NAVY,5)+A(ok(86,187,.8),'pop',3,o=(86,187))+A(ok(154,187,.8),'pop',3,o=(154,187)),'open')
cote('lac-donnees','Lac de données','Robot au bord du lac de données','tout y est… quelque part',clip(pth('M132 196q12 -9 24 0t24 0t24 0t24 0t24 0V230H132z',SKY)+''.join(at(x,y,A(bit(b,'#fff'),'my',1.8,0,-5,d=d),1.1) for x,y,b,d in((160,212,1,0),(182,211,0,.5),(206,213,1,1),(228,210,0,1.4)))+A(at(196,186,fut(0,-8,24,14,GOLD)),'rot',2.4,-7,7,(196,196))),'open','o')
cote('pot-de-miel','Pot de miel','Robot qui tend un piège','venez, c\'est grand ouvert…',pth('M170 164q-14 26 2 50h52q16 -24 2 -50z','#D9764A',sk('#A34F2B',2.5))+box(164,154,68,13,6,'#C9612F')+pth('M172 160h52v5q-3 12 -8 2q-4 -4 -7 4q-3 22 -10 4q-4 -8 -9 0q-5 12 -10 -2q-3 -6 -8 0z',GOLD)+T(198,202,'admin','#fff',14)+A(at(198,138,insecte,.85),'rot',.5,-7,7,(198,150)),'half','grin')
ecran('moindre-privilege','Moindre privilège','Robot qui donne juste les bons droits','cette clé, et pas une de plus',''.join(at(174,38+i*23,cad(GREEN if i==1 else STEEL),.75)+lin(f'M190 {38+i*23}h36',GREEN if i==1 else '#D7DEF2',5) for i in range(3)),held=at(4,-12,cle_(GOLD),1.1))
cote('domotique','Maison connectée','Robot et sa maison connectée','lumière, volets, chauffage : tout répond',pth('M166 140V212H238V140L202 106z',CREME,sk(BRUN,3)+RJ)+lin('M158 146L202 104L246 146','accent',8)+''.join(A(box(x,y,19,19,2,GOLD,sk(BRUN,2)),'op',2.4,.2,1,d=d) for x,y,d in((176,148,0),(208,148,.8),(176,180,1.6)))+box(208,180,18,32,2,BRUN)+at(202,90,A(lin('M-14 -8a20 20 0 0 1 28 0M-7 0a10 10 0 0 1 14 0M0 7v.1',SKY,4.5),'op',1.2,.3,1)),'happy',held=at(2,-8,phone,.8))
act('batterie-faible','Batterie faible','Robot à court d\'énergie','plus que 2 %…','half','flat',r=(170,190),l=(70,190),sit=True,pose={'head':'translateY(7px) rotate(9deg)','ant':'rotate(32deg)'},head=('rot',4,0,5),torso=('sc',4,1,.96),P_=A(box(178,22,48,27,5,'none',sk(CL,4))+box(227,30,6,11,2,CL)+box(183,27,8,17,2,RED),'op',1.2,.25,1))
cote('distillation','Distiller un modèle','Robot qui distille un modèle','l\'essentiel du grand, dans un petit',at(200,62,A(cerv,'sc',1.6,.96,1.04),1.9)+pth('M176 100h48l-16 24v14h-16v-14z','#DCE8FF',sk(CL,2.5)+RJ)+''.join(at(200,144,A(pth(TEAR,PINK),'drift',1.4,0,26,d=d),1.2) for d in(0,.7))+at(200,196,A(cerv,'sc',1.4,.9,1.1),.95),'open','o')
cote('recompense','Apprentissage par récompense','Robot qui récompense un petit agent','bien joué, un biscuit !',at(206,186,A(mini,'my',.7,0,-9),1.5)+at(198,120,A(T(0,0,'+1',GREEN,22),'drift',1.8,8,-46)),'happy','grin',held=at(6,-6,miam,.7))
cote('resumer','Résumer','Robot qui résume un long document','douze pages en trois lignes',A(box(164,16,66,150,4,'#fff',sk(CL,3))+''.join(lin(f'M172 {28+i*12}h{w}',STEEL,4) for i,w in enumerate((50,42,48,36,50,44,50,30,46,50,38))),'eq',3.4,1,.12,(197,166))+box(168,178,58,36,4,'#FFE27A')+lin('M176 188h42M176 196h34M176 204h22',NAVY,3.5))
# --- Métiers, suite -------------------------------------------------------------
def casquette(c,v,g=''): return pth('M74 62a46 38 0 0 1 92 0z',c)+pth('M70 58h100q18 3 20 10q-60 -8 -120 0z',v)+g
NO={'noant':1}
act('facteur','Facteur','Robot facteur','une lettre pour vous !','happy','smile',r=(188,144),l=(74,180),pose=NO,head_=casquette('#4E6FB8','#33406B',cir(120,42,7,GOLD)),front=lin('M92 138L140 186','#6E452C',5)+box(124,176,44,30,5,'#A9713F',sk('#6E452C',2.5))+pth('M124 181q22 18 44 0','none',sk('#6E452C',2.5)),held=at(6,-8,env,.9),mr=('rot',1.4,-10,8),head=('rot',2.4,-4,4))
act('professeur','Professeur','Robot professeur','deux et deux font quatre','open','grin',**_fus(POINTE2,dict(pose={})),head_=''.join(cir(x,93,17,'none',sk(GOLD,4)) for x in(99,141))+lin('M116 92h8',GOLD,4),P_=box(154,18,84,64,3,'#2F6B55',sk(WOOD,5))+T(196,48,'2 + 2','#fff',18)+A(T(196,71,'= 4','#FFE27A',18),'pop',3,o=(196,65)))
act('juge','Juge','Robot juge','silence dans la salle !','half','flat',r=(184,140),l=(66,178),shift=-22,pose=NO,head_=pth('M64 62Q70 32 120 32Q170 32 176 62Q192 80 184 124H172V66Q120 50 68 66V124H56Q48 80 64 62z','#F4F1E6',sk('#CFC8B4',2))+''.join(lin(f'M{x} {y}q-6 6 0 12','#CFC8B4',2.5) for x in(60,180) for y in(80,96,110))+lin('M84 48q8 6 16 0M112 44q8 6 16 0M140 48q8 6 16 0','#CFC8B4',2.5),torso_='',front=pth('M108 140h24l-4 34l-8 6l-8 -6z','#fff',sk(STEEL,2)),held=lin('M0 8V-22',BRUN,6)+box(-19,-40,38,20,4,'#A9713F',sk('#6E452C',2.5)),mr=('throw',1.8,-22,32),P_=box(168,196,52,12,4,'#A9713F',sk('#6E452C',2.5))+box(160,206,68,10,3,'#6E452C')+A(lin('M160 188l-9 -5M226 188l9 -5M194 184v-9','accent',4),'flash',1.8,o=(194,190)))
tuyau=lambda d:lin(d,'#6B7AAE',20)+lin(d,STEEL,14)
cote('plombier','Plombier','Robot plombier','ça goutte encore un peu',tuyau('M240 120H204V214')+box(190,142,28,12,3,CL)+''.join(at(190,158,A(pth(TEAR,'#8CCBF2'),'drift',1.6,-10,40,d=d),1.3) for d in(0,.8)),'open','side',held=lin('M-6 14L8 -16','#D9483C',8)+lin('M2 -30a11 11 0 1 0 20 6','#8794C2',7),mr=('rot',.9,-14,12),pose=NO,head_=casquette('#D9764A','#A34F2B'))
cote('electricien','Électricien','Robot électricien','le courant est revenu',box(180,120,48,58,8,'#fff',sk(CL,3))+cir(204,149,17,'#E4E9F7',sk(CL,2.5))+cir(198,149,3,NAVY)+cir(210,149,3,NAVY)+lin('M204 178V214',CL,5)+A(at(176,108,eclair,.8)+at(232,106,eclair,.7),'op',.4,.1,1)+at(204,58,A(rays,'op',1.6,.2,1)+ampoule),'star','grin',pose=NO,head_=pth('M74 62a46 38 0 0 1 92 0z',GOLD)+box(64,57,112,8,4,'#EE9328')+lin('M120 26v30','#EE9328',6),held=lin('M-4 12L6 -8',RED,8)+lin('M6 -8L14 -24',STEEL,4))
act('coiffeur','Coiffeur','Robot coiffeur','on rafraîchit un peu ?','wink','smile',r=(178,122),l=(58,132),head_=pth('M72 60q-6 -26 18 -26q6 -22 30 -14q24 -10 32 12q24 -2 18 28q-20 -14 -48 -10q-30 -4 -50 10z','#A9713F',sk('#6E452C',2.5)),pose=NO,held=A(lin('M-2 2L-16 -30',STEEL,5)+cir(2,8,5.5,'none',sk(RED,3.5)),'rot',.5,0,16)+A(lin('M2 2L-26 -20',STEEL,5)+cir(8,2,5.5,'none',sk(RED,3.5)),'rot',.5,0,-16),heldl=box(-5,-34,10,44,3,SKY)+lin('M5 -30h7M5 -23h7M5 -16h7M5 -9h7',SKY,3),mr=('rot',1.6,-4,6),ml=('my',1.6,0,-8),P_=''.join(at(x,66,A(lin('M0 0q5 3 2 9','#A9713F',4),'drift',2.2,-6,70,d=d)) for x,d in((186,0),(200,.8),(50,1.5))))
devant('architecte','Architecte','Robot architecte','le plan est presque droit',box(50,150,140,58,3,'#3F6FB5',sk('#fff',3))+lin('M62 162h50v34H62zM112 178h34v18h-34M146 162v34M84 162v14','#DCE8FF',2.5)+at(170,178,A(lin('M0 -16L-8 14M0 -16L8 14',GOLD,4)+cir(0,-17,3.5,GOLD),'rot',2,-14,16)),pose=NO,head_=pth('M74 62a46 38 0 0 1 92 0z','#fff',sk(STEEL,2))+box(64,57,112,8,4,STEEL)+lin('M120 26v30',STEEL,6))
act('journaliste','Journaliste','Robot journaliste','une petite question !','open','open',r=(188,140),l=(80,176),pose=NO,held=at(8,-18,lin('M0 24V-6','#46527A',8)+cir(0,-15,10,CL)+box(-13,-4,26,14,2,RED)+T(0,7,'TV','#fff',11)),heldl=box(-14,-22,28,34,3,'#fff',sk(CL,2.5))+lin('M-8 -13h16M-8 -5h16M-8 3h9',STEEL,3),head_=ell(120,56,68,9,'#6E452C')+pth('M80 56q2 -38 22 -34q18 8 36 0q20 -4 22 34z','#8A5A3C')+box(80,46,80,9,2,NAVY)+at(152,42,box(-9,-13,20,17,1.5,'#fff',sk(STEEL,1.5))+T(1,-1,'PRESSE',NAVY,4.6),1.2,10),mr=('rot',1.6,-9,7),head=('rot',2.4,-4,5))
paille=lambda b:ell(120,58,72,11,'#E9C46A',sk('#C99A3B',2))+pth('M84 56q0 -36 36 -36t36 36z','#F2D58A',sk('#C99A3B',2))+pth('M84 56q0 -7 1 -11q35 -8 70 0q1 4 1 11z',b)
cote('fermier','Fermier','Robot fermier','bonne récolte cette année',''.join(at(x,214,A(lin('M0 0V-52','#C99A3B',4)+''.join(ell(s*5,-56+i*9,4,6.5,GOLD,f'transform="rotate({s*28} {s*5} {-56+i*9})"') for i in range(4) for s in(-1,1))+ell(0,-64,4,7,GOLD),'rot',2.4,-5,6,d=d)) for x,d in((176,0),(198,.4),(220,.8))),'happy',pose=NO,head_=paille(RED),held=lin('M0 40V-28',BRUN,5)+lin('M-12 -50V-36Q-12 -28 0 -28Q12 -28 12 -36V-50M0 -28V-50',CL,4.5),mr=('rot',2.4,-4,4))
abeille=ell(-4,-10,7,10,'#DCEBFA','opacity=".9"')+ell(5,-10,7,10,'#DCEBFA','opacity=".9"')+ell(0,0,13,9,GOLD,sk(NAVY,2))+lin('M-3 -8V8M4 -8V8',NAVY,3.5)+cir(-9,-1,1.8,NAVY)
cote('apiculteur','Apiculteur','Robot apiculteur','doucement, elles travaillent',''.join(box(200-w/2,150+i*15,w,17,8,GOLD if i%2 else '#F2B84B',sk('#C98A1B',2)) for i,w in enumerate((40,58,66,58)))+ell(200,196,8,9,'#6E452C')+''.join(at(x,y,A(abeille,'my',t,-6,7),k) for x,y,t,k in((172,120,1.1,.9),(222,104,1.5,.75),(194,78,1.3,.8))),'open','smile',pose=NO,head_=paille(CREME)+pth('M58 62H182V136Q120 152 58 136z','#fff','opacity=".28"')+lin('M58 62V136Q120 152 182 136V62',STEEL,2))
cote('archeologue','Archéologue','Robot archéologue','un os ! Peut-être un très vieil os',pth('M142 214q8 -20 34 -18q28 -10 46 4q14 2 20 14z','#D9A05B')+pth('M168 196a8 8 0 1 1 10 -9l26 4a8 8 0 1 1 5 11a8 8 0 0 1 -12 0l-24 -4a8 8 0 0 1 -5 -2z','#FFF9EA',sk('#CFC8B4',2.5))+''.join(at(x,190,A(cir(0,0,4,'#E3BE8C'),'smoke',1.4,dx,-24,d=d)) for x,dx,d in((174,-12,0),(196,10,.7))),'open','o',r=(184,170),pose={**NO,'eyes':'translate(6px,5px)'},head_=ell(120,57,70,10,'#A9713F')+pth('M82 56q-2 -36 20 -32q18 8 36 0q22 -4 20 32z','#C08A55')+box(82,46,76,9,2,'#6E452C'),held=lin('M-4 -14L6 4',BRUN,6)+pth('M2 2l9 -5l8 14l-8 5z',GOLD),mr=('rot',.7,-12,12))
baguette=box(-7,-46,14,64,7,'#E0A458',sk('#B07A3A',2))+lin('M-4 -34l8 5M-4 -20l8 5M-4 -6l8 5','#FFE3B0',3)
devant('boulanger','Boulanger','Robot boulanger','tout juste sorties du four',''.join(at(x,178,baguette,.95,a) for x,a in((98,-16),(120,0),(142,14)))+pth('M78 172H162L154 212H86z','#C08A55',sk('#6E452C',2.5)+RJ)+lin('M82 184h76M84 198h72M104 173l3 38M136 173l-3 38','#6E452C',2)+''.join(at(x,122,A(lin('M0 0q-5 -6 0 -12t0 -10',STEEL,3.5),'drift',2.4,0,-18,d=d)) for x,d in((58,0),(184,1.2))),'happy',pose=NO,head_=pth('M84 60V42q-20 -4 -12 -22q8 -14 24 -8q10 -16 24 -14q16 -2 24 14q18 -6 24 8q8 18 -12 22V60z','#fff',sk(STEEL,2.5)+RJ))
# --- Personnages et costumes, suite ----------------------------------------------
BAS='\n@ .rbt-shadow{opacity:0}'
act('extraterrestre','Extraterrestre','Robot extraterrestre','nous venons en paix','open','o',r=(188,132),l=(56,150),pose=NO,head_=''.join(A(lin(f'M{120+s*22} 58Q{120+s*26} 36 {120+s*40} 24',GREEN,5)+cir(120+s*42,20,8,GREEN,sk('#1E9468',2)),'rot',1.4,-6*s,6*s,(120+s*22,58)) for s in(-1,1)),held=doigt(-5,-26,10,20),mr=('rot',2,-8,8),head=('rot',2.4,-5,5),back=stars,P_=at(206,34,A(pth('M-14 6L-24 60H24L14 6z','#BFF5DC','opacity=".45"')+pth('M-14 -4a14 14 0 0 1 28 0z','#BFE3FF',sk(CL,2))+ell(0,1,30,8,CL,sk(NAVY,2))+''.join(cir(x,2,2.5,GOLD) for x in(-18,0,18)),'mx',2.6,-6,6)))
act('mousquetaire','Mousquetaire','Robot mousquetaire','en garde, et avec panache','wink','side',r=(192,146),l=(56,170),shift=-14,pose={**NO,'torso':'rotate(-3deg)'},head_=ell(120,58,74,11,'#7A2E3A')+pth('M84 56q0 -32 36 -32t36 32z','#8E3946')+box(84,46,72,9,2,GOLD)+A(pth('M88 48Q40 40 42 8Q60 -2 70 12Q84 24 96 44z','#fff',sk(STEEL,2)+RJ)+lin('M92 46Q66 34 54 14',STEEL,2),'rot',1.8,-4,6,(92,46))+lin('M104 116Q96 110 90 116M136 116Q144 110 150 116','#F0B98A',4),front=pth('M98 140h44l8 52H90z','#4E6FB8')+lin('M120 148v32M108 160h24','#FFE27A',5),held=lin('M0 0L34 -40',STEEL,4)+cir(3,-3,8,'none',sk(GOLD,3)),mr=('rot',.8,-8,8))
act('momie','Momie','Robot momie','trois mille ans, et mal coiffé','open','zig',r=(190,140),l=(50,140),pose=NO,mr=('rot',2,-4,6),ml=('rot',2,-4,6),torso=('rot',2,-3,3),head=('rot',2,5,-5),head_=''.join(lin(d,'#F1E9D2',11)+lin(d,'#CFC3A0',1.5,'stroke-dasharray="10 6"') for d in('M66 62Q118 48 174 64','M60 76Q112 62 180 72','M62 122Q124 134 178 118','M66 112L92 128'))+A(lin('M178 118Q196 126 192 146','#F1E9D2',8),'rot',1.6,-8,10,(178,118)),front=''.join(lin(d,'#F1E9D2',10)+lin(d,'#CFC3A0',1.5,'stroke-dasharray="10 6"') for d in('M88 146Q122 158 154 146','M86 164Q120 154 156 170','M88 184Q122 174 154 186')))
act('pharaon','Pharaon','Robot pharaon','la pyramide avance bien','half','smile',r=(136,168),l=(104,168),pose=NO,head_=pth('M66 74Q64 26 120 24Q176 26 174 74L190 134H168L166 66Q120 48 74 66L72 134H50z','#4E6FB8',sk('#33406B',2)+RJ)+lin('M82 34Q70 50 68 72M62 88h9M58 104h13M54 120h17M158 34Q170 50 172 72M169 88h9M169 104h13M169 120h17M104 27v24M136 27v24',GOLD,5)+lin('M120 58V44q0 -10 8 -8',GOLD,5),held=lin('M0 20L30 -34',GOLD,6)+lin('M30 -34q12 -16 0 -20q-10 -2 -10 8',GOLD,6),heldl=lin('M0 20L-30 -34',GOLD,6)+lin('M-30 -34l-14 14M-30 -34l-4 18M-30 -34l8 16',GOLD,3.5),back=pth('M168 214L214 146L262 214z','#E9C46A')+pth('M214 146L262 214H226z','#C99A3B')+cir(36,34,15,GOLD))
act('licorne','Licorne','Robot licorne','une corne, des paillettes','star','smile',r=(180,160),l=(60,160),pose=NO,head_=pth('M108 56L120 2L132 56z','#FFE27A',sk('#EE9328',2)+RJ)+lin('M112 44l16 -6M115 30l11 -4','#EE9328',2.5)+''.join(cir(x,y,r_,c) for x,y,r_,c in((150,50,13,PINK),(168,62,13,VIO),(180,80,12,SKY),(184,99,11,GREEN),(92,50,12,PINK),(76,58,10,VIO)))+BLUSH,mr=('rot',1.6,-12,12),ml=('rot',1.6,12,-12),hop=('my',1.2,0,-6),P_=up(STAR,2.2))
act('dinosaure','Dinosaure','Robot déguisé en dinosaure','un rugissement très poli','happy','laugh',r=(174,150),l=(66,150),pose=NO,mouth=('sc',1.4,.6,1.15),head_=f'<path fill="{GREEN}" stroke="#1E9468" stroke-width="2.5" fill-rule="evenodd" d="M96 40h48a48 48 0 0 1 48 48v14a42 42 0 0 1 -42 42H90a42 42 0 0 1 -42 -42V88a48 48 0 0 1 48 -48zM94 66a20 20 0 0 0 -20 20v18a20 20 0 0 0 20 20h52a20 20 0 0 0 20 -20V86a20 20 0 0 0 -20 -20z"/>'+''.join(pth(f'M{x} 65h11l-5.5 10z','#fff') for x in(94,108,122,136))+''.join(pth(f'M{x-10} {y}L{x} {y-18}L{x+10} {y}z',ORANGE) for x,y in((92,42),(120,40),(148,42)))+cir(80,54,4,NAVY)+cir(160,54,4,NAVY),mr=('rot',.7,-12,12),ml=('rot',.7,12,-12),back=A(pth('M150 206Q196 206 214 168Q220 214 150 216z',GREEN,sk('#1E9468',2.5)),'rot',1.4,-5,7,(150,208)))
act('explorateur','Explorateur','Robot explorateur','la jungle, à la machette','open','grin',r=(186,142),l=(66,176),shift=-16,pose=NO,head_=pth('M78 58q4 -38 42 -38t42 38z','#E3D2A4',sk('#B99F63',2))+ell(120,59,66,10,'#E3D2A4',sk('#B99F63',2))+box(79,48,82,7,2,'#8A6B3A')+cir(120,20,4,'#B99F63'),held=lin('M0 8L4 -6',BRUN,8)+pth('M0 -8l10 1L24 -44q-14 -2 -18 6z',STEEL,sk(CL,1.5)),mr=('throw',1.6,-18,38),front=lin('M92 140L146 188','#6E452C',5),P_=''.join(at(x,y,A(pth('M0 0Q-34 -14 -52 14Q-22 24 0 0z',c,sk('#1E9468',2))+lin('M0 0Q-26 0 -46 13','#1E9468',2),'rot',2.2,-6,6,d=d)) for x,y,c,d in((244,84,GREEN,0),(246,130,'#5CCB8F',.5),(244,176,GREEN,1)))+pth('M-8 214Q10 176 26 214zM10 214Q30 186 44 214z',GREEN))
# --- Sports, suite ----------------------------------------------------------------
roule=lambda y=205,h=22:ell(120,y,6,h,NAVY,sk(CL,2))
PED=dict(fl=('my',.7,0,-9),fr=('my',.7,-9,0))
act('velo','Vélo','Robot à vélo','ça monte un peu, là','open','grin',r=(172,160),l=(68,160),**PED,torso=('rot',.7,-3,3),head=('rot',1.4,-3,3),head_=pth('M72 62Q74 22 120 20Q166 22 168 62Q120 46 72 62z',RED)+lin('M100 28q-8 12 -8 26M120 24v28M140 28q8 12 8 26','#fff',5),P_=roule(196,26)+lin('M120 172V190',CL,6)+lin('M72 160Q96 168 120 166Q144 168 168 160',NAVY,6)+cir(120,166,9,'#FFE27A',sk(CL,3))+wind())
act('trottinette','Trottinette','Robot en trottinette','cheveux au vent, enfin presque','happy','smile',r=(173,153),l=(67,153),torso=('mx',1.6,-3,3),head=('rot',1.6,-4,4),fl=('rot',.9,-22,10),P_=lin('M120 154V204','#8794C2',7)+lin('M74 152H166',NAVY,7)+box(66,147,12,10,4,'accent')+box(162,147,12,10,4,'accent')+box(100,205,40,8,4,GREEN)+roule(210,11)+wind(.7))
act('patiner','Patiner','Robot qui patine','une grande courbe sur la glace','happy','smile',css=BAS,r=(192,148),l=(48,148),hop=('mx',3.2,-16,16),torso=('rot',3.2,-9,9),mr=('rot',3.2,-10,10),ml=('rot',3.2,-10,10),fr=('rot',1.6,0,-16),head_=lin('M58 66Q120 46 182 66','#4E6FB8',12)+cir(56,92,12,'#fff',sk(STEEL,2))+cir(184,92,12,'#fff',sk(STEEL,2)),back=ell(120,216,118,14,'#D5ECFB')+lin('M40 214Q90 222 130 214T206 218','#fff',3),front=pth('M94 134q26 12 52 0v9q-26 12 -52 0z','#4E6FB8')+box(134,140,11,30,3,'#4E6FB8'))
prise=lambda x,y,c:pth(f'M{x-9} {y}q0 -9 9 -9t9 9q0 7 -9 7t-9 -7z',c)
act('escalade','Escalade','Robot qui grimpe','la prise verte, puis la bleue','open','o',r=(182,112),l=(60,126),css=BAS,pose={'eyes':'translateY(-5px)'},hop=('my',2.4,6,-10),mr=('rot',2.4,-8,6),ml=('rot',2.4,-6,8),fr=('rot',2.4,-18,10),fl=('rot',2.4,16,-8),back=clip(box(4,-14,232,240,0,'#D9C3A5')+lin('M4 60L100 20L236 70M60 226L110 130M236 150L180 226','#C4AB88',3)+''.join(prise(*q_) for q_ in((26,40,RED),(60,112,GREEN),(186,98,SKY),(214,36,GOLD),(30,170,VIO),(206,176,GREEN),(150,6,RED),(80,10,GOLD),(216,130,'accent')))+lin('M120 -14V140','#33406B',4)),front=lin('M90 178h60','#33406B',8)+cir(120,178,6,GOLD))
raquette=lin('M0 6V-6',BRUN,8)+cir(0,-24,19,RED,sk('#B93A30',2.5))+box(-9,-10,18,5,1,BRUN)
cote('ping-pong','Ping-pong','Robot pongiste','ping… pong… ping…',box(150,176,90,8,2,'#2F7FB5')+lin('M150 176h90','#fff',2.5)+lin('M172 184v32M226 184v32',CL,5)+box(196,160,4,17,1,'#fff',sk(STEEL,1.5))+A(A(cir(168,150,6,'#fff',sk(ORANGE,3)),'mx',.9,-4,56),'my',.45,0,-26),held=raquette,mr=('rot',.9,-16,12),look=('mx',.9,-3,9))
quille=pth('M-6 0Q-12 -16 -4 -28Q-8 -42 0 -42T4 -28Q12 -16 6 0z','#fff',sk(STEEL,2))+lin('M-4 -29h8',RED,3)
cote('bowling','Bowling','Robot au bowling','strike !',''.join(at(x,212,A(quille,'domino',2.6,0,a),k) for x,a,k in((186,30,1),(202,-24,1.1),(218,34,1)))+at(180,200,A(cir(0,0,14,NAVY)+cir(-4,-6,2,'#fff')+cir(2,-7,2,'#fff')+cir(-1,-1,2,'#fff'),'passe',2.6,-34,60,d=.3,e='linear')),'happy','laugh',mr=('rot',2.6,22,-20))
act('baseball','Baseball','Robot au bâton','elle est partie très loin','angry','side',r=(166,122),l=(76,170),shift=-20,pose=NO,head_=casquette('#4E6FB8','#33406B',T(120,54,'R','#fff',22)),held=lin('M-4 10L4 -10','#6E452C',7)+pth('M1 -8l8 3L28 -50q-4 -12 -13 -5z','#D9A05B',sk('#A9713F',2)),mr=('throw',1.8,-30,46),P_=at(204,110,A(cir(0,0,8,'#fff',sk(STEEL,2))+lin('M-4 -6q4 6 0 12M4 -6q-4 6 0 12',RED,1.8),'passe',1.8,34,-20,d=1.3,e='linear')))
act('plongee','Plongée','Robot plongeur','bonjour les poissons','open','o',css=BAS,r=(190,144),l=(50,144),hop=('my',3,-6,6),torso=('rot',3,-6,6),mr=('rot',1.5,-16,14),ml=('rot',1.5,16,-14),fl=('rot',.8,-14,14),fr=('rot',.8,14,-14),head_=f'<path fill="{SKY}" fill-opacity=".35" stroke="{GOLD}" stroke-width="6" d="M88 70h64a14 14 0 0 1 14 14v14a14 14 0 0 1 -14 14H88a14 14 0 0 1 -14 -14V84a14 14 0 0 1 14 -14z"/>'+lin('M170 112h12q8 0 8 -10V34',ORANGE,8),back=clip(box(-4,-14,250,240,0,'#8FD3F2')+pth('M-4 206q30 -12 60 0t60 0t60 0t70 0V230H-4z','#E9D29B')+''.join(at(x,204,A(lin('M0 0q-8 -14 0 -26t0 -24',c,6),'rot',2.4,-7,7,d=d)) for x,c,d in((26,GREEN,0),(40,'#1E9468',.6),(214,PINK,.3)))),P_=''.join(at(192,30,A(cir(0,0,5,'none',sk('#fff',2.5)),'drift',2.1,6+i*3,-40,d=i*.7)) for i in range(3))+at(40,60,A(fish,'passe',5,-60,70,e='linear'),1.1)+at(206,176,A(fish.replace(ORANGE,VIO),'mx',3,-8,10),.9))
act('karate','Karaté','Robot karatéka','la planche n\'a rien vu venir','angry','open',r=(168,170),l=(66,164),pose={'torso':'rotate(3deg)'},shift=-24,mr=('throw',2.2,-46,10),head_=lin('M60 68Q120 50 180 68',RED,12)+cir(120,59,5,'#fff')+A(lin('M60 70L42 84M60 70L40 70',RED,7),'rot',.8,-8,8,(60,70)),front=pth('M96 134L120 166L144 134','none',sk('#DCE4F7',10))+lin('M86 180H154',NAVY,9)+lin('M118 180l-8 18M124 180l8 18',NAVY,6),P_=box(152,190,14,26,2,CL)+box(222,190,14,26,2,CL)+A(box(152,180,42,10,2,WOOD,sk(BRUN,2)),'rot',2.2,0,24,(154,188))+A(box(194,180,42,10,2,WOOD,sk(BRUN,2)),'rot',2.2,0,-24,(234,188))+A(lin('M194 166v-12M178 168l-7 -9M210 168l7 -9','accent',4.5),'op',2.2,0,1))
act('snowboard','Planche à neige','Robot en planche à neige','virage à gauche, poudreuse à droite','none','grin',css=BAS,r=(192,142),l=(48,152),hop=('mx',2.4,-12,12),torso=('rot',2.4,-11,11),mr=('rot',2.4,-12,12),ml=('rot',2.4,-12,12),pose=NO,head_=bonnet+box(70,74,100,36,17,ORANGE,sk('#fff',4))+lin('M86 84l12 -4M106 98l26 -10','#FFE27A',4),back=clip(pth('M-6 178Q70 170 246 214V230H-6z','#EAF3FC')+pth('M-6 200Q100 196 246 222V230H-6z','#fff')),torso_=box(66,208,108,11,6,VIO,sk('#fff',2)),P_=''.join(at(x,212,A(cir(0,0,6,'#fff',sk('#D5E4F5',1.5)),'smoke',.9,dx,-24,d=d)) for x,dx,d in((62,-22,0),(74,-14,.3),(178,20,.6))))
# --- Musique et arts, suite --------------------------------------------------------
act('violon','Violon','Robot violoniste','une corde un peu sensible','closed','smile',r=(174,150),l=(84,128),pose={'head':'rotate(-7deg)'},head=('rot',2.4,-3,3),front=f'<g transform="rotate(-38 112 150)">'+lin('M74 150H40',BRUN,8)+box(28,143,14,14,4,BRUN)+pth('M74 150q0 -18 16 -17q12 1 16 7q6 -10 22 -9q20 2 20 19t-20 19q-16 1 -22 -9q-4 6 -16 7q-16 1 -16 -17z','#C9713A',sk('#8A4722',2.5))+lin('M36 147H136M36 153H136','#FFE3B0',1.6)+'</g>',held=A(lin('M-54 22L22 -40','#6E452C',4)+lin('M-50 27L25 -34','#fff',2),'mx',1.2,-8,10),mr=('mx',1.2,-4,5),P_=up(NT))
act('accordeon','Accordéon','Robot accordéoniste','une valse sur le trottoir','happy','grin',r=(172,172),l=(68,172),mr=('mx',1.4,-6,6),ml=('mx',1.4,6,-6),head=('rot',1.4,-5,5),head_=ell(116,52,48,14,'#33406B')+cir(116,38,4,'#33406B'),pose=NO,front=A(pth('M88 150'+''.join(f'l4 {5 if i%2 else -5}' for i in range(16))+'V192'+''.join(f'l-4 {5 if i%2 else -5}' for i in range(16))+'z',RED,sk('#8E2F27',2))+lin('M100 150v44M112 150v44M124 150v44M136 150v44','#8E2F27',2),'sc',1.4,.94,1.05,(120,171))+box(68,146,22,52,5,NAVY)+box(150,146,22,52,5,NAVY)+''.join(cir(79,156+i*11,3,'#fff') for i in range(4))+''.join(box(154,152+i*8,14,5,1,'#fff') for i in range(5)),P_=up(NT))
devant('xylophone','Xylophone','Robot au xylophone','do, ré, mi… oups',''.join(box(46+i*21,166,17,44-i*4,4,c,sk('#fff',2)) for i,c in enumerate((RED,ORANGE,GOLD,GREEN,SKY,'#4E6FB8',VIO)))+lin('M42 178H196',NAVY,3)+up(NT),'happy','grin',r=(171,159),l=(69,159),held=lin('M0 0L-14 14',BRUN,4)+cir(-16,16,6,RED),heldl=lin('M0 0L14 14',BRUN,4)+cir(16,16,6,SKY),mr=('rot',.5,-16,8),ml=('rot',.5,-8,16))
act('saxophone','Saxophone','Robot saxophoniste','du jazz, tard le soir','none','kiss',r=(146,172),l=(104,150),head_=shades,pose={'head':'rotate(4deg)'},head=('rot',1.8,-5,4),torso=('rot',1.8,-4,4),front=lin('M122 122Q134 126 132 144L126 182Q126 204 146 202Q164 198 162 176',GOLD,12)+pth('M150 176h26l5 -14h-34z',GOLD,sk('#EE9328',2))+''.join(cir(130.5-i*1.3,150+i*11,3,'#EE9328') for i in range(4)),P_=up(NT))
act('chef-orchestre','Chef d\'orchestre','Robot chef d\'orchestre','et… tous ensemble !','closed','grin',r=(190,132),l=(50,132),mr=('rot',1,-24,16),ml=('rot',1,24,-16),head=('rot',1,-6,6),held=lin('M0 0L22 -36','#fff',4)+cir(0,2,4,BRUN),front=pth('M96 134h48l-10 58h-28z','#fff',sk(STEEL,1.5))+pth('M96 134L112 192H84zM144 134L128 192H156z',NAVY)+pth('M120 146l-12 -7v14zM120 146l12 -7v14z',NAVY),P_=up(NT,1.8))
cote('poterie','Poterie','Robot potier','ça devait être un bol',box(188,194,24,22,3,'#8A5A3C')+ell(200,192,38,7,CL,sk(NAVY,2))+at(200,190,A(pth('M-14 0Q-32 -20 -16 -38Q-10 -46 -14 -54H14Q10 -46 16 -38Q32 -20 14 0z','#C9713A',sk('#8A4722',2.5))+lin('M-21 -14Q0 -8 21 -14M-19 -30Q0 -24 19 -30','#E3A077',3),'sc',1.2,1,1.06)),'open','tongue',r=(188,160),mr=('my',1.2,-4,5),pose={'eyes':'translate(6px,5px)'})
masque=lambda c,h:pth('M-20 -22Q0 -14 20 -22Q24 18 0 26Q-24 18 -20 -22z',c,sk('#fff',2.5)+RJ)+(lin('M-11 -5q4 -5 8 0M3 -5q4 -5 8 0M-9 8q9 9 18 0',NAVY,3.2) if h else lin('M-11 -7l8 3M11 -7l-8 3M-9 14q9 -9 18 0',NAVY,3.2))
act('theatre','Théâtre','Robot au théâtre','tantôt rire, tantôt pleurer','closed','smile',r=(184,140),l=(56,140),held=at(6,-22,masque(GOLD,1)),heldl=at(-6,-22,masque(SKY,0)),mr=('my',2.4,0,-10),ml=('my',2.4,-10,0),head=('rot',2.4,-7,7),back=clip(pan_rideau(-98)+pan_rideau(214)))
grue=pth('M-4 6L-34 -20L2 -8z',SKY,sk('#fff',1.8)+RJ)+pth('M-4 6L2 -8L34 -26L12 8z','#7FB9E6',sk('#fff',1.8)+RJ)+pth('M-22 14L-4 0L12 8L4 16z','#3A7FB5',sk('#fff',1.8)+RJ)+pth('M12 8L26 4L36 12L24 10z',SKY,sk('#fff',1.8)+RJ)
act('origami','Origami','Robot qui plie une grue','un pli, puis un autre','open','smile',r=(148,180),l=(92,180),pose=LOOKDOWN,mr=('rot',1.6,-5,5),ml=('rot',1.6,5,-5),P_=at(120,166,A(grue,'rot',1.6,-5,7),1.15)+at(204,60,A(grue,'my',2.6,-6,8),.7)+at(32,50,A(grue.replace(SKY,PINK).replace('#7FB9E6','#F9C9D4').replace('#3A7FB5','#D9758A'),'my',2.2,8,-6),.6))
devant('coudre','Coudre','Robot qui coud','un point à la fois',box(66,196,108,12,4,NAVY)+pth('M150 196V160q0 -10 -10 -10H88q-8 0 -8 8v14h16v-6h32v30z','#4E9AD4',sk('#fff',2)+RJ)+cir(158,164,9,GOLD,sk('#EE9328',2))+A(lin('M88 172v18',STEEL,3.5),'my',.3,0,6)+A(pth('M58 190h70v8H58z',PINK)+lin('M62 194h62','#fff',2,'stroke-dasharray="5 4"'),'mx',1.8,5,-5)+cir(112,150,4,RED)+lin('M112 150Q100 140 88 172',RED,1.6),'open','tongue',r=(168,180),l=(72,184),mr=('rot',.6,-6,6))
# --- Loisirs, suite -----------------------------------------------------------------
act('yoyo','Yoyo','Robot au yoyo','descend, remonte, recommence','open','smile',r=(188,140),l=(62,178),shift=-20,look=('my',1.4,-3,8),pose={'eyes':'translateX(6px)'},P_=A(lin('M169 142V198',CL,2.2),'eq',1.4,.12,1,(169,142))+at(169,200,A(cir(0,0,14,'accent',sk('#fff',2))+cir(0,0,6,GOLD)+lin('M0 -12v5','#fff',2.5),'my',1.4,-46,0)))
cote('telescope','Observer les étoiles','Robot à la lunette astronomique','celle-là n\'est pas sur la carte',lin('M190 150L170 214M190 150L212 214M190 150V214',BRUN,5)+f'<g transform="rotate(-38 190 142)">'+box(156,131,44,22,4,'#4E6FB8',sk(NAVY,2))+box(198,126,32,32,4,'#7F9BDB',sk(NAVY,2))+box(146,135,12,14,3,GOLD)+'</g>'+''.join(A(at(x,y,STAR,k),'op',t,.15,1) for x,y,k,t in((214,24,1,1.6),(182,14,.6,2.2),(232,62,.5,1.3),(160,40,.5,1.9))),'open','o',r=(168,168),pose={'eyes':'translate(6px,-4px)'})
carteaj=lambda s_,c:box(-12,-38,24,36,3,'#fff',sk(STEEL,1.8))+at(0,-20,s_,.75)+cir(-7,-32,2,c)+cir(7,-8,2,c)
trefle=cir(0,-6,6,NAVY)+cir(-6,2,6,NAVY)+cir(6,2,6,NAVY)+pth('M0 0l4 12h-8z',NAVY)
act('cartes','Jouer aux cartes','Robot qui joue aux cartes','visage impassible… ou presque','half','flat',r=(152,176),l=(88,176),look=('look',4,-6,6),head=('rot',4,-2,3),P_=at(120,192,A(''.join(at(0,0,at(0,-6,carteaj(g,c)),1,a) for g,c,a in((HEARTP,RED,-32),(trefle,NAVY,-10),(pth('M0 -11L8 0L0 11L-8 0z',RED),RED,12),(STAR,GOLD,34))),'rot',2.4,-3,3),1.15))
pantin=lambda c:cir(0,0,9,'#F0B98A',sk('#C98B5C',2))+pth('M-10 -4L0 -22L10 -4z',c)+box(-8,10,16,20,4,c)+lin('M-8 14L-18 24M8 14L18 24M-4 30v14M4 30v14','#C98B5C',4)+cir(-3,0,1.4,NAVY)+cir(3,0,1.4,NAVY)
act('marionnettes','Marionnettes','Robot marionnettiste','tout tient à un fil','happy','smile',r=(190,132),l=(50,132),mr=('rot',1.4,-6,6),ml=('rot',1.4,6,-6),P_=''.join(lin(f'M{x-14} 130H{x+14}',BRUN,5)+A(lin(f'M{x} 130V152M{x-12} 130L{x-18} 184M{x+12} 130L{x+18} 184',STEEL,1.5)+at(x,162,pantin(c)),'rot',1.4,a,-a,(x,130)) for x,c,a in((208,RED,-7),(32,GREEN,7))))
act('balancoire','Balançoire','Robot à la balançoire','plus haut !','happy','laugh',css=BAS+'\n@ .rbt-a-hop{animation:rbt-k-rot 2.6s ease-in-out infinite;--a:-11deg;--b:11deg;transform-box:view-box;transform-origin:120px -14px}\n@keyframes rbt-k-rot{'+KF['rot']+'}',r=(172,124),l=(68,124),fl=('rot',2.6,-24,24),fr=('rot',2.6,-24,24),torso_=box(66,190,108,9,3,WOOD,sk(BRUN,2)),front=lin('M172 194V-60M68 194V-60','#C99A3B',4.5))
cote('billard','Billard','Robot au billard','la huit dans le coin… en théorie',box(146,164,100,14,4,BRUN)+box(146,158,100,9,2,'#1E9468')+lin('M166 178v36M230 178v36',BRUN,8)+''.join(cir(x,y,6.5,c,sk('#fff',1.2)) for x,y,c in((212,151,RED),(225,151,GOLD),(218.5,140,VIO)))+A(cir(170,151,6.5,'#fff',sk(STEEL,1.5)),'mx',2,0,28),'half','side',r=(184,150),held=lin('M-40 6L14 -2','#D9A05B',5)+lin('M10 -1.5l6 -1','#4E9AD4',5),mr=('mx',2,-8,4))
act('petit-train','Petit train','Robot et son petit train','tchou tchou, il fait le tour','star','smile',r=(166,176),l=(74,176),pose=LOOKDOWN,look=('mx',5,-9,9),P_=lin('M-4 212H244M-4 218H244',CL,3)+lin('M8 215h224',BRUN,7,'stroke-dasharray="4 13"')+at(110,198,A(box(-54,-10,26,18,3,SKY,sk('#fff',1.5))+box(-24,-10,26,18,3,GOLD,sk('#fff',1.5))+box(6,-8,34,16,4,RED,sk('#fff',1.5))+box(6,-20,14,14,2,RED,sk('#fff',1.5))+box(28,-18,7,11,1,NAVY)+lin('M-28 2h4M2 2h4',NAVY,3)+''.join(cir(x,11,5,NAVY)+cir(x,11,1.8,'#fff') for x in(-48,-34,-18,-4,14,32))+at(32,-22,A(cir(0,0,5,STEEL),'smoke',1.2,-14,-22)),'passe',6,-130,160,e='linear')))
de_=lambda p,c:box(-15,-15,30,30,6,c,sk('#fff',2))+''.join(cir(x*7.5,y*7.5,3.2,'#fff') for x,y in p)
act('des','Lancer les dés','Robot qui lance les dés','un double six, s\'il vous plaît','open','grin',r=(180,150),l=(62,176),shift=-34,mr=('throw',1.9,-20,20),pose={'eyes':'translate(6px,4px)'},P_=at(178,190,A(de_(((-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)),RED),'rot',1.9,-16,14))+at(216,176,A(at(0,0,A(de_(((-1,-1),(0,0),(1,1),(1,-1),(-1,1)),SKY),'spin',1.9,0,360)),'my',.95,-22,14))+ell(196,212,42,5,CL,'opacity=".3"'))
def dgt(a,x=0): return f'<g transform="translate({x} 0) rotate({a})">'+box(-4.5,-27,9,24,4.5,'shell','stroke="#EE9328" stroke-width="2"')+'</g>'
KF['etf']='0%,30%{transform:translate(46px,-44px) scale(.3);opacity:0}36%{opacity:1}58%{transform:translate(-120px,58px);opacity:1}66%,to{transform:translate(-160px,80px) scale(.4);opacity:0}'
KF_W='0%,to{transform:translate(-14px,6px) rotate(16deg) scale(.82)}30%{transform:translate(-4px,18px) rotate(4deg) scale(.82)}60%{transform:translate(12px,8px) rotate(-18deg) scale(.82)}80%{transform:translate(8px,8px) rotate(-10deg) scale(.82)}'
# --- Gourmandises, suite -------------------------------------------------------------
def miamm(id,la,ti,de,g,**k): act(id,la,ti,de,'happy','laugh',P_=g,**_fus(dict(r=HR,l=HL,mouth=('sc',.6,.6,1.1),head=('rot',1.6,-4,4)),k))
miamm('hamburger','Hamburger','Robot et son hamburger','plus haut que la bouche',at(120,184,A(pth('M-34 -10Q-34 -34 0 -34T34 -10z','#E0A458',sk('#B07A3A',2))+''.join(cir(x,y,1.6,'#FFF3DC') for x,y in((-14,-22),(0,-27),(13,-21),(-4,-17),(22,-15)))+box(-37,-10,74,6,3,GREEN)+box(-34,-5,68,6,2,RED)+pth('M-36 1H36L22 9L12 2L-4 9L-16 2z',GOLD)+box(-34,4,68,9,4,'#6E452C')+box(-33,13,66,11,5,'#E0A458',sk('#B07A3A',2)),'my',1.6,0,-4)))
miamm('pasteque','Pastèque','Robot qui croque une pastèque','et on compte les pépins',at(120,176,A(pth('M-42 -10H42A42 38 0 0 1 -42 -10z',GREEN)+pth('M-37 -10H37A37 32 0 0 1 -37 -10z','#fff')+pth('M-33 -10H33A33 27 0 0 1 -33 -10z','#FF6B5E')+''.join(ell(x,y,1.8,3,NAVY) for x,y in((-16,-2),(-4,4),(8,-3),(18,2),(4,12),(-9,11))),'rot',1.6,-4,4))+''.join(at(x,136,A(ell(0,0,2,3,NAVY),'drift',1.6,s*26,-22,d=d),1.2) for x,s,d in((160,1,0),(80,-1,.8))))
act('barbe-a-papa','Barbe à papa','Robot à la fête foraine','un nuage, mais en sucre','star','laugh',r=(186,144),l=(62,178),shift=-16,mouth=('sc',.7,.6,1.1),mr=('rot',2.4,-6,6),head=('rot',2.4,-4,5),held=lin('M0 22V-14','#fff',5)+lin('M0 22V-14',STEEL,1.5)+''.join(cir(x,y,r_,c) for x,y,r_,c in((0,-26,17,PINK),(-14,-34,14,'#F9C9D4'),(14,-36,15,PINK),(-6,-50,15,'#F9C9D4'),(10,-54,12,PINK)))+lin('M-12 -30q10 6 22 -2M-10 -46q8 6 18 0','#fff',2.5),P_=up(at(0,0,HEARTP,.7),2.8,((30,80,1),(46,44,.7))))
act('chocolat-chaud','Chocolat chaud','Robot et son chocolat chaud','avec trois guimauves, minimum','closed','smile',r=HR,l=HL,head=('rot',3,-4,4),head_=BLUSH,front=pth('M88 138q32 14 64 0v11q-32 14 -64 0z',RED)+box(136,144,13,30,3,RED),P_=box(88,162,64,44,9,'#4E6FB8',sk('#fff',2.5))+lin('M152 172q18 0 16 12t-18 12','#4E6FB8',7)+ell(120,163,31,7,'#6E452C')+''.join(box(x,y,14,10,3,'#fff',sk(STEEL,1.2)) for x,y in((98,155),(114,152),(130,156)))+at(120,188,HEARTP,.9)+''.join(at(x,140,A(lin('M0 0q-5 -6 0 -12t0 -10',STEEL,3.5),'drift',2.6,0,-16,d=d)) for x,d in((60,0),(182,1.3))))
donut=f'<path fill="#E0A458" fill-rule="evenodd" d="M-26 0a26 26 0 1 0 52 0a26 26 0 1 0 -52 0zM-8 0a8 8 0 1 1 16 0a8 8 0 1 1 -16 0z"/><path fill="{PINK}" fill-rule="evenodd" d="M-23 0q0 -23 23 -23t23 23q-1 10 -8 9q-3 9 -10 7q-8 6 -13 0q-9 2 -9 -6q-6 0 -6 -10zM-9 0a9 9 0 1 1 18 0a9 9 0 1 1 -18 0z"/>'+''.join(lin(f'M{x} {y}l{a} {b}',c,3) for x,y,a,b,c in((-15,-8,4,-3,SKY),(-3,-17,5,1,GOLD),(11,-12,3,4,GREEN),(14,2,0,5,'#fff'),(-15,5,4,2,VIO)))
act('donut','Beigne','Robot et sa beigne','le trou ne compte pas','star','laugh',r=(158,166),l=(62,178),mouth=('sc',.6,.6,1.1),mr=('rot',1.2,-4,14),head=('rot',1.2,-3,5),held=at(4,-14,donut,.95),P_=''.join(at(x,y,A(donut,'my',t,-5,6),k) for x,y,k,t in((30,60,.6,2.2),(210,44,.7,1.8))))
act('sucette','Sucette','Robot et sa sucette','elle durera bien l\'après-midi','happy','tongue',r=(172,134),l=(62,178),mr=('rot',1.6,-6,8),head=('rot',1.6,-3,6),held=lin('M0 18V-8','#fff',5)+lin('M0 18V-8',STEEL,1.5)+at(0,-26,A(cir(0,0,20,RED,sk('#fff',2))+lin('M0 0a4 4 0 0 1 8 0a8 8 0 0 1 -16 0a12 12 0 0 1 24 0a15 15 0 0 1 -26 9','#fff',3.5),'spin',5,0,360)))
frite=lambda x,y,a:box(-3.5,-14,7,28,2,'#F2C14E',sk('#D9A02E',1.2)).replace('/>',f' transform="translate({x} {y}) rotate({a})"/>')
devant('poutine','Poutine','Robot et sa poutine','frites, fromage en grains, sauce brune',''.join(frite(*q_) for q_ in((92,168,-34),(104,162,-12),(116,160,8),(128,161,-8),(140,164,20),(150,169,40),(110,168,30)))+pth('M84 172q8 -14 22 -8q14 -10 26 0q16 -6 24 8q-6 8 -12 3q-8 10 -16 2q-8 8 -18 0q-10 8 -26 -5z','#8A4B22')+''.join(box(x,y,11,9,4,'#FFF6DE',sk('#E3CF9B',1.2)) for x,y in((96,160),(113,164),(130,158),(142,167),(104,170)))+pth('M78 176h84l-9 32H87z','#fff',sk(RED,3)+RJ)+lin('M88 192h64',RED,6)+''.join(at(x,132,A(lin('M0 0q-5 -6 0 -12t0 -10',STEEL,3.5),'drift',2.2,0,-20,d=d)) for x,d in((58,0),(184,1.1))),'star','laugh',mouth=('sc',.7,.6,1.1))
miamm('taco','Taco','Robot et son taco','penche la tête, pas le taco',at(120,182,A(pth('M-40 14A40 40 0 0 1 40 14z','#E8B04A')+''.join(cir(x,y,8,c) for x,y,c in((-28,-10,GREEN),(-15,-21,RED),(0,-26,GREEN),(15,-21,GOLD),(28,-10,GREEN)))+pth('M-38 18A36 36 0 0 1 38 18z','#F2C96B',sk('#C99A3B',2.5)+RJ)+''.join(cir(x,y,2,'#C99A3B') for x,y in((-16,6),(0,-4),(14,7),(2,11))),'rot',1.6,-6,6)),head=('rot',1.6,10,16))
act('oeuf-au-plat','Œuf au plat','Robot qui fait sauter un œuf','et hop, côté soleil','open','o',r=(182,164),l=(62,178),shift=-34,look=('my',1.4,5,-7),pose={'eyes':'translateX(6px)'},mr=('rot',1.4,-8,8),P_=lin('M152 170H186',NAVY,8)+pth('M180 166h60q-2 16 -18 16h-24q-16 0 -18 -16z',NAVY)+A(at(210,160,pth('M-22 2q-4 -9 8 -10q8 -8 20 -2q18 -2 17 8q0 8 -16 7q-24 4 -29 -3z','#fff',sk(STEEL,1.8))+ell(1,-4,8,6,GOLD,sk('#EE9328',1.5))),'my',1.4,0,-70)+''.join(at(x,196,A(flame(0,14,.7),'sc',.6,.9,1.1)) for x in(198,222)))
# --- Nature et météo, suite ------------------------------------------------------------
act('etoile-filante','Étoile filante','Robot qui voit une étoile filante','vite, un vœu !','star','wow',r=(166,130),l=(74,130),pose={'eyes':'translateY(-4px)'},head=('rot',3,-5,3),back=stars,P_=at(200,20,A(lin('M10 -10L58 -40','#FFE27A',5)+lin('M4 -14L40 -38','#fff',3)+at(0,0,STAR,1.5),'etf',3)))
act('pelleter','Pelleter la neige','Robot qui pellette la neige','il en retombe déjà','angry','zig',r=(172,176),l=(120,168),shift=-24,pose=NO,head_=bonnet,mr=('rot',1.4,-14,10),ml=('rot',1.4,-8,8),torso=('rot',1.4,-4,5),front=pth('M94 134q26 12 52 0v10q-26 12 -52 0z',RED),held=lin('M-44 -26L18 18',BRUN,5)+f'<g transform="translate(26 24) rotate(36)">'+box(-12,-13,28,26,4,SKY,sk(NAVY,2))+pth('M-12 -10q12 -16 28 0z','#fff',sk('#D5E4F5',1.5))+'</g>',P_=pth('M150 216q6 -26 30 -24q14 -22 36 -8q20 -2 26 32z','#fff',sk('#D5E4F5',2.5))+''.join(at(x,0,A(cir(0,0,q_,'#D5E4F5'),'fall',t,-6,205,d=d)) for x,q_,t,d in((20,4,5,0),(56,3,6,2),(150,3.5,5.5,3.4),(196,4,5,1.2),(226,3,6.5,4))))
act('tornade','Tornade','Robot dans la tornade','accroche-toi !','spiral','wow',css=BAS+'\n@ .rbt-spi{animation:rbt-k-spin 1s linear infinite;--b:360deg}\n@keyframes rbt-k-spin{to{transform:rotate(var(--b))}}',r=(192,128),l=(48,172),hop=('mx',1.1,-14,14),torso=('rot',1.1,-16,16),mr=('rot',.6,-14,14),ml=('rot',.6,14,-14),back=''.join(A(ell(120,214-i*27,30+i*11,9+i*1.2,'none',sk('#B4C1E6',7)),'mx',.8+i*.07,-9,9,d=i*.1) for i in range(8)),P_=at(28,70,A(at(0,0,pth('M-16 4L0 -10L16 4z',RED)+box(-12,4,24,16,1,CREME)),'spin',2.6,0,360))+at(212,60,A(at(0,0,leaf(GREEN),1.4),'spin',1.6,0,360)))
cote('planter','Planter un arbre','Robot qui plante un arbre','rendez-vous dans vingt ans',pth('M158 214q40 -18 80 0z','#8A5A3C')+A(lin('M198 206V166','#4FA36A',5)+pth('M198 180q-22 2 -24 -16q20 -4 24 16zM198 172q20 0 24 -18q-20 -2 -24 18zM198 166q-10 -16 0 -26q10 10 0 26z',GREEN,sk('#1E9468',1.5)),'sc',3,.55,1.05,(198,206))+''.join(at(x,146,A(pth(TEAR,'#8CCBF2'),'drift',1.5,0,34,d=d),1.2) for x,d in((176,0),(186,.5),(170,1))),'happy',r=(184,144),held=pth('M-4 -8h22v18H-2z',SKY,sk(NAVY,2)+RJ)+lin('M18 -2l12 8M-4 -4q-10 4 -4 12',SKY,4))
fleur=lambda c:lin('M0 0V26','#4FA36A',3.5)+''.join(cir(7*math.cos(i*1.2566),7*math.sin(i*1.2566),5.5,c) for i in range(5)).replace('cx="7.0"','cx="7"')+cir(0,0,4.5,GOLD)
act('bouquet','Bouquet','Robot qui offre un bouquet','c\'est pour toi','happy','smile',r=(134,172),l=(106,172),head_=BLUSH,head=('rot',2.8,-6,6),torso=('rot',2.8,-3,3),P_=A(''.join(at(x,y,fleur(c),1.15,a) for x,y,a,c in((96,150,-26,PINK),(110,140,-10,'accent'),(128,139,8,VIO),(144,149,24,SKY),(120,152,0,'#fff')))+pth('M94 168H146L128 210H112z',CREME,sk('#D9A05B',2.5)+RJ)+lin('M106 194h28',RED,6),'rot',2.8,-4,4,(120,206)))
champi=lambda c:pth('M-7 0Q-9 -14 -6 -20H6Q9 -14 7 0z','#FFF6DE',sk('#E3CF9B',2))+pth('M-20 -18Q-18 -40 0 -40T20 -18Q0 -12 -20 -18z',c,sk(BRUN,2))
cote('champignons','Champignons','Robot à la cueillette','celui-là, on le laisse',pth('M152 214q44 -14 92 0z','#5E8F5A')+at(180,208,A(champi('#B9804F'),'rot',2.4,-4,4),1.05)+at(222,210,A(champi('#D9A05B'),'rot',2,4,-4),.8)+at(202,206,A(champi('#8A5A3C'),'rot',2.8,-3,3),.65)+at(196,132,A(feuille_erable,'drift',4,20,60)),'open','smile',l=(66,180),heldl=pth('M-16 2h32l-5 20h-22z','#C08A55',sk('#6E452C',2)+RJ)+lin('M-14 2q14 -26 28 0','#6E452C',3),pose={'eyes':'translate(6px,5px)'})
act('feuilles-mortes','Feuilles mortes','Robot sous les feuilles mortes','elles choisissent toujours la terrasse','open','flat',r=(178,170),l=(137,162),shift=-26,look=('my',2.4,-5,4),mr=('rot',1.4,-10,10),torso=('rot',1.4,-3,3),held=lin('M-30 -44L16 26',BRUN,5)+lin('M4 34L30 18M4 34l2 12M10 30l2 12M17 26l3 12M24 22l3 11M30 18l3 10',GREEN,3.5),P_=''.join(at(x,y,feuille_erable.replace('#E5533D',c),k,a) for x,y,k,a,c in((204,208,1,20,'#E5533D'),(222,204,1.1,-30,ORANGE),(214,192,.9,70,GOLD),(232,212,.9,10,'#C95A45'),(190,212,.8,-60,GOLD)))+''.join(at(x,0,A(at(0,0,feuille_erable.replace('#E5533D',c),.8),'fall',t,dx,205,d=d)) for x,c,t,dx,d in((30,ORANGE,5,16,0),(70,GOLD,6,-14,2),(176,'#E5533D',5.5,20,3.5),(220,ORANGE,4.8,-12,1.2))))
cote('volcan','Volcan','Robot devant un volcan','il ronfle un peu fort',pth('M150 214L184 142H216L246 214z','#7A5A4E',sk('#5A3F36',2.5)+RJ)+pth('M182 142h36l4 12q-6 10 -10 0q-4 20 -10 4q-4 10 -10 0q-6 8 -14 -4z','#FF6B5E')+''.join(at(200,136,A(cir(0,0,q_,c),'smoke',1.5,dx,-70,d=d)) for q_,c,dx,d in((8,GOLD,-26,0),(6,RED,20,.4),(7,ORANGE,-4,.8),(5,GOLD,32,1.15))),'open','o',r=(166,124),l=(74,124),mr=None,torso=('mx',.2,-1,1))
def bac(x,c): return box(x-15,176,30,38,4,c,sk(NAVY,2))+box(x-18,170,36,8,3,c,sk(NAVY,2))+at(x,196,lin('M-7 3a8 8 0 0 1 4 -10M7 3a8 8 0 0 1 -9 6M3 -8a8 8 0 0 1 5 7','#fff',2.8))
cote('recycler','Recycler','Robot qui trie ses déchets','le verre avec le verre',bac(178,SKY)+bac(219,GREEN)+at(178,150,A(box(-7,-9,14,18,2,'#fff',sk(STEEL,2)),'my',1.8,-24,12))+at(219,150,A(pth('M-3 -14h6v7q5 3 5 8v11H-8V1q0 -5 5 -8z','#8FE0BE',sk('#1E9468',1.8)),'my',1.8,12,-24)),'happy')
# --- Quotidien, suite ---------------------------------------------------------------
act('douche','Douche','Robot sous la douche','le concert du matin','closed','laugh',r=(172,114),l=(68,114),mouth=('sc',.9,.6,1.1),mr=('rot',.6,-8,8),ml=('rot',.6,8,-8),head=('rot',1.8,-5,5),head_=''.join(cir(x,y,q_,'#fff',sk('#CFE3F5',1.5)) for x,y,q_ in((92,54,11),(108,46,13),(127,44,14),(145,52,12),(118,56,10))),P_=lin('M240 6H186Q176 6 176 14',CL,7)+pth('M158 26a18 12 0 0 1 36 0z',CL)+drops(((164,32),(176,30),(188,32),(170,60),(184,64),(160,84),(194,92)),1)+''.join(at(x,y,A(bub(7),'drift',2.6,6,-34,d=d)) for x,y,d in((40,150,0),(58,190,.9),(204,190,1.7))))
cote('lessive','Lessive','Robot qui fait sa lessive','il manquera une chaussette',box(162,144,76,72,7,'#fff',sk(CL,3))+lin('M164 160h72',CL,2.5)+cir(174,152,3.5,'accent')+cir(184,152,3.5,GREEN)+box(208,149,22,6,3,'#E4E9F7')+cir(200,188,22,'#BFE3FF',sk(CL,5))+at(200,188,A(pth('M-13 -4q8 -10 16 -2q8 -6 10 4q-4 12 -14 10q-12 2 -12 -12z',PINK)+pth('M-4 4l12 -2l2 10q-8 4 -14 -2z',GOLD),'spin',1.3,0,360))+''.join(at(x,136,A(bub(6),'drift',2.2,s*8,-40,d=d)) for x,s,d in((176,-1,0),(200,1,.7),(222,1,1.4))),'open')
fer=pth('M-30 8Q-28 -10 -4 -10H20V8z',SKY,sk(NAVY,2)+RJ)+box(-31,8,53,5,2,STEEL)+lin('M-8 -10q0 -12 14 -12h10v12',NAVY,5)
act('repasser','Repasser','Robot qui repasse','un pli de fait, deux de défaits','half','flat',r=(172,164),l=(80,182),mr=('mx',2,-9,9),pose=LOOKDOWN,look=('mx',2,-5,5),P_=box(32,186,176,10,5,'#E4E9F7',sk(CL,2.5))+lin('M70 196L150 216M170 196L90 216',CL,5)+pth('M52 180h60l6 -6v12H52z',PINK)+A(at(150,172,fer,.95),'mx',2,-24,20)+''.join(at(x,150,A(cir(0,0,6,STEEL),'smoke',1.6,4,-26,d=d)) for x,d in((176,0),(186,.8))))
devant('vaisselle','Vaisselle','Robot qui fait la vaisselle','qui essuie, au fait ?',at(120,164,A(cir(0,0,24,'#fff',sk(STEEL,2.5))+cir(0,0,15,'none',sk('#DCE4F7',2.5)),'rot',1.2,-10,10))+box(66,184,108,24,5,CL,sk(NAVY,2))+''.join(cir(x,y,q_,'#fff','opacity=".95" stroke="#CFE3F5" stroke-width="1.5"') for x,y,q_ in((78,184,9),(94,180,8),(108,185,9),(126,182,8),(142,185,10),(160,182,8)))+''.join(at(x,150,A(bub(6),'drift',2.4,5,-40,d=d)) for x,d in((52,0),(190,.8),(200,1.6))),'open','side',mr=('rot',.8,-10,8),r=(152,170),l=(92,174))
act('aspirateur','Aspirateur','Robot qui passe l\'aspirateur','il a mangé une chaussette','happy','o',r=(182,156),l=(62,178),shift=-30,mr=('mx',1.4,-6,6),torso=('mx',1.4,-2,2),held=A(lin('M-8 -12L30 44',CL,6)+box(18,42,36,10,4,'accent'),'mx',1.4,0,0),P_=pth('M10 214v-20q0 -14 16 -14h14q14 0 14 14v20z','accent',sk('#D9483C',2))+cir(20,214,6,NAVY)+cir(44,214,6,NAVY)+lin('M34 180Q30 120 60 150T118 168',NAVY,5)+''.join(at(x,208,A(cir(0,0,3,STEEL),'drift',1,-22,0,d=d)) for x,d in((232,0),(238,.35),(228,.7)))) 
panier=lambda :lin('M150 146h12l12 48h54l9 -36h-70',CL,5)+lin('M178 158l5 36M194 158l2 36M210 158l-1 36M170 176h64',CL,2.5)+cir(182,206,6,NAVY)+cir(222,206,6,NAVY)
cote('courses','Faire les courses','Robot au supermarché','juste du lait, avait-il dit',''.join((at(182,150,baguette,.75,-10),box(194,128,20,32,3,'#fff',sk(SKY,2.5))+T(204,150,'lait',SKY,8.5),at(224,148,pomme,.65),at(176,158,cir(0,0,9,ORANGE))))+panier(),'open','side',mr=('mx',1,-2,2),fr=('rot',1,-12,12),fl=('rot',1,12,-12))
act('se-coiffer','Se coiffer','Robot qui se coiffe','une mèche résiste','wink','side',r=(168,120),l=(62,176),mr=('rot',1.4,-10,8),head=('rot',1.4,2,-5),pose=NO,held=box(-26,-30,34,9,4,VIO)+lin('M-22 -21v8M-15 -21v8M-8 -21v8M-1 -21v8',VIO,3)+lin('M6 -26L2 0',VIO,7),head_=pth('M76 60Q78 26 122 26Q166 28 166 62Q146 44 122 48Q98 44 76 60z',BRUN)+A(lin('M118 30Q112 10 128 2',BRUN,6),'rot',.7,-14,14,(118,30)))
cote('miroir','Se regarder','Robot devant son miroir','oh, bonjour toi',ell(204,112,34,52,'#D9A02E')+ell(204,112,28,46,'#DCEEFB')+lin('M190 84L206 72M190 98L222 76','#fff',4)+at(204,122,mini,1.35)+lin('M204 164V212M184 214h40','#D9A02E',7),'wink','grin',r=(184,130),mr=('rot',1.4,-10,12),look=('look',3,0,4))
act('bricoler','Bricoler','Robot qui bricole une étagère','il reste toujours une vis','open','tongue',r=(184,138),l=(62,178),shift=-36,mr=('throw',1.1,-24,20),pose={'eyes':'translateX(6px)'},held=lin('M0 10V-20',BRUN,6)+box(-16,-34,30,14,3,CL,sk(NAVY,2)),P_=box(162,112,76,8,2,WOOD,sk(BRUN,2))+box(162,204,76,8,2,WOOD,sk(BRUN,2))+box(162,112,8,102,2,WOOD,sk(BRUN,2))+box(230,112,8,102,2,WOOD,sk(BRUN,2))+A(box(168,158,64,8,2,WOOD,sk(BRUN,2)),'rot',1.1,0,5,(170,162))+at(200,152,cir(0,0,9,'#C9713A')+pth('M0 -8q-10 -14 -2 -22q8 8 2 22z',GREEN))+at(214,200,ecrou,1))
act('canape','Canapé','Robot sur le canapé','encore un épisode','half','smile',sit=True,r=(170,186),l=(66,186),back=box(18,118,204,90,22,'#7F6BC9')+box(26,128,90,60,12,'#9382D8')+box(124,128,90,60,12,'#9382D8'),held=at(4,-6,box(-6,-18,12,26,3,NAVY,sk(CL,1.5))+cir(0,-12,2.5,RED)),P_=box(6,152,34,58,14,'#6D59B8')+box(200,152,34,58,14,'#6D59B8')+box(16,208,14,10,2,BRUN)+box(210,208,14,10,2,BRUN),look=('look',5,-4,4),head=('rot',5,3,8))
act('valise','Faire sa valise','Robot qui ferme sa valise','si on s\'assoit dessus, ça passe','angry','zig',r=(168,168),l=(72,168),hop=('my',.9,-7,1),css='\n@ .rbt-shadow{opacity:0}',P_=A(box(56,178,128,38,8,'accent',sk('#D9483C',2.5))+lin('M60 192h120','#D9483C',3)+box(84,186,12,12,2,GOLD)+box(144,186,12,12,2,GOLD)+pth('M60 192q-14 2 -16 14q10 2 14 -4z',SKY)+pth('M180 192q16 0 18 16q-12 0 -18 -8z',GREEN),'eq',.9,1.08,.94,(120,216)))
# --- Émotions et gestes, suite --------------------------------------------------------
act('soulage','Soulagé','Robot soulagé','ouf…','closed','smile',r=(136,162),l=(62,178),head=('rot',3,-3,5),torso=('sc',3,1.03,.97),mr=('rot',3,-3,4),P_=at(176,112,A(cloudb.replace('class="rbt-prop-f"','fill="#C3CFEE"'),'drift',3,24,-18),.7))
act('gene','Gêné','Robot gêné','petit rire, grosse goutte','happy','zig',r=(158,106),l=(62,178),head_=BLUSH+A(pth('M168 58q12 16 0 22q-12 -6 0 -22z','#8CCBF2'),'my',1.8,-2,8),mr=('rot',.7,-5,5),head=('rot',1.4,3,8))
act('determine','Déterminé','Robot déterminé','cette fois, c\'est la bonne','angry','flat',r=(172,166),l=(68,166),pose={'torso':'rotate(-2deg)'},mr=('my',.8,0,-5),ml=('my',.8,0,-5),head_=lin('M58 70Q120 52 182 70',RED,11)+A(lin('M180 70l20 8M180 70l18 18',RED,7),'rot',.6,-10,10,(180,70)),back=A(flame(60,196,2.3)+flame(180,196,2.3)+flame(120,150,2.6),'op',.8,.55,.95))
act('concentre','Concentré','Robot concentré','ne pas déranger','half','tongue',r=(180,106),l=(60,106),mr=('rot',1.6,-3,4),ml=('rot',1.6,3,-4),head=('rot',3.2,-1,2),P_=''.join(A(lin(d,'prop',4.5),'op',1.6,.2,1,d=d_) for d,d_ in(('M30 74l16 6M30 104h16M34 132l14 -6',0),('M210 74l-16 6M210 104h-16M206 132l-14 -6',.8))))
act('epuise','Épuisé','Robot épuisé','plus une goutte d\'énergie','closed','tongue',sit=True,r=(174,192),l=(66,192),pose={'torso':'translateY(15px) rotate(-6deg)','head':'translateY(6px) rotate(-10deg)','ant':'rotate(40deg)'},torso=('sc',1.6,1,1.05),P_=drops(((52,60),(192,56),(206,92)),2.1))
act('sceptique','Sceptique','Robot sceptique','mouais…','half','side',r=(142,140),l=(112,172),pose={'head':'rotate(6deg)'},head=('rot',3.6,-3,5),mr=('rot',2.4,-4,4),look=('look',3.6,-6,6),head_=A(lin('M130 68L152 62','#2B2140',6),'my',3.6,2,-7)+lin('M88 72h22','#2B2140',6),P_=at(204,56,A(T(0,0,'mouais',CL,15),'op',3.6,0,1)))
act('curieux','Curieux','Robot curieux','c\'est quoi, ça ?','puppy','o',r=(182,170),l=(62,174),shift=-34,pose={'torso':'rotate(6deg)','head':'rotate(6deg)'},head=('rot',2.4,-3,7),P_=box(176,168,52,46,4,'#C08A55',sk('#6E452C',2.5))+lin('M202 168v46','#6E452C',2.5)+A(box(170,160,64,11,3,'#D9A05B',sk('#6E452C',2.5)),'rot',1.2,0,-9,(232,170))+A(at(202,140,T(0,0,'?','accent',30)),'my',1.2,2,-9))
act('impatient','Impatient','Robot impatient','ça vient ?','half','zig',r=(140,166),l=(98,172),fr=('rot',.35,0,-20),torso=('my',.7,0,-1),look=('look',2,-6,6),head=('rot',1.4,-3,3),P_=cir(204,56,23,'#fff',sk(NAVY,4))+lin('M204 56V46',NAVY,3.5)+A(lin('M204 56V40','accent',3),'spin',1.4,0,360,(204,56))+lin('M170 210l8 -4M172 220h9','accent',4))
act('clin-oeil','Clin d\'œil','Robot qui fait un clin d\'œil','entre nous','wink','side',r=(182,126),l=(62,176),pose={'head':'rotate(-5deg)'},held=dgt(-22)+dgt(24),head=('rot',2,-4,5),mr=('rot',2,-10,8),P_=A(at(178,72,STAR,1.2),'flash',2,o=(178,72)))
act('compter','Compter','Robot qui compte','un, deux, trois…','open','open',r=(186,136),l=(62,178),shift=-20,look=('mx',3,-4,4),head=('my',1,0,3),mr=('my',1,0,-5),mouth=('sc',1,.6,1),P_=''.join(A(cir(202,62,25,c,sk('#fff',3))+T(202,75,n,'#fff',36),'tiers',3,d=d,e='linear') for n,c,d in(('1','accent',0),('2',SKY,2),('3',GREEN,1))))
act('croiser-les-doigts','Croiser les doigts','Robot qui croise les doigts','pourvu que ça passe','closed','zig',r=(184,126),l=(56,126),mr=('rot',.4,-2,2),ml=('rot',.4,2,-2),torso=('mx',.3,-.8,.8),held=dgt(-20,5)+dgt(20,-5),heldl=dgt(20,-5)+dgt(-20,5),P_=''.join(A(at(x,40,STAR,.8),'op',1.8,.1,1,d=d) for x,d in((30,0),(210,.9))))
# --- Fêtes, suite -----------------------------------------------------------------------
kdo=lambda c,r_:box(-28,-26,56,42,4,c)+box(-6,-26,12,42,0,r_)
act('cadeau','Ouvrir un cadeau','Robot qui ouvre un cadeau','ce n\'est pas une chaussette !','star','wow',r=HR,l=HL,hop=('my',1.2,0,-5),head=('rot',1.2,-4,4),P_=at(120,192,A(box(-33,-38,66,14,4,'#D9483C')+box(-6,-38,12,14,0,GOLD)+lin('M0 -38q-20 -16 -16 -2q4 6 16 2q20 -16 16 -2q-4 6 -16 2',GOLD,5),'rot',2.4,0,-24,(-33,-26))+kdo('accent',GOLD),1)+''.join(at(120,160,A(at(0,0,g,.9),'smoke',2.4,dx,-70,d=d)) for g,dx,d in((STAR,-60,0),(HEARTP,62,.6),(STAR,34,1.2),(HEARTP,-34,1.8))))
oeufp=lambda c,d:pth('M0 -16q12 6 12 18t-12 12t-12 -12t12 -18z',c,sk('#fff',2))+lin('M-10 2l5 -4l5 4l5 -4l5 4',d,3)
act('paques','Pâques','Robot en lapin de Pâques','ils sont cachés… pas très bien','happy','grin',r=(172,176),l=(68,176),pose=NO,hop=('my',.9,0,-9),head_=''.join(A(pth(f'M{x-9} 62Q{x-17} 8 {x} -4Q{x+17} 8 {x+9} 62z','#fff',sk(STEEL,2))+pth(f'M{x-4} 54Q{x-8} 18 {x} 10Q{x+8} 18 {x+4} 54z',PINK),'rot',.9,-5*s,6*s,(x,62)) for x,s in((98,-1),(142,1)))+BLUSH,P_=''.join(at(x,y,oeufp(c,d),k,a) for x,y,c,d,k,a in((24,202,SKY,'#fff',1,-10),(48,206,GOLD,RED,.8,12),(196,204,PINK,VIO,.95,-8),(220,202,GREEN,'#fff',1.05,14)))+pth('M2 216l5 -12l5 12l5 -14l5 14l5 -10l5 10M178 216l5 -12l5 12l5 -14l5 14l5 -10l5 10',GREEN))
act('saint-valentin','Saint-Valentin','Robot amoureux','une lettre, un ballon, un cœur qui bat','happy','kiss',r=(186,140),l=(72,170),head_=BLUSH,mr=('rot',2.4,-4,5),head=('rot',2.4,-6,4),held=lin('M0 0Q6 -30 10 -56',STEEL,2)+at(10,-72,A(HEARTP,'sc',1.2,.95,1.08),1.9),heldl=at(-2,-6,box(-17,-12,34,24,3,'#fff',sk(PINK,2.5))+lin('M-15 -10L0 3L15 -10',PINK,2.5)+at(0,2,HEARTP,.6)),P_=up(HEARTP,2.8,((24,84,.8),(40,40,.6))))
act('poisson-avril','Poisson d\'avril','Robot victime d\'un poisson d\'avril','pourquoi tout le monde rit ?','open','side',r=(180,172),l=(60,172),look=('look',2.4,-8,8),head=('rot',2.4,-6,6),shift=-14,torso_=A(at(176,166,fish.replace(ORANGE,SKY),2),'rot',.8,-12,12,(160,166)),P_=''.join(at(x,y,A(T(0,0,'hi hi',CL,14),'drift',2.2,s*4,-22,d=d)) for x,y,s,d in((34,90,-1,0),(210,70,1,.7),(214,118,1,1.4))))
act('nouvel-an','Nouvel An','Robot qui fête la nouvelle année','cinq, quatre, trois… bonne année !','star','laugh',r=(188,134),l=(60,176),mr=('rot',1.2,-8,8),hop=('my',1.2,0,-5),pose=NO,head_=pth('M96 58L120 -2L144 58z',VIO)+lin('M103 40l34 0M110 22l20 0',GOLD,5)+cir(120,-2,6,GOLD),held=pth('M-7 -28H7L4 -8H-4z','#FFE9B8',sk(STEEL,2))+lin('M0 -8V6M-6 8H6',STEEL,3),P_=boom(34,46,RED,0)+boom(208,34,SKY,.8)+boom(30,130,GOLD,1.6)+conf(3))
act('pinata','Piñata','Robot face à la piñata','un peu plus à droite… non, l\'autre droite','none','grin',r=(178,132),l=(66,170),shift=-34,mr=('throw',1.6,-34,30),head=('rot',1.6,-5,6),head_=box(62,76,116,30,9,RED)+A(lin('M176 90l20 8M176 90l18 18',RED,7),'rot',.6,-10,10,(176,90)),held=lin('M-4 12L16 -36',GOLD,6)+lin('M-1 4l8 0M4 -8l8 0M9 -20l8 0',RED,3),P_=A(lin('M204 -60V34',CL,2.5)+pth('M204 26L212 50L238 44L220 64L234 88L208 78L196 100L190 76L164 78L182 60L168 38L194 48z','accent',sk('#fff',2)+RJ)+cir(202,63,11,GOLD)+lin('M160 80l-4 8M236 90l4 8M196 102v10M240 42l6 -4',VIO,4),'rot',1.6,-9,9,(204,-60))+''.join(at(x,106,A(box(-5,-3,10,6,2,c),'fall',1.8,dx,96,d=d)) for x,c,dx,d in((190,GREEN,-8,0),(204,SKY,4,.6),(218,GOLD,12,1.2))))
act('traineau','Traîneau','Robot en traîneau','livraison en cours','happy','laugh',css=BAS,r=(174,150),l=(66,150),sit=True,hop=('rot',1.6,-3,3),pose=NO,head_=pth('M72 60Q80 14 128 12Q170 20 190 52Q172 38 158 42L168 60z','#D9483C')+box(66,53,108,13,6,'#fff',sk(STEEL,1.5))+cir(192,56,9,'#fff',sk(STEEL,1.5)),back=stars+at(48,164,box(-20,-24,40,40,3,GREEN)+box(-4,-24,8,40,0,GOLD)),P_=A(pth('M30 164q6 16 22 16h112q22 0 28 -22l10 0q0 48 -34 48H62q-30 0 -32 -42z','#D9483C',sk(GOLD,3)+RJ)+lin('M28 218H186q26 0 30 -20M70 206v12M160 206v12',GOLD,5),'my',1.6,0,-3))
# --- Voyages, suite -----------------------------------------------------------------------
act('moto','Moto','Robot à moto','le vent, la route, le phare','open','grin',r=(182,154),l=(58,154),torso=('my',.24,0,-1.5),head_=f'<path fill="{NAVY}" stroke="{CL}" stroke-width="2.5" fill-rule="evenodd" d="M97 38h46a48 44 0 0 1 46 46v22a34 34 0 0 1 -34 34H85a34 34 0 0 1 -34 -34V84a48 44 0 0 1 46 -46zM88 68a18 18 0 0 0 -18 18v14a18 18 0 0 0 18 18h64a18 18 0 0 0 18 -18V86a18 18 0 0 0 -18 -18z"/>'+pth('M112 39h16v28h-16z','accent'),pose=NO,P_=ell(120,200,13,24,NAVY,sk(CL,3))+lin('M104 166v36M136 166v36',CL,6)+lin('M56 154Q90 166 120 160T184 154',NAVY,8)+pth('M94 158h52l-8 26h-36z','accent',sk('#D9483C',2)+RJ)+A(cir(120,170,11,'#FFE27A',sk('#fff',3)),'op',.6,.7,1)+wind(.5))
act('sous-marin','Sous-marin','Robot en sous-marin','tout au fond, il y a un câble','open','smile',css=BAS,r=(166,134),l=(74,134),hop=('my',3,-26,-20),look=('look',4,-7,7),back=clip(box(-4,-14,250,240,0,'#2F6FA8')+pth('M-4 212q30 -10 60 0t60 0t60 0t70 0V230H-4z','#24567F')),P_=A(pth('M38 128q82 26 164 0q22 8 22 38q0 42 -52 42H68q-52 0 -52 -42q0 -30 22 -38z',GOLD,sk('#EE9328',3))+''.join(cir(x,176,13,'#BFE3FF',sk('#EE9328',4)) for x in(66,120,174))+lin('M198 126V18h16',GOLD,9)+box(210,10,14,16,3,'#BFE3FF',sk('#EE9328',3)),'my',3,-3,3)+''.join(at(16,170,A(cir(0,0,5,'none',sk('#fff',2.5)),'drift',2.2,-6+i*4,-60,d=i*.7)) for i in range(3)))
act('montagnes-russes','Montagnes russes','Robot dans les montagnes russes','les mains en l\'air !','happy','laugh',css=BAS+'\n@ .rbt-a-hop{animation:rbt-k-wagon 2.6s ease-in-out infinite}\n@keyframes rbt-k-wagon{'+KF_W+'}',r=(182,108),l=(58,108),mr=('rot',.5,-8,8),ml=('rot',.5,8,-8),back=clip(lin('M-20 140Q60 236 130 196T260 130','#8794C2',7)+lin('M-20 154Q60 250 130 210T260 144','#A9B5DA',4)+lin('M30 196V230M80 218V230M150 200V230M200 172V230','#A9B5DA',5)),front=pth('M72 164H168L160 206H80z','accent',sk('#D9483C',2.5)+RJ)+lin('M84 178h72','#fff',5)+cir(92,210,7,NAVY)+cir(148,210,7,NAVY),P_=wind(.6))
palmier=lambda x,s:lin(f'M{x} 216Q{x+s*10} 160 {x+s*4} 96',BRUN,9)+''.join(at(x+s*4,96,pth('M0 0Q24 -20 46 4Q22 -4 0 0z',GREEN,sk('#1E9468',1.5)),1,a) for a in(-150,-100,-40,10,60,130))
act('hamac','Hamac','Robot dans un hamac','la réunion ? Quelle réunion ?','closed','smile',css=BAS+'\n@ .rbt-a-hop{animation:rbt-k-hamac 3.4s ease-in-out infinite;transform-box:view-box;transform-origin:120px 90px}\n@keyframes rbt-k-hamac{0%,to{transform:translateY(8px) rotate(-5deg) scale(.86)}50%{transform:translateY(8px) rotate(5deg) scale(.86)}}',r=(178,110),l=(62,110),pose={'head':'rotate(8deg)'},back=palmier(18,1)+palmier(222,-1),front=pth('M20 124Q120 256 220 124Q204 214 120 214T20 124z','#fff',sk(STEEL,2))+pth('M40 152Q120 244 200 152L192 170Q120 238 48 170z',SKY)+lin('M20 124L-10 96M220 124L250 96',BRUN,3.5),P_=at(206,40,A(cir(0,0,15,GOLD,sk('#EE9328',2)),'sc',3,.95,1.08)))
act('tapis-volant','Tapis volant','Robot sur un tapis volant','prochaine escale : la lune','star','smile',css=BAS,r=(188,152),l=(52,152),sit=True,hop=('my',2.4,-16,-28),torso=('rot',2.4,-3,3),mr=('rot',2.4,-8,8),ml=('rot',2.4,8,-8),back=stars+cir(204,30,16,'#FFE27A')+at(34,60,nuage('#C3CFEE'),.8),torso_='',front='',P_=A(pth('M34 200Q76 184 120 200T206 200L196 220Q160 210 120 220T44 220z','#8E3946',sk(GOLD,3)+RJ)+lin('M58 206Q90 196 120 208T184 206',GOLD,3)+lin('M34 200l-10 4M39 210l-10 4M206 200l10 4M201 210l10 4',GOLD,4),'my',2.4,-14,-26))
act('boussole','Boussole','Robot qui consulte sa boussole','le nord est… par là-bas','open','side',r=HR,l=HL,pose=LOOKDOWN,look=('look',4,-7,7),head=('rot',4,-5,5),P_=cir(120,182,30,GOLD,sk('#EE9328',3))+cir(120,182,23,'#fff')+T(120,170,'N',RED,11)+T(120,203,'S',NAVY,10)+T(103,186,'O',NAVY,10)+T(137,186,'E',NAVY,10)+at(120,182,A(pth('M0 -17L5 0H-5z',RED)+pth('M0 17L5 0H-5z',NAVY),'rot',2.2,-38,52))+cir(120,182,3,GOLD)+box(114,144,12,10,4,'#EE9328'))
act('fusee','Fusée','Robot dans sa fusée','cinq, quatre, trois… oups, déjà','star','grin',css=BAS,r=(174,140),l=(66,140),hop=('my',.3,-19,-22),back=stars+planet,torso_=pth('M48 128Q44 200 78 208H162Q196 200 192 128z',STEEL),P_=A(pth('M44 146Q120 172 196 146Q194 188 166 200H74Q46 188 44 146z','#fff',sk(STEEL,2.5)+RJ)+pth('M46 162L18 204L56 194zM194 162L222 204L184 194z','accent')+cir(120,180,12,SKY,sk(CL,4)),'my',.3,0,-3)+''.join(at(x,200,A(pth('M-10 0h20q0 16 -10 28q-10 -12 -10 -28z','accent')+pth('M-5 0h10q0 9 -5 16q-5 -7 -5 -16z',GOLD),'eq',.25,.8,1.15)) for x in(92,120,148)))

# --- Une exclusivité de plus pour le robot et le chat
act('danse-robot','Danse du robot','Robot qui danse le robot','des gestes carrés, évidemment','open','flat',r=(192,150),l=(48,150),css='\n@ .rbt-a-hop{animation:rbt-k-carre 2.4s linear infinite}\n@keyframes rbt-k-carre{0%,20%,to{transform:translateX(-10px)}25%,45%{transform:translateX(0)}50%,70%{transform:translateX(10px)}75%,95%{transform:translateX(0)}}\n@ .rbt-a-ar{animation:rbt-k-brasd 2.4s linear infinite}\n@ .rbt-a-al{animation:rbt-k-brasg 2.4s linear infinite}\n@keyframes rbt-k-brasd{0%,20%,to{transform:rotate(-90deg)}25%,45%{transform:none}50%,70%{transform:rotate(90deg)}75%,95%{transform:none}}\n@keyframes rbt-k-brasg{0%,20%,to{transform:rotate(-90deg)}25%,45%{transform:none}50%,70%{transform:rotate(90deg)}75%,95%{transform:none}}\n@ .rbt-a-head{animation:rbt-k-carret 1.2s linear infinite}\n@keyframes rbt-k-carret{0%,40%,to{transform:rotate(-8deg)}50%,90%{transform:rotate(8deg)}}',torso=('rot',30,0,0),P_=up(NT,1.8))
act('poisson-rouge','Poisson rouge','Chat et poisson rouge','il regarde, c\'est tout. Promis','open','smile',r=(176,168),l=(64,180),shift=-36,pose={'eyes':'translate(6px,4px)'},head=('rot',3,3,8),look=('mx',3,-4,5),P_=box(160,204,76,10,3,WOOD,sk(BRUN,2))+cir(198,170,34,'#CDEBFA','opacity=".75" stroke="#8794C2" stroke-width="3"')+pth('M166 160Q198 152 230 160A34 34 0 1 1 166 160z','#8FD3F2','opacity=".8"')+lin('M180 200q-6 -12 0 -20M216 198q6 -10 0 -18',GREEN,4)+A(at(198,176,fish,1),'mx',3,-12,12)+at(204,160,A(cir(0,0,3,'none',sk('#fff',2)),'drift',1.8,3,-22)))

KF['balaye']='0%,30%,to{transform:none}48%,90%{transform:translate(var(--a),6px) rotate(var(--b))}'
UNIT['balaye']='px'
KF['ouvreporte']='0%,20%,to{transform:none}45%,85%{transform:scaleX(.14)}'
# --- Docker -----------------------------------------------------------------------
AZ='#2F7FD0'; AW='#E08A2E'
def ct(c,t='',w=44,h=28,z=11): return boite(-w/2,-h/2,w,h,c)+(box(-w/2+4,-7,w-8,14,2,c)+T(0,4,t,'#fff',z) if t else '')
def pod(c,m='M-4 3q4 4 8 0'): return box(-15,-11,30,22,11,c,sk('#fff',2))+cir(-5,-2,2,NAVY)+cir(5,-2,2,NAVY)+lin(m,NAVY,1.8)
TRISTE='M-4 5q4 -4 8 0'
def couche(y,c,t=''): return pth(f'M164 {y}L200 {y-13}L236 {y}L200 {y+13}z',c,sk('#fff',2)+RJ)
def serie(g,o=(0,0),t=3.6,pas=.3): return ''.join(A(x,'pop',t,o=p,d=(t-i*pas) if i else 0) for i,(x,p) in enumerate(g))
def etiq(t,c,w=46,z=12): return pth(f'M{-w/2-9} 0L{-w/2} -11H{w/2}V11H{-w/2}z',c,sk('#fff',2)+RJ)+cir(-w/2-1,0,2.5,'#fff')+T(2,4.5,t,'#fff',z)
def ligne_(x,y,t,c,z=11): return TL(x,y,t,c,z)
cote('docker-image','Image Docker','Robot et les couches d\'une image','une couche après l\'autre',serie([(couche(202-i*20,c),(200,202-i*20)) for i,c in enumerate((SKY,GREEN,GOLD,'accent',VIO))],t=4))
devant('docker-build','Construire une image','Robot qui sort une image du four','cuisson : quarante secondes, sans cache',box(62,146,116,64,8,CL,sk(NAVY,2.5))+box(72,162,96,42,5,'#2B2140')+A(box(72,162,96,42,5,ORANGE,'opacity=".7"'),'op',1.2,.4,1)+at(120,184,A(ct(SKY,'',50,26),'my',1.2,1,-3))+''.join(cir(x,154,3,c) for x,c in((76,'accent'),(88,GOLD),(100,GREEN)))+at(56,128,A(cir(0,0,7,STEEL),'smoke',2,-6,-34))+at(184,128,A(cir(0,0,7,STEEL),'smoke',2,6,-34,d=1)),'happy',pose=NO,head_=pth('M84 60V42q-20 -4 -12 -22q8 -14 24 -8q10 -16 24 -14q16 -2 24 14q18 -6 24 8q8 18 -12 22V60z','#fff',sk(STEEL,2.5)+RJ))
ecran('docker-dockerfile','Dockerfile','Robot qui lit un Dockerfile','la recette de l\'image',''.join(A(TL(162,36+i*17,a,c,10.5)+lin(f'M{x} {32.5+i*17}H{y}',STEEL,3.5),'sx',4,.03,1,(162,32+i*17),d=-i*.25) for i,(a,c,x,y) in enumerate((('FROM',AZ,196,226),('COPY',GREEN,197,216),('RUN','#D9483C',188,228),('CMD',VIO,190,212)))))
cote('docker-run','Lancer un conteneur','Robot qui lance un conteneur','et il part en courant',at(200,184,A(ct(SKY,'',54,32)+pth('M-6 -9L10 0L-6 9z','#fff')+A(lin('M-12 16l-6 13h8',NAVY,4.5),'rot',.4,-22,22,(-12,16))+A(lin('M12 16l6 13h8',NAVY,4.5),'rot',.4,22,-22,(12,16)),'mx',1.6,-8,12))+wind(.5).replace('M16 84','M158 150').replace('M8 126','M150 170').replace('M18 172','M160 190'),'happy','grin')
cote('docker-stop','Arrêter un conteneur','Robot qui arrête un conteneur','dix secondes pour sortir proprement',at(202,190,A(ct(STEEL,'',58,38),'sc',2.8,1,1.03))+lin('M190 187q4 4 8 0M206 187q4 4 8 0',NAVY,3)+''.join(at(208+i*8,160,A(T(0,0,'z',CL,18),'drift',2.6,8,-34,d=i*.9)) for i in range(3)),'half','flat',held=at(8,-20,pth('M-7 -17H7L17 -7V7L7 17H-7L-17 7V-7z',RED,sk('#fff',2.5))+T(0,4,'stop','#fff',10.5)))
cote('docker-exec','Entrer dans un conteneur','Robot qui entre dans un conteneur','juste pour regarder, promis',boite(160,140,78,74,SKY)+box(178,154,42,60,2,'#1E2943')+TL(184,178,'&gt;_','#9BE3C0',18)+A(box(178,154,42,60,2,'#7FB9E6',sk(NAVY,2))+cir(212,186,3,GOLD),'ouvreporte',3.2,o=(178,184)),'open','o',mr=('rot',3.2,-6,12))
act('docker-compose','Docker Compose','Robot qui dirige ses conteneurs','web, api et base jouent ensemble','closed','grin',r=(188,130),l=(52,130),mr=('rot',1,-24,14),ml=('rot',1,24,-14),head=('rot',1,-5,5),held=lin('M0 0L20 -32',CREME,4)+cir(0,2,4,BRUN),P_=''.join(at(x,196,A(ct(c,t,50,30,12),'my',1,0,-8,d=d)) for x,c,t,d in((64,SKY,'web',0),(120,'accent','api',.33),(176,GREEN,'base',.66))))
cote('docker-volume','Volume','Robot et un volume persistant','le conteneur passe, les données restent',fut(200,176,56,30,GREEN)+T(200,202,'données','#fff',11)+at(200,138,A(ct(SKY,'',52,32),'op',3,1,.05))+lin('M200 156v12',CL,4,'stroke-dasharray="4 5"'),'happy')
cote('docker-port','Publier un port','Robot qui publie un port','8080 dehors, 80 dedans',boite(184,132,54,82,SKY)+cir(210,172,18,'#1E2943',sk('#fff',3))+T(210,177,'80','#fff',14)+A(lin('M146 172H176',NAVY,7)+box(172,162,16,20,3,GOLD,sk(NAVY,2)),'mx',2,-14,6)+T(196,120,'8080:80',CL,15))
cote('docker-reseau','Réseau de conteneurs','Robot qui relie deux conteneurs','ils s\'appellent par leur nom',at(204,60,ct(SKY,'web',56,32,13))+at(204,184,ct(GREEN,'db',56,32,13))+lin('M190 78Q168 122 190 166',NAVY,4)+lin('M218 78Q240 122 218 166',NAVY,4)+A(lin('M190 78Q168 122 190 166',GOLD,4,DASH),'dash2',2,100,0)+A(lin('M218 166Q240 122 218 78',GOLD,4,DASH),'dash2',2,100,0,d=1))
cote('docker-registre','Registre d\'images','Robot devant le registre d\'images','chaque image à sa place, ou presque',box(160,96,78,118,4,WOOD,sk(BRUN,3))+''.join(box(166,102+j*37,66,30,2,'#6E452C')+''.join(at(183+i*32,118+j*37,ct(c,'',26,20)) if not(j==1 and i==1) else at(183+i*32,118+j*37,A(ct(c,'',26,20),'mx',2.8,0,-4)) for i,c in enumerate(cs)) for j,cs in enumerate(((SKY,'accent'),(GREEN,GOLD),(VIO,SKY)))),'open','side')
nue=lambda x,y,k=1.2:at(x,y,nuage('#C3CFEE'),k)
cote('docker-push','Pousser une image','Robot qui pousse une image','vers le registre, couche par couche',nue(202,42)+at(202,186,A(ct('accent','',50,32),'my',2.2,4,-84))+lin('M168 170V108M160 118l8 -12l8 12',GREEN,5),'happy','grin',mr=('rot',2.2,14,-20))
cote('docker-pull','Tirer une image','Robot qui récupère une image','déjà là, déjà là, téléchargement…',nue(202,42)+at(202,186,A(ct(SKY,'',50,32),'my',2.2,-84,6))+lin('M168 106V168M160 158l8 12l8 -12',AZ,5),'open','o',look=('my',2.2,-6,4))
cote('docker-tag','Étiqueter une image','Robot qui étiquette une image','v1.4.2, clair et net',at(200,186,ct(SKY,'',70,44))+at(204,146,A(etiq('v1.4.2',GREEN,48,12),'rot',2.4,-8,8,(-24,0)))+lin('M176 148Q170 160 180 168',CL,2.5),'happy')
cote('docker-latest','Le tag latest','Robot qui se méfie de latest','laquelle, au juste ?',at(200,186,A(ct('accent','',70,44),'mx',.3,-1,1))+at(202,144,etiq('latest',RED,46,13))+''.join(at(x,106,A(T(0,0,'?',CL,24),'op',1.8,.1,1,d=d)) for x,d in((180,0),(202,.6),(224,1.2))),'half','zig')
cote('docker-multi-etape','Build multi-étapes','Robot qui allège une image','on garde le binaire, pas l\'atelier',at(200,58,ct(RED,'1,2 Go',74,52,15))+pth('M168 94h64l-20 26v12h-24v-12z','#DCE8FF',sk(CL,2.5)+RJ)+at(200,148,A(cir(0,0,5,GREEN),'drift',1.5,0,24))+at(200,192,A(ct(GREEN,'40 Mo',50,26,12),'sc',1.5,.94,1.06)),'happy','wow')
cote('docker-couches-cache','Cache des couches','Robot content de son cache','trois couches sur quatre déjà prêtes',''.join(couche(206-i*22,c) for i,c in enumerate((SKY,SKY,SKY)))+A(couche(140,GOLD),'my',2,-14,0)+''.join(at(200,206-i*22,ok(0,0,.6)) for i in range(3))+A(at(176,112,eclair,.8)+at(226,112,eclair,.8),'op',.7,.1,1),'star','grin')
cote('docker-prune','Faire le ménage','Robot qui balaie de vieux conteneurs','douze gigaoctets de libérés',''.join(at(x,y,A(ct(c,'',30,20),'balaye',2.4,24,40,d=d)) for x,y,c,d in((186,204,STEEL,0),(206,204,'accent',.1),(196,184,STEEL,.2)))+''.join(at(x,196,A(cir(0,0,6,'#D9C3A5'),'smoke',1.2,dx,-22,d=d)) for x,dx,d in((172,10,0),(180,18,.6))),'open','side',held=lin('M-6 -48L6 26',BRUN,5)+pth('M-4 24h20l8 24h-34z',GOLD,sk('#C98A1B',2)+RJ),mr=('rot',1.2,-14,14),pose={'eyes':'translate(6px,5px)'})
act('docker-image-lourde','Image trop lourde','Robot qui porte une image trop lourde','qui a mis tout un système là-dedans ?','angry','zig',r=(178,108),l=(62,108),torso=('mx',.16,-1.2,1.2),fl=('rot',.3,-4,4),fr=('rot',.3,4,-4),pose={'noant':1,'torso':'translateY(4px)','head':'translateY(10px)'},P_=A(at(120,33,ct(RED,'4,8 Go',150,56,26)),'my',.5,0,4)+drops(((44,112),(196,112)),1.2))
ecran('docker-ignore','Dockerignore','Robot qui trie ce qui entre dans l\'image','ça, ça reste dehors',''.join(TL(164,39+i*18,t,c,10)+(A(lin(f'M162 {35.5+i*18}H{e}',RED,3),'sx',3.6,.02,1,(162,35.5+i*18),d=-i*.2) if e else at(222,35+i*18,ok(0,0,.5))) for i,(t,c,e) in enumerate((('.git','#5B6A97',192),('.env','#5B6A97',194),('src/',NAVY,0),('tests/','#5B6A97',204)))),'open','flat')
cote('docker-sans-root','Sans root','Robot qui retire la couronne d\'un conteneur','pas besoin d\'être roi pour servir une page',at(200,190,ct(SKY,'app',62,42,15))+at(200,160,A(pth('M-20 0L-24 -24L-10 -12L0 -28L10 -12L24 -24L20 0z',GOLD,sk('#EE9328',2)+RJ),'my',2.8,0,-46))+at(226,140,A(croix(0,0,.8),'op',2.8,0,1)),mr=('rot',2.8,8,-20))
cote('docker-scan','Scanner une image','Robot qui scanne une image','deux critiques, douze moyennes',at(200,178,ct(SKY,'',76,60))+at(184,170,A(insecte,'rot',.6,-8,8),.6)+at(216,188,A(insecte,'rot',.7,8,-8),.6)+A(lin('M158 150H242',GREEN,4),'my',2.4,-4,60)+at(200,128,box(-34,-11,68,20,5,RED)+T(0,4,'2 CVE','#fff',13)),'open','wow')
cote('docker-signature','Signer une image','Robot qui signe une image','authentique, cachet faisant foi',at(200,190,ct(GREEN,'',74,44))+A(cir(200,190,15,GOLD,sk('#EE9328',2.5))+at(200,190,STAR.replace('#FFC93D','#fff'),.9),'pop',2.4,o=(200,190))+A(box(192,112,16,26,5,BRUN)+box(182,136,36,12,3,'#6E452C'),'my',2.4,-10,24),'happy')
act('docker-orphelin','Conteneur orphelin','Robot et un conteneur orphelin','personne ne se souvient de lui','puppy','frown',r=(180,164),l=(62,178),shift=-38,head=('rot',3,2,7),pose={'eyes':'translate(5px,4px)'},P_=at(202,190,A(ct(STEEL,'',54,40)+cir(-9,-4,2.8,NAVY)+cir(9,-4,2.8,NAVY)+lin('M-6 8q6 -6 12 0',NAVY,2.8),'rot',2.4,-3,3))+nue(202,104,.95)+drops(((186,122),(202,126),(218,122)),1.2))
cote('docker-multi-arch','Image multi-architecture','Robot et une image pour deux processeurs','la même, pour les deux puces',at(200,60,ct(VIO,'',62,38))+lin('M188 82L176 128M212 82L224 128',CL,4)+''.join(at(x,154,A(''.join(lin(f'M{k} -20V20M-20 {k}H20',GOLD,3) for k in(-9,0,9))+box(-15,-15,30,30,4,NAVY)+T(0,4,t,'#fff',10),'sc',1.6,a,b)) for x,t,a,b in((176,'amd',.94,1.05),(224,'arm',1.05,.94))))
# --- Kubernetes ----------------------------------------------------------------------
cote('k8s-pod','Pod','Robot qui ouvre un pod','deux conteneurs dans la même cosse',pth('M160 176Q200 128 240 168Q216 214 160 176z','#5CCB8F',sk('#1E9468',3)+RJ)+lin('M160 176q-8 -4 -10 -12','#1E9468',5)+at(188,172,A(ct(SKY,'',26,22),'my',1.2,0,-4))+at(215,168,A(ct('accent','',26,22),'my',1.2,-4,0)),'happy')
cote('k8s-deployment','Deployment','Robot qui déploie trois réplicas','trois demandés, trois livrés',serie([(at(200,y,pod(c),1.25),(200,y)) for y,c in((92,SKY),(130,SKY),(168,SKY))],t=4,pas=.4)+T(200,208,'3/3','#1E9468',20))
ecran('k8s-autoscaling','Mise à l\'échelle automatique','Robot devant l\'autoscaler','la charge monte, les pods aussi',lin('M164 98V28M164 98H230',STEEL,2.5)+A(lin('M166 90Q196 88 206 58T230 32','accent',4,DASH),'dash2',4,100,0)+''.join(A(at(x,88,pod(SKY),.55),'pop',4,o=(x,88),d=d) for x,d in((178,0),(197,3.3),(216,2.7))),'open','wow')
cote('k8s-service','Service','Robot et un Service','une seule adresse, trois pods derrière',cir(174,122,13,GOLD,sk('#fff',2.5))+T(174,127,'IP',NAVY,12)+''.join(lin(f'M186 122L212 {y}',STEEL,3.5)+A(lin(f'M186 122L212 {y}','accent',3.5),'tiers',3,d=d,e='linear')+at(222,y,pod(SKY),.95) for y,d in((74,0),(122,2),(170,1))))
act('k8s-ingress','Ingress','Robot portier de l\'Ingress','/api à gauche, /web à droite','open','smile',r=(180,142),l=(62,178),shift=-38,pose={**NO,'eyes':'translateX(6px)'},mr=('rot',2,-24,18),head=('rot',2,-4,5),head_=box(80,28,80,32,6,'#8E3946')+box(74,52,92,9,4,'#33406B')+box(80,42,80,6,0,GOLD),P_=lin('M204 214V70',BRUN,7)+A(at(204,86,pth('M-24 -10H20L32 0L20 10H-24z',SKY,sk('#fff',2)+RJ)+T(0,4.5,'/web','#fff',12)),'sc',2,1,1.07)+A(at(204,118,pth('M24 -10H-20L-32 0L-20 10H24z',GREEN,sk('#fff',2)+RJ)+T(0,4.5,'/api','#fff',12)),'sc',2,1.07,1))
cote('k8s-namespace','Namespace','Robot qui sépare dev et prod','chacun chez soi',''.join(box(160,y,78,54,8,'none',sk(c.replace('accent','#FF6B5E'),3)+' stroke-dasharray="7 5"')+box(168,y-8,38,16,4,c)+T(187,y+4,t,'#fff',11)+''.join(at(x,y+32,A(pod(c),'my',1.3,0,-3,d=x*.01),.8) for x in(183,215)) for y,c,t in((82,GREEN,'dev'),(154,'accent','prod'))))
cote('k8s-noeud','Nœud','Robot et un nœud bien rempli','encore une petite place ?',box(162,108,74,106,7,NAVY,sk(CL,3))+T(199,126,'nœud','#DCE8FF',13)+''.join(at(182+i%2*34,146+i//2*24,pod(c),.85) for i,c in enumerate((SKY,GREEN,GOLD,'accent',VIO)))+A(at(216,194,pod(SKY),.85),'pop',3,o=(216,194)),'open','o')
cote('k8s-plan-controle','Plan de contrôle','Robot devant la tour de contrôle','tout le trafic passe par elle',pth('M184 214L190 118H212L218 214z',STEEL,sk(CL,2.5))+pth('M170 88H232L222 120H180z','#BFE3FF',sk(NAVY,3)+RJ)+box(176,76,50,13,4,NAVY)+A(lin('M201 76V50M201 54L222 44','accent',4),'rot',2,-24,24,(201,76))+at(201,106,mini,.6)+A(cir(201,66,4,RED),'op',.9,.2,1)+at(168,40,A(pod(SKY),'mx',3,-6,8),.7))
devant('k8s-etcd','etcd','Robot et la mémoire du cluster','s\'il l\'oublie, tout le monde oublie',box(60,148,56,60,3,'#8E3946',sk(GOLD,2))+box(124,148,56,60,3,'#8E3946',sk(GOLD,2))+box(65,150,52,54,2,'#fff')+box(123,150,52,54,2,'#fff')+''.join(TL(70,162+i*12,k,AZ,9.5)+A(lin(f'M130 {158.5+i*12}h{w}',c,5),'sx',3.6,.05,1,(130,160+i*13),d=-i*.2) for i,(k,w,c) in enumerate((('pods',32,SKY),('nodes',22,GREEN),('config',36,GOLD),('état',18,'accent')))))
cote('k8s-ordonnanceur','Ordonnanceur','Robot qui place les pods','ça rentre, si on tourne un peu',''.join(box(x,150,36,64,5,'none',sk(CL,3.5)) for x in(160,202))+box(164,192,28,18,3,SKY)+box(206,170,28,40,3,GREEN)+box(164,176,13,13,3,GOLD)+A(at(178,164,box(-14,-9,28,18,3,'accent',sk('#fff',2))),'dy',3,-96,14),'open','tongue',look=('my',3,-6,5))
ecran('k8s-configmap','ConfigMap','Robot et sa configuration','changer le réglage, pas l\'image',''.join(TL(163,40+i*18,k,VIO,10)+A(TL(204,40+i*18,v,GREEN,10),'op',2.4,.35,1,d=i*.6) for i,(k,v) in enumerate((('port:','8080'),('lang:','fr'),('debug:','non'))))+at(196,92,A(pth(gear(0,0,7,10,8),CL),'spin',5,0,360)))
cote('k8s-secret','Secret Kubernetes','Robot qui découvre un Secret','encodé, pas chiffré…',at(200,150,pth('M-38 -4L0 -36L38 -4V34H-38z','#fff',sk(CL,3)+RJ)+A(box(-28,-26,56,38,3,'#FFE27A')+T(0,-6,'aGVsbG8=',NAVY,10)+T(0,7,'= hello',RED,11),'my',2.6,4,-12)+pth('M-38 -4L0 20L38 -4V34H-38z','#EEF2FC',sk(CL,3)+RJ)),'open','wow')
act('k8s-yaml','YAML sans fin','Robot perdu dans le YAML','deux espaces, pas trois','spiral','zig',**_fus(POINTE2,{}),css='\n@ .rbt-spi{animation:rbt-k-spin 1.6s linear infinite;--b:360deg}\n@keyframes rbt-k-spin{to{transform:rotate(var(--b))}}',P_=box(154,14,84,200,6,'screen',sk(CL,3))+'<svg x="157" y="17" width="78" height="194" viewBox="0 0 78 194">'+A(''.join(lin(f'M{6+n*8} {8+i*13}h{w}',c,4) for i,(n,w,c) in enumerate([(0,30,'accent'),(1,26,'glow'),(2,34,GOLD),(3,28,'glow'),(4,22,GREEN),(3,34,GOLD),(2,22,'glow'),(4,30,'accent'),(5,24,GREEN),(1,36,GOLD)]*3)),'scroll',7,0,-130,e='linear')+'</svg>')
devant('k8s-kubectl','kubectl','Robot qui interroge le cluster','get pods, encore et encore',pan(TL(65,166,'$ kubectl get pods','#9BE3C0',11)+''.join(A(TL(65,181+i*14,n,'#DCE8FF',10)+TL(122,181+i*14,s_,c,10),'op',3,.3,1,d=i*.4) for i,(n,s_,c) in enumerate((('web-7f','Running','#5CE0A6'),('api-2c','Pending',GOLD)))),CL,NAVY),mr=('my',.4,0,-4),ml=('my',.4,-4,0))
cote('k8s-crashloop','CrashLoopBackOff','Robot devant un pod qui redémarre sans cesse','tombé, relevé, tombé…',ell(200,206,34,5,CL,'opacity=".3"')+at(200,190,A(pod(RED,TRISTE),'domino',2,0,95),1.6)+A(lin('M172 130a32 32 0 1 1 6 26M172 130l-3 -14M172 130l14 -3','accent',5),'spin',2,0,360,(200,138))+T(200,144,'×47',CL,18),'half','frown')
act('k8s-image-pull','ImagePullBackOff','Robot qui tire une image qui ne vient pas','le nom est bon ? Vraiment ?','angry','zig',r=(180,162),l=(135,170),shift=-40,pose={'torso':'rotate(-9deg)'},torso=('mx',.3,-2,2),P_=A(lin('M142 162H188',BRUN,5),'my',.3,-1,1)+at(214,164,A(ct(SKY,'',46,46)+at(0,0,croix(0,0,.9)),'rot',.3,-1.5,1.5))+box(192,188,46,26,2,'#7A5A4E')+drops(((140,60),(150,84)),1.4))
cote('k8s-oomkilled','OOMKilled','Robot devant un pod qui déborde','un peu trop gourmand en mémoire',at(200,160,A(pod('accent','M-4 5q4 -4 8 0'),'sc',2.4,1.1,2.4))+A(''.join(lin('M0 -44V-54',GOLD,5,f'transform="translate(200 160) rotate({a})"') for a in range(0,360,45)),'op',2.4,0,1)+T(200,98,'OOM',RED,22),'open','wow',r=(166,124),l=(74,124),mr=None)
cote('k8s-pending','Pod en attente','Robot et un pod qui attend son nœud','plus de place nulle part',box(164,190,72,7,2,WOOD)+lin('M172 196V214M228 196V214',BRUN,5)+at(200,176,A(pod(STEEL,'M-4 4h8'),'rot',3,-4,4),1.25)+horloge(200,112,22,60)+''.join(A(cir(188+i*12,146,3,CL),'op',1.5,.1,1,d=1.5-i*.4) for i in range(3)),'half','flat')
cote('k8s-evince','Pod évincé','Robot qui met un pod dehors','le nœud manquait d\'air',box(160,116,46,98,3,'#46527A',sk(NAVY,3))+box(167,123,32,91,2,'#FFE9B8')+at(196,184,A(pod(RED,TRISTE)+box(16,4,14,11,2,BRUN)+lin('M20 4v-4h6v4',BRUN,2),'mx',2.4,-14,18),1.1)+wind(.8).replace('M16 84','M150 160').replace('M8 126','M150 178').replace('M18 172','M150 196'),'angry','flat')
cote('k8s-mise-a-jour-continue','Mise à jour progressive','Robot qui remplace les pods un à un','personne ne remarque rien',''.join(at(200,y,pod(STEEL),1.2)+A(at(200,y,pod(GREEN),1.2),'pop',4.5,o=(200,y),d=(4.5-i*.7) if i else 0) for i,y in enumerate((80,116,152)))+T(176,204,'v1',CL,16)+lin('M190 199h16M201 194l6 5l-6 5',NAVY,3)+T(222,204,'v2','#1E9468',16),'happy')
barre_=''.join(lin('M0 -14V-36',BRUN,6,f'transform="rotate({a})"') for a in range(0,360,45))
cote('k8s-helm','Chart Helm','Robot à la barre','un seul coup de barre pour tout installer',lin('M200 214V150',BRUN,12)+at(200,128,A(barre_+cir(0,0,25,'none',sk(WOOD,8))+cir(0,0,9,GOLD,sk(BRUN,3)),'rot',3,-40,40)),'open','grin',r=(184,148),mr=('rot',3,-10,16),pose=NO,head_=casquette('#4E6FB8','#33406B',cir(120,44,7,GOLD)))
cote('k8s-operateur','Opérateur','Robot et l\'opérateur qui veille sur la base','il s\'en occupe jour et nuit',fut(216,146,40,58,SKY)+at(180,190,A(mini+pth('M-17 -16a17 12 0 0 1 34 0z',GOLD),'rot',.9,-6,6),1.25)+A(lin('M194 172L206 160','#8794C2',5)+cir(208,158,6,'none',sk(CL,4)),'rot',.9,-14,14,(194,172)),'happy')
cote('k8s-crd','Ressource personnalisée','Robot qui invente une ressource','le cluster apprend un nouveau mot',''.join(at(x,y,hexa(STEEL,''),1.1) for x,y in((180,96),(218,96),(180,176),(218,176)))+at(199,136,A(pth('M0 -20L6 -6L20 -5L9 4L13 18L0 10L-13 18L-9 4L-20 -5L-6 -6z','accent',sk('#fff',2.5)+RJ),'rot',2,-14,14),1.25),'star','grin')
def _nd(x,y=214): return box(x-12,y-44,24,44,3,NAVY,sk(CL,2.5))+''.join(lin(f'M{x-7} {y-34+k*12}h14','#5B6A97',4) for k in range(3))
cote('k8s-daemonset','DaemonSet','Robot et un pod par nœud','un petit gardien sur chaque machine',''.join(_nd(x) for x in(172,200,228))+serie([(at(x,156,pod(GOLD),.85),(x,156)) for x in(172,200,228)],t=3.4,pas=.35))
cote('k8s-statefulset','StatefulSet','Robot et ses pods numérotés','chacun son numéro, chacun son disque',''.join(A(at(178,y,pod(SKY))+lin(f'M194 {y}h12',CL,4)+fut(220,y-8,26,14,GREEN)+T(178,y+22,f'db-{i}',CL,10),'pop',4.2,o=(200,y),d=(4.2-i*.5) if i else 0) for i,y in enumerate((74,122,170))))
cote('k8s-cronjob','CronJob','Robot et un pod réveillé à heure fixe','trois heures du matin, pile',at(200,184,A(pod(GREEN),'my',.5,0,-10),1.35)+horloge(200,112,25,90)+A(lin('M178 90l-9 -8M222 90l9 -8',RED,8),'rot',.2,-4,4,(200,112))+T(200,66,'0 3 * * *',CL,14))
cote('k8s-pvc','Demande de volume','Robot et un pod qui demande un disque','dix gigas, s\'il vous plaît',at(176,184,A(pod(SKY),'my',1.4,0,-5),1.1)+fut(218,166,36,36,GREEN)+at(182,130,A(box(-24,-12,48,24,3,'#FFE27A',sk('#EE9328',2)+' stroke-dasharray="4 3"')+T(0,4.5,'10 Gi',NAVY,12),'mx',2.8,-6,20)),'happy')
cote('k8s-network-policy','Politique réseau','Robot qui filtre le trafic entre pods','toi oui, toi non',at(218,92,pod(GREEN),1.1)+at(218,176,pod(STEEL),1.1)+lin('M190 60V212',RED,6,'stroke-dasharray="12 7"')+at(184,92,A(cir(0,0,6,GREEN),'passe',1.6,-26,22,e='linear'))+A(cir(176,176,6,RED),'mx',.8,-10,4)+at(190,142,croix(0,0,.8)),'open','flat')
cote('k8s-rbac','Contrôle d\'accès RBAC','Robot qui vérifie les droits','puis-je supprimer ? Non.',box(164,96,72,112,7,'#fff',sk(CL,3))+box(188,88,24,14,4,CL)+''.join(TL(171,126+i*24,t,NAVY,11)+at(224,122+i*24,(ok if v else croix)(0,0,.6)) for i,(t,v) in enumerate((('get',1),('list',1),('edit',1),('del',0)))),'half','side')
ecran('k8s-service-mesh','Maillage de services','Robot et son maillage de services','chaque appel passe par un petit filtre',lin('M174 38H218L196 88zM174 38L196 60L218 38M196 60V88',STEEL,3)+A(lin('M174 38L196 60V88',VIO,3.5,DASH),'dash2',2.4,100,0)+''.join(at(x,y,pod(c),.62)+cir(x+10,y+7,3.5,GOLD,sk('#fff',1.2)) for x,y,c in((174,38,SKY),(218,38,GREEN),(196,60,VIO),(196,90,'accent'))))
cote('k8s-taint','Taints et tolérances','Robot et un nœud qui repousse les pods','réservé à ceux qui supportent',_nd(212)+pth('M196 170q-10 -12 4 -18q2 -14 16 -8q16 -2 12 12q8 12 -6 14q-4 12 -12 4q-10 6 -14 -4z',GREEN,'opacity=".85"')+''.join(at(x,136,A(lin('M0 0q6 -6 0 -12t0 -12',GREEN,3.5),'drift',2,0,-20,d=d)) for x,d in((202,0),(222,1)))+at(172,196,A(pod(SKY,TRISTE),'mx',1.4,4,-8)),'open','frown')
cote('k8s-affinite','Affinité','Robot et deux pods inséparables','toujours sur le même nœud',at(182,176,A(pod('accent'),'mx',1.6,-6,4),1.15)+at(218,176,A(pod(SKY),'mx',1.6,6,-4),1.15)+at(200,128,A(HEARTP,'sc',.8,1,1.3),1.5)+box(160,196,80,16,4,NAVY,sk(CL,2.5)),'happy')
devant('k8s-port-forward','Redirection de port','Robot qui creuse un tunnel vers un pod','le cluster, comme en local',at(50,182,box(-18,-14,36,24,3,'screen',sk(CL,2.5))+box(-23,10,46,5,2,CL))+box(74,172,82,20,10,'#46527A',sk(CL,2.5))+''.join(at(115,182,A(cir(0,0,5,GOLD),'passe',1.8,-38,38,d=d,e='linear')) for d in(0,.6,1.2))+at(184,182,A(pod(GREEN),'my',1.2,0,-4),1.2),r=(170,170),l=(70,170))
cote('k8s-version','Mise à niveau du cluster','Robot qui met le cluster à niveau','une version à la fois, en serrant les dents',''.join(box(x,214-h,25,h,3,c,sk('#fff',2)) for x,h,c in((161,26,STEEL),(187,60,SKY),(213,94,GREEN)))+T(173,180,'1.31',CL,11)+T(199,146,'1.32',CL,11)+at(222,110,A(T(0,0,'1.33','#1E9468',14),'sc',1.2,1,1.15)),'open','zig')
cote('k8s-gitops','GitOps','Robot qui synchronise le dépôt et le cluster','le dépôt a toujours raison',at(180,84,lin('M-8 20V-20M-8 6Q12 4 12 -14',NAVY,4.5)+cir(-8,20,6,'accent')+cir(-8,-20,6,'accent')+cir(12,-16,6,GOLD))+at(214,180,A(pod(GREEN),'sc',1.8,1,1.1),1.2)+A(lin('M206 84Q234 100 226 150M226 150l-10 -8M226 150l8 -10',GREEN,5,DASH),'dash2',2.4,100,0)+lin('M192 180Q164 168 170 122',STEEL,4,'stroke-dasharray="5 6"'),'happy')
KF.update({'rideauV':'0%,15%,to{transform:none}45%,85%{transform:scaleY(.08)}','defile':'0%{transform:translateX(-30px)}to{transform:none}',
'vers':'0%{transform:none;opacity:0}12%{opacity:1}60%{transform:translate(var(--a),var(--b));opacity:1}72%,to{transform:translate(var(--a),var(--b));opacity:0}',
'orbitl':'0%,to{transform:translate(96px,0) scale(.9)}25%{transform:translate(0,26px) scale(1.15)}50%{transform:translate(-96px,0) scale(.9)}75%{transform:translate(0,26px) scale(1.15)}'})
UNIT['vers']='px'
# --- Azure --------------------------------------------------------------------------
def titre(x,y,t,c,w=None,z=12): w=w or len(t)*z*.64+14; return box(x-w/2,y-9,w,18,5,c)+T(x,y+4.5,t,'#fff',z)
ecran('azure-portail','Portail Azure','Robot dans le portail Azure','un panneau en ouvre un autre, qui en ouvre un autre',''.join(A(box(160+i*15,24,54-i*9,76,3,'#fff',sk(CL,2))+box(160+i*15,24,54-i*9,10,2,c)+lin(f'M{165+i*15} 44h{18-i}M{165+i*15} 54h{14-i}M{165+i*15} 64h{17-i}M{165+i*15} 74h12',STEEL,3),'pop',4,o=(160+i*15,62),d=(4-i*.4) if i else 0) for i,c in enumerate((AZ,GREEN,VIO,'accent'))),'open','side')
cote('azure-aks','AKS','Robot et son cluster AKS','Kubernetes, le plan de contrôle en moins',nue(203,86,1.25)+titre(200,88,'AKS',AZ,46,14)+''.join(lin(f'M200 104L{x} 160',STEEL,3)+at(x,176,A(hexa(SKY,cir(-4,-2,1.7,NAVY)+cir(4,-2,1.7,NAVY)+lin('M-3 3q3 3 6 0',NAVY,1.6)),'my',1.3,0,-6,d=i*.4),1.05) for i,x in enumerate((172,200,228))),'happy')
cote('azure-acr','Azure Container Registry','Robot devant l\'entrepôt ACR','la porte se lève, l\'image sort',pth('M159 128L200 104L240 128V214H159z',AZ,sk('#fff',2.5)+RJ)+T(200,133,'ACR','#fff',16)+box(170,142,60,72,2,'#1E2943')+at(200,194,A(ct('accent','',46,30),'sc',3,.9,1))+A(box(170,142,60,72,2,STEEL)+lin('M170 154h60M170 166h60M170 178h60M170 190h60M170 202h60',CL,2),'rideauV',3,o=(200,142)))
cote('azure-devops','Azure DevOps','Robot devant sa chaîne de livraison','tableau, dépôt, pipeline, livraison',box(150,170,94,12,6,NAVY,sk(CL,2.5))+''.join(cir(160+i*18.5,176,3.5,STEEL) for i in range(5))+lin('M164 184V214M230 184V214',CL,5)+box(178,112,40,58,5,AZ,sk('#fff',2.5))+box(186,120,24,14,3,'#BFE3FF')+A(cir(191,146,4,GREEN)+cir(205,146,4,GOLD),'op',.7,.3,1)+at(164,158,A(box(-9,-9,18,18,2,'#FFE27A',sk('#EE9328',2)),'passe',3,-14,18,e='linear'))+at(232,158,A(ct(GREEN,'',22,18),'passe',3,-14,16,d=1.5,e='linear'))+at(198,102,A(cir(0,0,6,STEEL),'smoke',1.6,8,-34)),'happy')
cote('azure-entra-id','Entra ID','Robot qui présente son badge','c\'est bien vous, sur la photo ?',box(162,86,76,106,8,'#fff',sk(AZ,3.5))+box(188,80,24,10,4,CL)+at(200,130,mini,1.15)+T(200,170,'Entra ID',AZ,14)+lin('M176 181h48',STEEL,4)+A(lin('M168 104H232',GREEN,4),'my',2.2,0,46),'happy',mr=('rot',2.2,-6,8))
cote('azure-key-vault','Key Vault','Robot et ses clés au coffre','secrets, clés, certificats : tout est là',box(160,112,80,100,8,'#5B6A97',sk(NAVY,3))+box(168,120,64,84,4,'#1E2943')+''.join(lin(f'M176 {y}h48',CL,2.5)+''.join(at(x,y+13,A(cle_(c),'rot',1.8,-8,8,d=x*.02),.75) for x,c in cs) for y,cs in((128,((184,GOLD),(200,RED),(216,GREEN))),(166,((192,SKY),(210,VIO)))))+at(200,96,cad(GOLD),1.1))
act('azure-functions','Azure Functions','Robot et une fonction qui se réveille','elle dort, un événement, et hop','open','wow',r=(182,150),l=(62,178),shift=-38,pose={'eyes':'translateX(6px)'},mr=('throw',2.6,14,-14),head=('rot',2.6,-3,4),P_='<svg x="150" y="60" width="94" height="122" viewBox="150 60 94 122">'+A(at(200,152,at(0,0,mini,1.35)),'my',2.6,62,0)+'</svg>'+box(170,178,60,36,4,AZ,sk('#fff',2.5))+T(200,201,'f(x)','#fff',16)+A(at(168,120,eclair,.7)+at(232,120,eclair,.7),'op',2.6,0,1))
cote('azure-blob','Stockage Blob','Robot et un gentil blob','il avale tous les fichiers',at(200,212,A(pth('M-40 0Q-46 -34 -24 -46Q-14 -70 8 -60Q30 -62 32 -40Q48 -28 40 0z','#7CC4F2',sk(AZ,3)+RJ)+at(-14,-24,page_,.95,-10)+at(18,-22,page_,.95,12)+cir(-6,-46,3.2,NAVY)+cir(12,-46,3.2,NAVY)+lin('M-3 -38q6 6 12 0',NAVY,3),'eq',1.6,.95,1.06))+at(200,124,A(page_,'dy',2.4,-40,16),1.1),'happy','grin')
act('azure-cosmos-db','Cosmos DB','Robot au milieu des bases','répliqué dans toute la galaxie','star','smile',r=(190,146),l=(50,146),css=BAS,hop=('my',3,-10,0),mr=('rot',3,-8,8),ml=('rot',3,8,-8),back=stars,P_=''.join(at(120,176,A(fut(0,-10,28,20,c),'orbitl',5,d=i*1.667,e='linear')) for i,c in enumerate((SKY,VIO,GREEN))))
act('azure-bicep','Bicep','Robot qui gonfle son biceps','l\'infrastructure en pleine forme','wink','grin',r=(180,112),l=(66,172),mr=('rot',1.2,-4,6),torso=('sc',1.2,1,1.03),head=('rot',1.2,-3,4),heldl=at(-4,-10,box(-19,-22,38,42,4,'#fff',sk(AZ,2.5))+T(0,-9,'.bicep',AZ,9.5)+lin('M-12 0h24M-12 7h18M-12 14h21',STEEL,3)),P_=A(lin('M184 128q18 -6 20 14',GOLD,5)+lin('M210 118l10 -8M214 132h12','accent',5),'op',1.2,.2,1))
ecran('azure-monitor-kql','Requête KQL','Robot qui interroge ses journaux','une barre verticale après l\'autre',TL(162,37,'Logs',AZ,11)+''.join(A(TL(162,51+i*12,t,NAVY,8.6),'sx',4,.03,1,(162,48+i*12),d=-i*.3) for i,t in enumerate(('| where err','| summarize')))+''.join(A(box(166+i*13,98-h,9,h,1.5,c),'eq',4,.1,1,(170+i*13,98),d=i*.2) for i,(h,c) in enumerate(((10,SKY),(18,SKY),(28,'accent'),(14,SKY),(8,SKY)))))
cote('azure-groupe-ressources','Groupe de ressources','Robot et un groupe de ressources','supprimer le groupe, c\'est tout supprimer',pth('M160 150h28l8 10h44v52h-80z',GOLD,sk('#EE9328',2.5)+RJ)+''.join(at(x,136,A(g,'my',1.4,4,-6,d=d),k) for x,g,k,d in((178,rack(0,-20,2,24),.95,0),(202,fut(0,-14,24,22,GREEN),1,.4),(226,hexa(SKY,''),.95,.8)))+pth('M160 164h80v48h-80z','#FFDF7E',sk('#EE9328',2.5)+RJ)+T(200,195,'rg-prod',NAVY,15))
cote('azure-abonnement','Abonnements Azure','Robot devant l\'arbre des abonnements','qui dépend de qui, et qui paie',lin('M202 88V112M182 140V112H222V140M182 160V178M222 160V178',CL,3.5)+at(202,78,A(titre(0,0,'racine',VIO,56,12),'sc',2.4,1,1.06))+at(182,150,A(titre(0,0,'dev',GREEN,34,12),'sc',2.4,1.06,1))+at(222,150,A(titre(0,0,'prod','#FF6B5E',36,11.5),'sc',2.4,1,1.04))+''.join(at(x,196,cir(0,0,14,GOLD,sk('#EE9328',2.5))+T(0,5,'$','#8A4B22',16)) for x in(182,222)))
cote('azure-policy','Azure Policy','Robot qui applique les politiques','pas d\'étiquette, pas de création',box(164,104,72,104,5,'#fff',sk(CL,3))+T(200,123,'Policy',AZ,14)+lin('M174 136h52M174 146h40M174 156h48',STEEL,4)+at(200,182,A(f'<g transform="rotate(-12)">'+box(-32,-12,64,24,4,'none',sk(RED,3.5))+T(0,5.5,'REFUSÉ',RED,14)+'</g>','pop',2.8)),'angry','flat',held=lin('M0 6V-14',BRUN,7)+box(-12,-24,24,10,3,'#6E452C'),mr=('throw',2.8,-20,16))
cote('azure-app-service','App Service','Robot qui ouvre sa boutique','le site est ouvert, entrez',box(162,132,76,82,3,'#fff',sk(CL,3))+''.join(pth(f'M{158+i*14} 112h14v22a7 7 0 0 1 -14 0z',AZ if i%2==0 else '#fff',sk(AZ,1.5)) for i in range(6))+box(168,150,34,34,2,'#BFE3FF',sk(CL,2.5))+box(208,152,24,62,2,AZ)+cir(227,184,2.5,GOLD)+at(200,92,A(box(-34,-11,68,22,5,GREEN)+T(0,5,'OUVERT','#fff',14),'rot',2,-3,3,(0,-14)))+at(185,170,pomme,.6),'happy','grin')
def bus(c,t): return box(-44,-34,88,52,8,c,sk('#fff',2.5))+''.join(box(-37+i*20,-27,15,16,2,'#BFE3FF') for i in range(3))+box(24,-27,15,34,2,'#BFE3FF')+T(-7,7,t,'#fff',9.8)+cir(-24,19,9,NAVY,sk('#fff',2))+cir(24,19,9,NAVY,sk('#fff',2))
cote('azure-service-bus','Service Bus','Robot à l\'arrêt du Service Bus','les messages montent, dans l\'ordre',at(203,190,A(bus(AZ,'Service Bus'),'mx',2.6,2,-3),.8)+''.join(at(x,y,A(env,'dy',2.6,-26,18,d=d),.55) for x,y,d in((182,128,0),(210,128,.8)))+lin('M160 214V112',CL,4)+box(150,98,22,18,3,GOLD)+T(161,111,'B',NAVY,12))
cote('azure-front-door','Front Door','Robot qui ouvre la grande porte','le monde entier passe par ici',box(164,96,74,118,3,'#fff',sk(CL,3))+box(170,104,62,110,2,'#FFE9B8')+at(201,166,cir(0,0,20,SKY,sk(AZ,2.5))+lin('M-20 0H20M0 -20V20M0 -20q-15 20 0 40M0 -20q15 20 0 40','#fff',2))+A(box(170,104,62,110,2,AZ,sk(NAVY,2))+box(178,114,20,36,2,'#5AA0E3')+box(204,114,20,36,2,'#5AA0E3')+box(178,160,20,42,2,'#5AA0E3')+box(204,160,20,42,2,'#5AA0E3')+cir(224,158,3.5,GOLD),'ouvreporte',3,o=(170,160)),'happy')
cote('azure-identite-geree','Identité managée','Robot qui jette son mot de passe','plus aucun secret à retenir',pth('M168 176h40l-5 38h-30z',CL,sk(NAVY,2.5)+RJ)+box(164,168,48,9,3,CL,sk(NAVY,2))+at(188,150,A(box(-22,-9,44,18,4,'#FFE27A')+T(0,6,'••••',NAVY,16),'dy',2.2,-50,20))+at(222,112,A(ok(0,0,1.3),'sc',1.6,1,1.12)),'happy','grin',mr=('rot',2.2,-16,12))
cote('azure-facture','Facture cloud','Robot qui déroule sa facture','et ce n\'est que la première page',A(box(168,10,64,206,3,'#fff',sk(CL,2.5))+T(200,30,'Facture',AZ,13)+''.join(lin(f'M176 {46+i*15}h{w}',STEEL,3.5)+lin(f'M214 {46+i*15}h11','accent' if i%3==0 else CL,3.5) for i,w in enumerate((26,30,20,28,24,30,18,26,22)))+T(200,196,'TOTAL',RED,15),'eq',3.6,.3,1,(200,10)),'open','wow',r=(166,124),l=(74,124),mr=None)
cote('azure-regions','Régions jumelées','Robot entre deux régions Azure','si l\'une tousse, l\'autre prend le relais',''.join(at(x,y,A(pth('M0 0C-22 -26 -20 -48 0 -48S22 -26 0 0Z',c,sk('#fff',2.5))+cir(0,-29,8,'#fff'),'my',1.6,a,b))+T(200,y+17,t,CL,10) for x,y,c,t,a,b in((200,106,AZ,'Canada Centre',0,-5),(200,194,GREEN,'Canada Est',-5,0)))+A(lin('M222 88Q240 120 222 152M222 152l0 -10M222 152l9 -5',GOLD,4.5),'op',1.6,.25,1)+A(lin('M178 152Q160 120 178 88M178 88l0 10M178 88l-9 5',GOLD,4.5),'op',1.6,1,.25))
# --- AWS ------------------------------------------------------------------------------
cote('aws-ec2','EC2','Robot qui choisit une instance EC2','petite, moyenne ou déraisonnable ?',''.join(at(x,214,A(rack(0,-n*13-5,n,w),'sc',1.8,1,k)) + T(x,214-n*13-13,t,CL,13) for x,n,w,t,k in((170,2,20,'S',1.04),(195,4,24,'L',1.04),(224,7,28,'XXL',1.03))),'open','side')
cote('aws-s3','S3','Robot et un seau S3','onze neuf de durabilité',pth('M166 146H234L224 212H176z',AW,sk('#A9601A',2.5)+RJ)+ell(200,146,34,8,'#F7C08A',sk('#A9601A',2.5))+T(200,188,'S3','#fff',24)+''.join(at(x,120,A(g,'dy',1.8,-34,22,d=d),k) for x,g,k,d in((186,page_,1,0),(212,at(0,0,_img(-17,-14,at(0,0,STAR,.7)),.7),1,.6))),'happy','grin')
cote('aws-lambda','Lambda','Robot et une fonction Lambda','elle vit trois cents millisecondes',at(200,170,A(T(0,28,'λ',VIO,84),'pop',2,o=(0,0)))+A(''.join(lin('M0 -46V-58',GOLD,5,f'transform="translate(200 168) rotate({a})"') for a in range(0,360,45)),'flash',2,o=(200,168))+T(200,100,'300 ms',CL,14),'open','wow',mr=('throw',2,14,-14))
cote('aws-eks','EKS','Robot grutier sur EKS','les nœuds arrivent, le cluster grandit',lin('M176 214V46H240',AW,8)+lin('M176 72L200 46M176 100l0 0',AW,5)+box(168,208,18,8,2,NAVY)+A(lin('M222 -20V84',CL,2.5)+at(222,100,hexa(SKY,''),1.15),'my',2.8,-14,56)+box(196,196,46,18,3,NAVY,sk(CL,2))+T(219,209,'EKS','#fff',12))
cote('aws-fargate','Fargate','Robot et des conteneurs sans serveur','aucun serveur en vue. Ils flottent.',at(200,96,A(ct('accent','',50,32),'my',2.2,-8,6))+at(200,146,A(ct(SKY,'',50,32),'my',2.2,6,-8))+A(ell(200,206,30,5,CL,'opacity=".45"'),'sc',2.2,1,.75,(200,206))+lin('M170 178q30 10 60 0M176 188q24 8 48 0',VIO,3,'stroke-dasharray="3 7"')+up(STAR,2,((168,120,.7),(236,130,.6))),'star','smile',r=(184,134),mr=('rot',2.2,-12,10),pose={'eyes':'translate(6px,-3px)'})
devant('aws-iam','Politique IAM','Robot qui écrit une politique IAM','autoriser peu, refuser le reste',pan(''.join(TL(66,167+i*15,k,'#8FD8F0',10.5)+TL(112,167+i*15,v,c,10.5) for i,(k,v,c) in enumerate((('Effect:','Allow','#5CE0A6'),('Action:','s3:Get*',GOLD),('Res.:','rapports/*','#FFB1A8'))))+A(box(173,159,3,10,0,'#fff'),'op',.8,0,1),CL,NAVY),'open','flat',mr=('my',.4,0,-4),ml=('my',.4,-4,0))
act('aws-role','Endosser un rôle','Robot qui endosse un rôle','une casquette pour une heure','happy','smile',r=(178,120),l=(62,120),pose=NO,head=('rot',3,-3,3),mr=('rot',3,-8,6),ml=('rot',3,8,-6),head_=A(casquette(AW,'#8A4B22',T(120,54,'admin','#fff',15)),'my',3,-26,0),P_=horloge(210,50,17,0)+T(210,82,'1 h',CL,13))
cote('aws-vpc','VPC','Robot devant son réseau privé','un jardin public, un jardin privé',pth('M156 212V120l8 -8l8 8V212zM180 212V120l8 -8l8 8V212zM204 212V120l8 -8l8 8V212zM228 212V120l8 -8l8 8V212z','#fff',sk(AW,2.5)+RJ)+lin('M154 140H246M154 190H246',AW,6)+box(174,152,52,24,4,GREEN,sk('#fff',2))+T(200,168.5,'10.0.0.0','#fff',11)+A(at(200,92,pod(SKY)),'my',1.8,4,-8),'open','smile')
cote('aws-cloudwatch','CloudWatch','Robot et le nuage qui surveille','il ne cligne presque jamais',nue(202,84,1.3)+ell(200,88,20,13,'#fff',sk(AW,3))+A(cir(200,88,8,NAVY)+cir(197,85,2.5,'#fff'),'look',4,-9,9)+''.join(A(box(170+i*13,206-h,9,h,2,c),'eq',1.2+i*.2,.4,1,(174+i*13,206)) for i,(h,c) in enumerate(((22,SKY),(34,GREEN),(52,'accent'),(30,GOLD),(40,VIO))))+lin('M164 210H236',CL,3),'open','o')
cote('aws-dynamodb','DynamoDB','Robot qui tourne la dynamo','des millisecondes, même en plein pic',fut(214,150,50,58,AZ)+T(214,186,'Dynamo','#fff',10.5)+lin('M172 180H190',CL,6)+A(lin('M170 180V164',CL,6)+cir(170,162,5,RED),'spin',1,0,360,(170,180))+cir(170,180,6,NAVY)+A(at(192,116,eclair,.8)+at(226,116,eclair,.8),'op',.5,.1,1),'happy','grin',r=(178,166),mr=('rot',1,-16,16))
cote('aws-sqs','SQS','Robot et la file SQS','chacun son tour, sans se bousculer',box(150,142,94,34,17,'#fff',sk(AW,4))+'<svg x="152" y="144" width="90" height="30" viewBox="0 0 90 30">'+A(''.join(at(12+i*30,15,env,.55) for i in range(5)),'defile',1.8,0,30,e='linear')+'</svg>'+T(197,128,'SQS',AW,18)+lin('M197 178V214',CL,5))
cote('aws-sns','SNS','Robot qui prévient tout le monde','un message, trois destinataires',''.join(lin(f'M170 126L208 {y}',STEEL,3)+A(at(222,y,phone,.95),'rot',.4,-5,5,(222,y),d=i*.1)+at(180,126,A(cir(0,0,5,GOLD),'vers',1.8,28,y-126,d=0)) for i,y in enumerate((62,126,190)))+cir(168,126,12,AW,sk('#fff',2.5))+T(168,130,'SNS','#fff',8.5),'open','open')
cote('aws-route-53','Route 53','Robot sur la route 53','à cette adresse, tournez à droite',clip(pth('M176 214L196 120H206L230 214z','#46527A')+lin('M203 208V130','#FFE27A',4,'stroke-dasharray="12 9"'))+lin('M222 150V100',BRUN,5)+at(209,84,A(pth('M0 -30Q14 -22 26 -26Q32 2 0 28Q-32 2 -26 -26Q-14 -22 0 -30z','#fff',sk(AW,4)+RJ)+T(0,8,'53',NAVY,24),'rot',2.4,-3,3))+at(200,190,A(at(0,0,env,.6),'sc',2,1.2,.4)),'happy')
cote('aws-cloudformation','CloudFormation','Robot qui empile des nuages','CREATE_COMPLETE, enfin',serie([(at(x,y,nuage(c),.9),(x,y)) for x,y,c in((182,200,'#A9C6F0'),(213,200,'#C3CFEE'),(198,168,'#A9C6F0'),(200,136,'#C3CFEE'))],t=4)+A(titre(198,98,'COMPLETE',GREEN,76,11.5),'pop',4,o=(198,98),d=2.7),'star','grin')
cote('aws-spot','Instance Spot','Robot et une instance en solde','pas chère, mais on peut la reprendre',at(204,152,A(rack(0,0,4,44),'dy',3.2,-130,0))+at(204,214,ell(0,0,30,5,CL,'opacity=".4"'))+A(lin('M204 -20V26',CL,3)+lin('M190 40q0 -14 14 -14t14 14M190 40l5 8M218 40l-5 8',CL,5),'dy',3.2,-20,96)+at(172,110,A(etiq('-70 %',RED,42,12),'rot',1.4,-6,6)),'open','wow')
cote('aws-glacier','Glacier','Robot et des archives dans la glace','comptez quelques heures pour les revoir',pth('M160 136L188 120H240V194L214 214H160z','#BFE6FA','opacity=".9" stroke="#6FB7EA" stroke-width="3" stroke-linejoin="round"')+lin('M160 136H214V214M214 136L240 120','#6FB7EA',2.5)+at(178,176,page_,1.25,-10)+at(200,184,page_,1.15,14)+lin('M168 146l10 -4M168 158l16 -8','#fff',3.5)+''.join(at(x,96,A(lin('M0 -8V8M-7 -4L7 4M-7 4L7 -4',SKY,3),'drift',2.6,6,26,d=d)) for x,d in((176,0),(202,.9),(226,1.7))),'open','zig',pose=NO,head_=bonnet,torso=('mx',.2,-1,1))
act('aws-bedrock','Bedrock','Robot assis sur la roche mère','une fondation, et plusieurs modèles dessus','happy','smile',css=BAS+'\n@ .rbt-a-hop{transform-box:view-box;transform-origin:120px 214px;transform:translateY(-34px) scale(.84)}',r=(186,146),l=(54,146),mr=('rot',1.8,-10,10),ml=('rot',1.8,10,-10),back=pth('M18 226L30 190L64 178H178L212 192L224 226z','#7E879F',sk('#5B6A97',2.5)+RJ)+pth('M64 178L78 196H164L178 178z','#A9B0C4')+lin('M46 196l14 12l-6 14M190 198l-12 10l8 12M110 204l16 8','#5B6A97',2.5),P_=A(at(28,120,cerv,.95),'my',1.8,0,-8)+A(at(212,116,cerv,.95),'my',2.1,-8,0)+T(120,220,'Bedrock','#fff',14))
cote('aws-nat','Passerelle NAT','Robot au péage de la passerelle NAT','chaque gigaoctet laisse une pièce',box(204,122,34,92,4,AW,sk('#fff',2.5))+box(211,132,20,20,2,'#BFE3FF')+T(221,172,'NAT','#fff',12)+A(box(152,164,62,9,4,'#fff',sk(RED,2.5))+lin('M164 168.5h8M184 168.5h8M204 168.5h4',RED,8),'throw',2.8,46,40,(214,168))+at(176,200,A(ct(SKY,'',30,20),'mx',2.8,-6,14))+''.join(at(218,112,A(piece,'drift',1.6,-6,-34,d=d)) for d in(0,.8)),'half','frown')
cote('aws-zones','Zones de disponibilité','Robot et trois zones de disponibilité','une zone tombe, les deux autres tiennent',''.join(box(158,y,82,38,6,'#fff',sk(c,3))+T(174,y+24,t,NAVY,13)+at(214,y+19,(A(ok(0,0,.85),'eteint',3)+A(croix(0,0,.85),'on',3)) if i==1 else ok(0,0,.85)) for i,(y,t,c) in enumerate(((84,'a',AW),(128,'b',AW),(172,'c',AW)))),'open','smile')
act('aws-us-east-1','us-east-1','Robot quand us-east-1 tousse','la moitié d\'Internet vient d\'éternuer','open','zig',r=(166,124),l=(74,124),shift=-38,pose={'eyes':'translate(6px,2px)'},torso=('mx',.25,-1,1),head=('rot',.8,-3,3),P_=at(202,176,cir(0,0,32,SKY,sk(AZ,3))+pth('M-24 -12q10 -14 22 -8q8 6 -2 12q-4 10 -12 8q-8 -4 -8 -12zM4 6q10 -8 18 0q-2 14 -12 16q-8 -6 -6 -16z',GREEN)+at(-6,-10,flame(0,8,.85)))+titre(200,102,'us-east-1',RED,74,12)+at(206,142,A(cir(0,0,7,CL),'smoke',1.8,8,-30))+drops(((50,60),(132,58)),1.4))

# --- Catalogue (page de démo et README) --------------------------------------
DESC[:0]=[('Attendre', 'attendre', 'respire, cligne des yeux, tape du pied'), ('Dormir', 'dormir', 'assis, tête penchée, « Z »'), ('Interpeller', 'interpeller', 'sautille, fait signe, bulle « ! »'), ('Travailler', 'travailler', 'tape sur un portable'), ('Saluer', 'saluer', 'fait coucou, yeux souriants'), ('Fêter', 'feter', "saute bras en l'air, confettis"), ('Réfléchir', 'reflechir', 'main au menton, bulle « … »'), ('Écouter', 'ecouter', "main à l'oreille, ondes sonores"), ('Parler', 'parler', 'bouche en égaliseur, bulle de texte'), ('Chercher', 'chercher', 'balaie avec une loupe'), ('Danser', 'danser', 'se balance, notes de musique'), ('Pause café', 'pause-cafe', 'boit une tasse fumante'), ('Aimer', 'aimer', 'yeux en cœur'), ('Erreur', 'erreur', 'yeux en croix, fumée, alerte'), ('Triste', 'triste', 'larme, nuage de pluie'), ('Colère', 'colere', 'tape des pieds, vapeur aux oreilles'), ('Surpris', 'surpris', 'sursaute, bouche bée'), ('Valider', 'valider', "pouce levé, clin d'œil, coche"), ('Refuser', 'refuser', 'bras croisés, fait non de la tête'), ('Lire', 'lire', 'lunettes et livre, tourne les pages'), ('Jouer', 'jouer', 'manette de jeu'), ('Recharger', 'recharger', 'branché, batterie qui se remplit'), ('Courir', 'courir', 'court sur place, traits de vitesse'), ('Méditer', 'mediter', 'lévite, halo'), ('Courrier', 'courrier', 'apporte une enveloppe avec pastille'), ('Téléphoner', 'telephoner', 'parle au combiné'), ('Photographier', 'photographier', 'appareil photo et flash'), ('Réparer', 'reparer', 'casque de chantier, coups de marteau'), ('Montrer', 'montrer', 'pointe du doigt vers la droite'), ('Magie', 'magie', 'haut-de-forme, baguette, étoiles'), ('Voler', 'voler', 'jetpack et nuages'), ('Noël', 'noel', 'bonnet, cadeau, neige'), ('Muscler', 'muscler', 'haltères, bandeau, sueur'), ('Rire', 'rire', 'éclate de rire, larmes de joie'), ('Télécharger', 'telecharger', 'écran avec barre de progression'), ('Alarme', 'alarme', 'réveil qui sonne'), ('Protéger', 'proteger', 'bouclier qui repousse des attaques'), ('Présenter', 'presenter', 'graphique au tableau'), ('Cuisiner', 'cuisiner', 'toque, fait sauter une crêpe'), ('Arroser', 'arroser', 'fait pousser une fleur'), ('Guitare', 'guitare', 'joue, notes de musique'), ('Parapluie', 'parapluie', "s'abrite de la pluie"), ('Froid', 'froid', 'écharpe, grelotte sous la neige'), ('Anniversaire', 'anniversaire', 'souffle les bougies, confettis')]
CATS=[('Quotidien','attendre dormir travailler lire ecrire pause-cafe telephoner bailler patienter nettoyer bain brosser-dents douche lessive repasser vaisselle aspirateur courses se-coiffer miroir bricoler canape valise'),
('Émotions','aimer triste colere surpris rire timide fier perplexe peur ennui malade etourdi depite cool calin bisou soulage gene determine concentre epuise sceptique curieux impatient'),
('Gestes et réactions','interpeller saluer montrer valider refuser reflechir idee ecouter parler applaudir silence supplier reverence garde-a-vous dab tope-la victoire clin-oeil compter croiser-les-doigts'),
('Présentation','bienvenue sommaire conference projecteurs compte-a-rebours pancarte grand-panneau montrer-gauche montrer-haut montrer-bas question sondage citation annoncer post-it demo pause merci clap-de-fin comparer avant-apres croissance baisse escalier feuille-de-route sommet strategie engrenages equipe partenariat pont iceberg labyrinthe dominos inaugurer'),
('États d\'application','erreur chercher recharger courrier notifier alarme telecharger synchroniser envoyer sauvegarder supprimer calendrier noter acheter payer localiser traduire scanner'),
('Code','programmer compiler deboguer canard tester refactoriser commit git-branche fusionner conflit revue-code api documenter pair-programming copier-coller dependances publier spaghetti legacy boucle-infinie debordement plantage regex trier recursivite algorithme open-source nuit-blanche hello-world pas-a-pas autocompletion indentation dette-technique hotfix bug-cravate monolithe bac-a-sable terminal webhook websocket cache json typage asynchrone concurrence interblocage null linter couverture composants bissection rebase semver todo chez-moi heisenbug complexite accessibilite squash cherry-pick stash fork sous-modules test-instable mock encodage fuseaux'),
('DevOps et infrastructure','pipeline deployer rollback conteneur orchestrer echelle repartir heberger migrer monitorer incident astreinte planifier file-attente logs feature-flag canari infra-code budget microservices restaurer vendredi performance latence mise-a-jour bleu-vert chaos sla coffre-fort post-mortem multi-cloud zombie fuite-memoire dev-null reconciliation sidecar vider-noeud sonde-sante disjoncteur reessayer test-charge'),
('Docker','docker-image docker-build docker-dockerfile docker-run docker-stop docker-exec docker-compose docker-volume docker-port docker-reseau docker-registre docker-push docker-pull docker-tag docker-latest docker-multi-etape docker-couches-cache docker-prune docker-image-lourde docker-ignore docker-sans-root docker-scan docker-signature docker-orphelin docker-multi-arch'),
('Kubernetes','k8s-pod k8s-deployment k8s-autoscaling k8s-service k8s-ingress k8s-namespace k8s-noeud k8s-plan-controle k8s-etcd k8s-ordonnanceur k8s-configmap k8s-secret k8s-yaml k8s-kubectl k8s-crashloop k8s-image-pull k8s-oomkilled k8s-pending k8s-evince k8s-mise-a-jour-continue k8s-helm k8s-operateur k8s-crd k8s-daemonset k8s-statefulset k8s-cronjob k8s-pvc k8s-network-policy k8s-rbac k8s-service-mesh k8s-taint k8s-affinite k8s-port-forward k8s-version k8s-gitops'),
('Azure','azure-portail azure-aks azure-acr azure-devops azure-entra-id azure-key-vault azure-functions azure-blob azure-cosmos-db azure-bicep azure-monitor-kql azure-groupe-ressources azure-abonnement azure-policy azure-app-service azure-service-bus azure-front-door azure-identite-geree azure-facture azure-regions'),
('AWS','aws-ec2 aws-s3 aws-lambda aws-eks aws-fargate aws-iam aws-role aws-vpc aws-cloudwatch aws-dynamodb aws-sqs aws-sns aws-route-53 aws-cloudformation aws-spot aws-glacier aws-bedrock aws-nat aws-zones aws-us-east-1'),
('Intelligence artificielle','chatbot prompt generer reseau-neurones hallucination gpu agent-ia multi-agents appel-outils rag chaine-pensee memoire-agent tokens fenetre-contexte attention embeddings temperature-ia entrainer-modele ajustement-fin surapprentissage evaluer-modele compresser-modele etiqueter vision-ia commande-vocale garde-fous injection-prompt humain-boucle boite-noire ia-locale vibe-coding distillation recompense resumer'),
('Données','base-donnees requete statistiques presenter filtrer etl big-data partitionner repliquer transaction lac-donnees'),
('Réseau, sécurité et matériel','connecter wifi hors-ligne vpn pare-feu antivirus chiffrer authentifier verrouiller proteger redemarrer reparer hacker hameconnage mot-de-passe cabler imprimer certificat dns memoire surchauffe impression-3d realite-virtuelle drone deni-de-service proxy double-facteur code-qr cle-usb ecrans-multiples satellite quantique fuite-secret pot-de-miel moindre-privilege domotique batterie-faible'),
('Équipe et design','kanban daily estimer ticket pomodoro visio maquette responsive mode-sombre cookies captcha pixel-art backlog retro'),
('Métiers','cuisiner servir pompier medecin scientifique detective mineur astronaute photographier facteur professeur juge plombier electricien coiffeur architecte journaliste fermier apiculteur archeologue boulanger'),
('Personnages et costumes','super-heros magie pirate ninja roi chevalier viking cowboy clown vampire chat fantome extraterrestre mousquetaire momie pharaon licorne dinosaure explorateur'),
('Sports','courir muscler skate surf basket football tennis boxe ski golf hockey nager yoga hula-hoop corde viser velo trottinette patiner escalade ping-pong bowling baseball plongee karate snowboard'),
('Musique et arts','danser guitare chanter batterie piano trompette maracas casque dj peindre violon accordeon xylophone saxophone chef-orchestre poterie theatre origami coudre'),
('Loisirs','jouer mediter jongler pecher camping selfie cinema bulles puzzle echecs yoyo telescope cartes marionnettes balancoire billard petit-train des'),
('Gourmandises','glace pizza jus barbecue sushi soupe biscuit hamburger pasteque barbe-a-papa chocolat-chaud donut sucette poutine taco oeuf-au-plat'),
('Nature et météo','arroser papillon parapluie froid canicule vent orage arc-en-ciel bonhomme-neige etoile-filante pelleter tornade planter bouquet champignons feuilles-mortes volcan recycler'),
('Voyages','voler voyager conduire bateau helice ballon parachute train randonnee moto sous-marin montagnes-russes hamac tapis-volant boussole fusee'),
('Fêtes','feter anniversaire noel halloween diplome trophee trinquer feu-artifice cadeau paques saint-valentin poisson-avril nouvel-an pinata traineau'),
('Exclusivités','danse-robot poisson-rouge griffer carton pelote ronger barrage cracher-feu tresor guimauve erabliere patauger panneau huiler tete-volante hologramme aimant ressort solaire disco souris clavier laser renverser ronronner claquer-queue abattre hutte flotter plan-barrage provisions envol oeuf ronds-de-fumee forge chateau crepes aurore guirlande perchoir canot bambou roulade pneu the cerf-volant calligraphie lanternes sieste')]
CATS=[(c,l.split()) for c,l in CATS]
_ids=[x for _,l in CATS for x in l]
assert sorted(_ids)==sorted(STATES),(set(STATES)-set(_ids),set(_ids)-set(STATES),[x for x in _ids if _ids.count(x)>1])
INFO={k:(l,d) for l,k,d in DESC}
def readme():
    t=open('README.md',encoding='utf-8').read(); a,b='<!-- actions -->','<!-- /actions -->'
    o=''.join(f'\n### {c}\n\n| Action | `data-state` | Description |\n| --- | --- | --- |\n'+''.join(f'| {INFO[k][0]} | `{k}` | {INFO[k][1]}{f" ({ONLY[k]} seulement)" if k in ONLY else ""} |\n' for k in l) for c,l in CATS)
    open('README.md','w',encoding='utf-8').write(t[:t.index(a)+len(a)]+'\n'+o+'\n'+t[t.index(b):])
def uses(s,i,k): return k==USE[s][i] if isinstance(USE[s][i],str) else k in USE[s][i]
# --- Personnages ----------------------------------------------------------------
# Chat et castor réutilisent le squelette, les poses et les accessoires du robot.
ONLY={'griffer':'chat','carton':'chat','pelote':'chat','ronger':'castor','barrage':'castor','cracher-feu':'dragon','tresor':'dragon','guimauve':'dragon','erabliere':'orignal','patauger':'orignal','panneau':'orignal'}
for _w,_l in {'robot': 'danse-robot huiler tete-volante hologramme aimant ressort solaire disco', 'chat': 'poisson-rouge souris clavier laser renverser ronronner', 'castor': 'claquer-queue abattre hutte flotter plan-barrage provisions', 'dragon': 'envol oeuf ronds-de-fumee forge chateau', 'orignal': 'crepes aurore guirlande perchoir canot', 'panda': 'bambou roulade pneu the cerf-volant calligraphie lanternes sieste'}.items(): ONLY.update(dict.fromkeys(_l.split(),_w))
SAUF={'chat':'chat'}   # le chat ne se déguise pas en chat
def liste(who): return [s for s in STATES if ONLY.get(s,who)==who and SAUF.get(s)!=who]
def _mini(oreilles,museau): return oreilles+box(-17,-17,34,25,10,'shell',sk('var(--shade)',2))+museau+box(-10,9,20,13,6,'shell',sk('var(--shade)',2))
def _oeil(x,iris,pr,rx,ry): return f'<ellipse cx="{x}" cy="93" rx="{rx}" ry="{ry}" fill="{iris}"/>'+(f'<ellipse cx="{x}" cy="93" rx="{pr}" ry="{ry-1.5}" class="rbt-ink"/>' if pr else '')+f'<circle cx="{x-2.5}" cy="{93-ry*.4:.1f}" r="2.8" fill="#fff"/>'
PERSOS={
'robot':dict(px='rbt',nom='Robot'),
'chat':dict(px='cht',nom='Chat',shell='#F59B4C',shade='#DB782B',main='#fff',ink='#4A271C',yeux=('#6CC36A',4.6,9,11.5),
 queue='<path class="rbt-l" stroke="var(--shade)" stroke-width="15" d="M94 188Q50 194 50 162T34 124"/><path class="rbt-l" stroke="var(--shell)" stroke-width="11" d="M94 188Q50 194 50 162T34 124"/><path class="rbt-l" stroke="#fff" stroke-width="11" d="M47.4 140.6Q43.6 127.6 34 124"/>',
 oreilles='<path fill="var(--shell)" stroke="var(--shade)" stroke-width="3" stroke-linejoin="round" d="M66 88L64 26Q90 36 110 58zM174 88L176 26Q150 36 130 58z"/><path fill="#F7A8B8" d="M73 62L72 40Q84 46 93 56zM167 62L168 40Q156 46 147 56z"/>',
 tete='<path fill="var(--shell)" d="M63 88l-12 5l10 5l-8 8l14 3zM177 88l12 5l-10 5l8 8l-14 3z"/>',
 marques='<path class="rbt-l" stroke="var(--shade)" stroke-width="5" d="M108 58v9M120 56v14M132 58v9M66 84l7 1M174 84l-7 1"/>',
 museau='<ellipse fill="#fff" cx="110" cy="111" rx="15" ry="11"/><ellipse fill="#fff" cx="130" cy="111" rx="15" ry="11"/><ellipse fill="#fff" cx="120" cy="117" rx="13" ry="9"/><path fill="#F0788C" d="M114 98.5h12q1 4 -6 7.5q-7 -3.5 -6 -7.5z"/><path class="rbt-l" stroke="var(--ink)" stroke-opacity=".55" stroke-width="2" d="M92 107L60 102M92 112L61 114M148 107L180 102M148 112L179 114"/>',
 dents='',
 corps='<ellipse fill="#fff" cx="120" cy="172" rx="22" ry="20"/><path class="rbt-l" stroke="#4E9AD4" stroke-width="7" d="M94 139Q120 153 146 139"/><circle fill="#FFC93D" stroke="#C98A1A" stroke-width="1.5" cx="120" cy="150" r="6.5"/><circle class="rbt-led" fill="#fff" cx="118" cy="148" r="2"/>',
 pattes='<path class="rbt-l" stroke="var(--shade)" stroke-width="1.8" d="M{a} 210v4M{b} 210v4"/>',pied='#fff',
 mini=_mini('<path fill="var(--shell)" stroke="var(--shade)" stroke-width="2" stroke-linejoin="round" d="M-16 -8L-17 -28L-3 -17zM16 -8L17 -28L3 -17z"/>','<ellipse fill="#fff" cx="0" cy="1" rx="8" ry="5"/><circle class="rbt-ink" cx="-7" cy="-6" r="2.5"/><circle class="rbt-ink" cx="7" cy="-6" r="2.5"/><circle fill="#F0788C" cx="0" cy="-2" r="1.8"/>')),
'castor':dict(px='cst',bouche='translate(-66 -27.8) scale(1.55 1.25)',nom='Castor',shell='#A66C40',shade='#7F4D29',main='#5F3A21',ink='#2C1A10',yeux=('var(--ink)',0,7.5,10),
 queue='<g transform="rotate(16 92 188)"><rect fill="#5F3A21" stroke="#432715" stroke-width="2.5" x="18" y="170" width="66" height="34" rx="17"/><path class="rbt-l" stroke="#8A5F3F" stroke-width="2" d="M30 176l22 24M44 172l24 28M60 172l18 22M28 192l16 -18M38 200l26 -28M56 202l22 -24"/><rect fill="var(--shade)" x="76" y="178" width="22" height="18" rx="8"/></g>',
 oreilles='<circle fill="var(--shell)" stroke="var(--shade)" stroke-width="3" cx="76" cy="56" r="14"/><circle fill="var(--shell)" stroke="var(--shade)" stroke-width="3" cx="164" cy="56" r="14"/><circle fill="#D79A7A" cx="75" cy="55" r="7"/><circle fill="#D79A7A" cx="165" cy="55" r="7"/>',
 tete='',
 marques='<path class="rbt-l" stroke="var(--shade)" stroke-width="4.5" d="M112 57q2 -9 -2 -14M120 56V40M128 57q-2 -9 3 -14"/>',
 museau='<ellipse fill="#E0B184" cx="104" cy="112" rx="21" ry="14"/><ellipse fill="#E0B184" cx="136" cy="112" rx="21" ry="14"/><ellipse class="rbt-ink" cx="120" cy="99" rx="8.5" ry="5.8"/><ellipse fill="#fff" opacity=".6" cx="117.5" cy="97" rx="2.5" ry="1.5"/><g fill="var(--shade)"><circle cx="95" cy="111" r="1.7"/><circle cx="101" cy="115" r="1.7"/><circle cx="145" cy="111" r="1.7"/><circle cx="139" cy="115" r="1.7"/></g>',
 dents='<path fill="#fff" stroke="#C9AE8C" stroke-width="1.3" stroke-linejoin="round" d="M114.5 110h5.5v9.5q-4.5 1 -5.5 -1.5zM120 110h5.5v8q-1 2.5 -5.5 1.5z"/>',
 corps='<ellipse fill="#E0B184" cx="120" cy="169" rx="24" ry="24"/>',
 pattes='<path class="rbt-l" stroke="#3E2413" stroke-width="2" d="M{a} 209v5M{b} 209v5"/>',pied='#5F3A21',
 mini=_mini('<circle fill="var(--shell)" stroke="var(--shade)" stroke-width="2" cx="-13" cy="-16" r="5"/><circle fill="var(--shell)" stroke="var(--shade)" stroke-width="2" cx="13" cy="-16" r="5"/>','<ellipse fill="#E0B184" cx="0" cy="1" rx="10" ry="5"/><circle class="rbt-ink" cx="-7" cy="-6" r="2.5"/><circle class="rbt-ink" cx="7" cy="-6" r="2.5"/><ellipse class="rbt-ink" cx="0" cy="-2" rx="2.8" ry="2"/><rect fill="#fff" x="-2.5" y="1.5" width="5" height="5" rx="1"/>')),
'dragon':dict(px='drg',coeur='#C4163F',nom='Dragon',shell='#DE6F9E',shade='#AE4675',main='#F3A3C3',ink='#3B1B33',yeux=('#FFC93D',3.6,8.5,11),
 dos='<g transform="translate(26 42) scale(.72)"><g class="rbt-aile-g"><path fill="#F7BFA0" stroke="var(--shade)" stroke-width="3.5" stroke-linejoin="round" d="M92 152Q70 112 26 108Q38 122 32 136Q46 136 48 150Q62 146 70 160Q82 156 92 164Z"/><path class="rbt-l" stroke="var(--shade)" stroke-width="2.5" d="M90 154Q62 134 33 135M90 156Q70 146 49 149"/></g></g><g transform="translate(41 42) scale(.72)"><g class="rbt-aile-d"><path fill="#F7BFA0" stroke="var(--shade)" stroke-width="3.5" stroke-linejoin="round" d="M148 152Q170 112 214 108Q202 122 208 136Q194 136 192 150Q178 146 170 160Q158 156 148 164Z"/><path class="rbt-l" stroke="var(--shade)" stroke-width="2.5" d="M150 154Q178 134 207 135M150 156Q170 146 191 149"/></g></g>',
 queue='<path fill="#FFC93D" stroke="#C98A1A" stroke-width="2.5" stroke-linejoin="round" d="M36 168L16 160L24 146L20 128L40 140L52 156z"/><path class="rbt-l" stroke="var(--shade)" stroke-width="19" d="M98 190Q58 200 40 158"/><path class="rbt-l" stroke="var(--shell)" stroke-width="14" d="M98 190Q58 200 40 158"/>',
 oreilles='<path fill="#FFC93D" stroke="#C98A1A" stroke-width="2.5" stroke-linejoin="round" d="M76 64Q58 46 66 18Q84 28 98 56zM164 64Q182 46 174 18Q156 28 142 56z"/><path class="rbt-l" stroke="#C98A1A" stroke-width="2.2" d="M68 37l11 -4M73 49l13 -5M172 37l-11 -4M167 49l-13 -5"/>',
 tete='<path fill="#F7BFA0" stroke="var(--shade)" stroke-width="2.5" stroke-linejoin="round" d="M66 82L44 76L52 90L42 100L56 104L54 118L70 112zM174 82L196 76L188 90L198 100L184 104L186 118L170 112z"/>',
 marques='<path fill="#FFC93D" stroke="#C98A1A" stroke-width="2" stroke-linejoin="round" d="M106 58L111 42L118 57zM116 57L124 36L132 57zM129 57L136 44L140 59z"/>',
 museau='<ellipse fill="#F3A3C3" cx="120" cy="110" rx="27" ry="15"/><ellipse class="rbt-ink" cx="111" cy="100" rx="2.8" ry="2"/><ellipse class="rbt-ink" cx="129" cy="100" rx="2.8" ry="2"/>',
 dents='<path fill="#fff" stroke="var(--shade)" stroke-width="1" stroke-linejoin="round" d="M104 109h6l-3 7zM130 109h6l-3 7z"/>',
 corps='<ellipse fill="#FCE3C8" cx="120" cy="168" rx="23" ry="25"/><path class="rbt-l" stroke="#E9BE97" stroke-width="2.5" d="M101 157q19 6 38 0M98 168q22 7 44 0M101 179q19 6 38 0"/>',
 pattes='<path class="rbt-l" stroke="#fff" stroke-width="3" d="M{a} 212v1.5M{b} 212v1.5"/>',pied='#F3A3C3',
 mini=_mini('<path fill="#FFC93D" stroke="#C98A1A" stroke-width="1.5" stroke-linejoin="round" d="M-13 -14Q-19 -20 -15 -28Q-8 -24 -6 -16zM13 -14Q19 -20 15 -28Q8 -24 6 -16z"/>','<ellipse fill="#F3A3C3" cx="0" cy="1" rx="9" ry="5"/><circle class="rbt-ink" cx="-7" cy="-7" r="2.5"/><circle class="rbt-ink" cx="7" cy="-7" r="2.5"/><circle class="rbt-ink" cx="-2.5" cy="-1.5" r="1"/><circle class="rbt-ink" cx="2.5" cy="-1.5" r="1"/>')),
'orignal':dict(px='ong',nom='Orignal',shell='#8C6650',shade='#64463A',main='#4A342B',ink='#2B1C17',yeux=('var(--ink)',0,7.5,10),
 queue='<path class="rbt-l" stroke="var(--shade)" stroke-width="15" d="M94 184Q78 182 72 168"/><path class="rbt-l" stroke="#D9BFA3" stroke-width="7" d="M80 179Q74 175 72 169"/>',
 oreilles=f'<path fill="#E6C892" stroke="#B08A50" stroke-width="3" stroke-linejoin="round" d="{BOIS}"/>',
 tete='<path fill="var(--shell)" stroke="var(--shade)" stroke-width="3" stroke-linejoin="round" d="M74 72Q50 58 36 74Q46 92 70 90zM166 72Q190 58 204 74Q194 92 170 90z"/><path fill="#D9A58C" d="M68 76Q54 68 44 75Q52 85 68 84zM172 76Q186 68 196 75Q188 85 172 84z"/>',
 marques='<path fill="var(--shade)" d="M104 55Q112 72 120 62Q128 74 136 55Q120 50 104 55z"/>',
 museau='<path fill="var(--shade)" d="M112 128h16q0 10 -8 16q-8 -6 -8 -16z"/><ellipse fill="#D9BFA3" cx="120" cy="112" rx="33" ry="20"/><ellipse class="rbt-ink" cx="113" cy="104" rx="3.4" ry="2.5"/><ellipse class="rbt-ink" cx="127" cy="104" rx="3.4" ry="2.5"/>',
 dents='',bouche='translate(-42 -29) scale(1.35 1.3)',
 corps='<ellipse fill="#D9BFA3" cx="120" cy="174" rx="21" ry="19"/><path fill="#D9483C" stroke="#A8332A" stroke-width="2" stroke-linejoin="round" d="M92 142l20 2l-3 30l-19 -3z"/><path fill="none" stroke="#33211C" stroke-opacity=".55" stroke-width="2.5" d="M98 144l-3 27M91 157l19 2"/><rect fill="#D9483C" stroke="#A8332A" stroke-width="2" x="83" y="130" width="74" height="17" rx="8"/><path fill="none" stroke="#33211C" stroke-opacity=".55" stroke-width="2.5" d="M100 131v15M120 131v15M140 131v15M85 140h70"/>',
 pattes='<path class="rbt-l" stroke="#8C6650" stroke-width="2.5" d="M{a} 209m4 0v6"/>',pied='#4A342B',
 mini=_mini(f'<g transform="translate(-36 -38) scale(.3)"><path fill="#E6C892" stroke="#B08A50" stroke-width="5" d="{BOIS}"/></g>','<ellipse fill="#D9BFA3" cx="0" cy="2" rx="10" ry="6"/><circle class="rbt-ink" cx="-7" cy="-8" r="2.5"/><circle class="rbt-ink" cx="7" cy="-8" r="2.5"/><circle class="rbt-ink" cx="-4" cy="-1" r="1.3"/><circle class="rbt-ink" cx="4" cy="-1" r="1.3"/>')),
'panda':dict(px='pnd',nom='Panda',shell='#FAFAF6',shade='#AEB8CC',main='#3D4256',ink='#262A36',yeux=('#fff',5.4,8.5,10.5),tache='#3D4256',bras='#3D4256',contour='#6C748C',
 queue='<circle fill="var(--shell)" stroke="var(--shade)" stroke-width="3" cx="80" cy="184" r="12"/>',
 oreilles='<circle fill="#3D4256" stroke="#6C748C" stroke-width="2.5" cx="73" cy="57" r="16"/><circle fill="#3D4256" stroke="#6C748C" stroke-width="2.5" cx="167" cy="57" r="16"/><circle fill="#6C748C" cx="74" cy="58" r="7.5"/><circle fill="#6C748C" cx="166" cy="58" r="7.5"/>',
 tete='',marques='',
 museau='<ellipse fill="#3D4256" cx="97" cy="93" rx="17" ry="20" transform="rotate(24 97 93)"/><ellipse fill="#3D4256" cx="143" cy="93" rx="17" ry="20" transform="rotate(-24 143 93)"/><ellipse fill="#fff" cx="120" cy="111" rx="18" ry="12"/><ellipse class="rbt-ink" cx="120" cy="102" rx="7" ry="4.8"/><ellipse fill="#fff" opacity=".55" cx="118" cy="100.5" rx="2.2" ry="1.3"/>',
 dents='',
 corps='<path fill="#3D4256" d="M109 130h22a27 27 0 0 1 27 27v3Q120 146 82 160v-3a27 27 0 0 1 27-27z"/><path fill="#2FB3A3" stroke="#1F8377" stroke-width="2" stroke-linejoin="round" d="M88 135Q120 149 152 135L148 145L122 168Q120 170 118 168L92 145z"/><path fill="#DFF5EF" d="M120 159q-9 -5 -5 -13q8 3 5 13zM121 159q9 -4 6 -12q-8 2 -6 12z"/>',
 pattes='<path class="rbt-l" stroke="#6C748C" stroke-width="2" d="M{a} 210v4M{b} 210v4"/>',pied='#3D4256',
 mini=_mini('<circle fill="#3D4256" stroke="#6C748C" stroke-width="1.5" cx="-13" cy="-16" r="6"/><circle fill="#3D4256" stroke="#6C748C" stroke-width="1.5" cx="13" cy="-16" r="6"/>','<ellipse fill="#3D4256" cx="-7.5" cy="-6" rx="5" ry="5.5"/><ellipse fill="#3D4256" cx="7.5" cy="-6" rx="5" ry="5.5"/><circle fill="#fff" cx="-7" cy="-6.5" r="2.2"/><circle fill="#fff" cx="7" cy="-6.5" r="2.2"/><ellipse class="rbt-ink" cx="0" cy="-1" rx="2.5" ry="1.8"/><path class="rbt-l" stroke="#262A36" stroke-width="1.5" d="M-3 3q3 2.5 6 0"/>'))}
def visage(who):
    k=PERSOS[who]; ink=lambda t:t.replace('rbt-l-glow','rbt-l-ink').replace('rbt-glow','rbt-ink')
    y={a:ink(b) for a,b in EYES.items()}; o=[_oeil(x,*k['yeux']) for x in(100,140)]
    y['open']='<g class="rbt-sw rbt-e-open">'+''.join(o)+'</g>'
    y['wink']='<g class="rbt-sw rbt-e-wink">'+o[0]+'<path class="rbt-l rbt-l-ink" stroke-width="5" d="M131 97q9 -13 18 0"/></g>'
    larme='<path class="rbt-tear" style="transform-origin:95px 108px" fill="#8CCBF2" d="M95 104q6 8 0 11q-6 -3 0 -11z"/>'
    for n,d,trait,plus in (('sad','M86 78H113V82L86 98ZM154 78H127V82L154 98Z','M110 83L88 95M130 83L152 95',larme),('angry','M86 78H113V98L86 82ZM154 78H127V98L154 82Z','M89 84L111 96M151 84L129 96',''),('half','M86 78H154V92H86Z','M90 92H110M130 92H150','')):
        lid=f'fill="{k["tache"]}"' if 'tache' in k else 'class="rbt-shell"'
        if 'tache' in k: d={'sad':'M89 80H112V83L89 97ZM151 80H128V83L151 97Z','angry':'M89 80H112V97L89 83ZM151 80H128V97L151 83Z','half':'M89 80H112V93H89ZM128 80H151V93H128Z'}[n]
        y[n]=f'<g class="rbt-sw rbt-e-{n}">'+''.join(o)+f'<path {lid} d="{d}"/>'+('' if 'tache' in k else f'<path class="rbt-l rbt-l-ink" stroke-width="3.5" d="{trait}"/>')+f'{plus}</g>'
    if 'coeur' in k: y['heart']=EYES['heart'].replace('class="rbt-sw rbt-e-heart rbt-accent"',f'class="rbt-sw rbt-e-heart" fill="{k["coeur"]}"')
    if 'tache' in k:
        for n in y:
            if n not in('open','sad','angry','half'): y[n]=y[n].replace('rbt-l-ink','rbt-l-clair')
        y['star']=y['star'].replace('rbt-ink','rbt-clair')
    y['puppy']=EYES['puppy'].replace('class="rbt-glow"','fill="#fff"').replace('rbt-screen','rbt-ink')
    m={a:ink(b).replace('class="rbt-accent"','fill="#B23A48"').replace(' rbt-accent"','" fill="#B23A48"').replace('rbt-l-accent','rbt-l-ink') for a,b in M.items()}
    tx,ty,sx,sy=map(float,re.findall(r'-?[\d.]+',k.get('bouche','translate(0 0) scale(1 1)')))
    m['voice']='<g class="rbt-sw rbt-m-voice"><path class="rbt-v rbt-v2" style="transform-origin:120px 107px" fill="#B23A48" d="M111 107h18a9 9 0 0 1-18 0z"/></g>'
    m['read']=ink(M['read']).replace('<path stroke="#FFF6E3"',(('<path transform="scale({:.4f} {:.4f}) translate({:g} {:g})"'.format(1/sx,1/sy,-tx,-ty)) if 'bouche' in k else '<path')+(' stroke="#FFC93D"' if 'tache' in k else ' stroke="#33406B"'))
    return y,m
FACES={w:visage(w) for w in PERSOS if w!='robot'}
_lens='<rect class="rbt-lens-eye rbt-glow" x="138" y="138" width="18" height="32" rx="9"/>'
assert _lens in HELD['chercher'] and mini in P['echelle']
def adapte(t,who):
    """Repeint les accessoires qui montrent le corps du personnage (doigts, loupe, répliques…)."""
    k=PERSOS[who]; t=t.replace(mini,k['mini'])
    if _lens in t:
        i,pr,rx,ry=k['yeux']; g=''.join((f'<ellipse cx="147" cy="154" rx="{rx*1.35:.1f}" ry="{ry*1.5:.1f}" fill="{i}"/>',f'<ellipse class="rbt-ink" cx="147" cy="154" rx="{pr*1.3:.1f}" ry="{ry*1.3:.1f}"/>' if pr else '','<circle cx="143" cy="147" r="4" fill="#fff"/>'))
        t=t.replace(_lens,f'<g class="rbt-lens-eye">{g}</g>').replace('<circle class="rbt-screen" cx="147" cy="155" r="23"',(f'<circle fill="{k["tache"]}"' if 'tache' in k else '<circle class="rbt-shell"')+' cx="147" cy="155" r="23"')
    t=re.sub(r'<rect class="rbt-shell"([^>]*?) stroke="#EE9328" stroke-width="2"/>',r'<rect class="rbt-hand"\1/>',t)
    t=re.sub(r'(<path class="rbt-l" stroke=)"#(EE9328|FFB43D)"( stroke-width="(?:7|4\.5)" d="M-3 -6L)',lambda m:m[1]+('"var(--shade)"' if m[2]=='EE9328' else '"var(--main)"')+m[3],t)
    return t.replace('rbt-cf rbt-shell','rbt-cf rbt-dore').replace('rbt-g rbt-g2 rbt-shell','rbt-g rbt-g2 rbt-dore')
def pieces(states,who):
    E_,M_=(EYES,M) if who=='robot' else FACES[who]
    e=''.join(E_[k] for k in E_ if any(uses(s,0,k) for s in states) or (who!='robot' and k=='closed' and 'redemarrer' in states))
    m=''.join(M_[k] for k in M_ if any(uses(s,1,k) for s in states))
    j=lambda D,sep='':sep.join(D[s] for s in states if s in D)
    r=dict(e=e,m=m,p=j(P,'\n'),b=j(BACK),hl=j(HELD_L),hd=j(HEAD),tb=j(TORSO),ft=j(FRONT),h=j(HELD))
    if who!='robot':
        for x in('p','b','hl','hd','tb','ft','h'): r[x]=adapte(r[x],who)
    return r
def animal(states,who):
    k=PERSOS[who]; q=pieces(states,who); pied=lambda x,c:f'<g class="{c}"><rect fill="{k["pied"]}" stroke="{k.get("contour","var(--shade)")}" stroke-width="2" x="{x}" y="200" width="28" height="16" rx="8"/>'+k['pattes'].format(a=x+10,b=x+18)+'</g>'
    return f'''<ellipse class="rbt-shadow rbt-o-shadow" cx="120" cy="217" rx="54" ry="6" fill="#0B1230" opacity=".16"/>
{q['b']}<g class="rbt-a-hop">
<g class="rbt-l" stroke="{k.get('bras','var(--shade)')}" stroke-width="13"><path class="rbt-a-ll" d="M105 190v14"/><path class="rbt-a-lr" d="M135 190v14"/></g>
<g class="rbt-pose rbt-p-torso"><g class="rbt-a-torso rbt-o-torso">{k.get('dos','')}{q['tb']}
<g class="rbt-pose rbt-p-ant rbt-o-ant"><g class="rbt-a-ant rbt-o-ant">{k['queue']}</g></g>
<rect class="rbt-shade" x="82" y="130" width="76" height="68" rx="28"{' stroke="var(--shade)" stroke-width="3.5"' if 'tache' in k else ''}/>
<path class="rbt-shell" d="M109 130h22a27 27 0 0 1 27 27v9a27 27 0 0 1-27 27h-22a27 27 0 0 1-27-27v-9a27 27 0 0 1 27-27z"/>
{k['corps']}
<g class="rbt-pose rbt-p-head rbt-o-head"><g class="rbt-a-head rbt-o-head">
<g class="rbt-pose rbt-ears">{k['oreilles']}</g>{k['tete']}
<rect class="rbt-shade" x="62" y="54" width="116" height="80" rx="39"{' stroke="var(--shade)" stroke-width="3.5"' if 'tache' in k else ''}/>
<path class="rbt-shell" d="M101 54h38a39 39 0 0 1 39 38a39 37 0 0 1-39 38h-38a39 37 0 0 1-39-38a39 39 0 0 1 39-38z"/>
{k['marques']}<g class="rbt-a-nez">{k['museau']}</g>
<g class="rbt-pose rbt-p-eyes rbt-o-eyes"><g class="rbt-a-look"><g class="rbt-a-blink rbt-o-eyes">{q['e']}</g></g></g>
<g class="rbt-a-mouth rbt-o-mouth"><g transform="{k.get('bouche','translate(0 0)')}">{q['m']}</g></g><g class="rbt-a-nez">{k['dents']}</g>{q['hd']}
</g></g>
{q['ft']}<g class="rbt-pose rbt-p-al rbt-o-al"><g class="rbt-a-al rbt-o-al"><path class="rbt-l rbt-bras" d="M84 150L68 180"/>{q['hl']}<circle class="rbt-hand" cx="66" cy="184" r="10"/></g></g>
<g class="rbt-pose rbt-p-ar rbt-o-ar"><g class="rbt-a-ar rbt-o-ar"><path class="rbt-l rbt-bras" d="M156 150L172 180"/>{q['h']}<circle class="rbt-hand" cx="174" cy="184" r="10"/></g></g>
</g></g>
<g class="rbt-pose rbt-p-fl">{pied(89,'rbt-a-fl rbt-o-fl')}</g>
<g class="rbt-pose rbt-p-fr">{pied(123,'rbt-a-fr rbt-o-fr')}</g>
</g>
{q['p']}'''
def css_perso(t,who):
    k=PERSOS[who]
    t=t.replace('var(--rbt-shell,#FFB43D)',f'var(--rbt-shell,{k["shell"]})').replace('var(--rbt-shade,#EE9328)',f'var(--rbt-shade,{k["shade"]});--main:var(--rbt-main,{k["main"]});--ink:var(--rbt-ink,{k["ink"]})')
    t=t.replace('.rbt-hand{fill:var(--shell);stroke:var(--shade);stroke-width:2}','.rbt-hand{fill:var(--main);stroke:var(--shade);stroke-width:2}'+('.rbt-bras{stroke:'+k['bras']+';stroke-width:13}.rbt-hand{stroke:'+k['contour']+'}.rbt-clair{fill:#fff}.rbt-l-clair{stroke:#fff}' if 'bras' in k else '.rbt-bras{stroke:var(--shade);stroke-width:13}')+'.rbt-ink{fill:var(--ink)}.rbt-l-ink{stroke:var(--ink)}.rbt-dore{fill:#FFC93D}')
    t=t.replace('.rbt-o-ant{transform-origin:120px 56px}','.rbt-o-ant{transform-origin:92px 190px}').replace('.rbt-p-ant{opacity:0}','.rbt-ears{opacity:0}')
    baisse=-.35 if who=='castor' else .55   # la queue du chat tombe, celle du castor se relève
    t=re.sub(r'(\.rbt-p-ant\{transform:rotate\()(-?[\d.]+)deg',lambda m:f'{m[1]}{-abs(float(m[2]))*baisse:.0f}deg',t)
    # personnage décalé vers la gauche : la queue se replie pour rester dans le cadre
    for e,d in re.findall(r'\[data-state="([\w-]+)"\] \.rbt-a-hop,\.rbt[^{]*\{transform:translateX\(-(\d+)px\)\}',t):
        if int(d)>=22: t+=f'.rbt[data-state="{e}"] .rbt-p-ant{{transform:{"scale(.72)" if who=="castor" else "rotate(24deg)"}}}\n'
    if 'dos' in k: t+='.rbt-aile-g{transform-origin:92px 158px;animation:rbt-aile-g 1.6s ease-in-out infinite}.rbt-aile-d{transform-origin:148px 158px;animation:rbt-aile-d 1.6s ease-in-out infinite}\n@keyframes rbt-aile-g{0%,to{transform:rotate(-5deg)}50%{transform:rotate(9deg)}}\n@keyframes rbt-aile-d{0%,to{transform:rotate(5deg)}50%{transform:rotate(-9deg)}}\n'
    q='.rbt[data-state="redemarrer"] '
    if q in t:
        t=re.sub(re.escape(q)+r'\.rbt-a-(look|mouth)\{[^}]*\}\n','',t)
        t+=f'{q}.rbt-e-open{{animation:rbt-veille 4s linear infinite}}\n{q}.rbt-e-closed{{animation:rbt-veille2 4s linear infinite}}\n@keyframes rbt-veille{{0%,28%,76%,to{{opacity:1}}30%,74%{{opacity:0}}}}\n@keyframes rbt-veille2{{0%,28%,76%,to{{opacity:0}}30%,74%{{opacity:1}}}}\n'
    q='.rbt[data-state="refuser"] '
    if q in t: t+=f'{q}.rbt-a-nez{{animation:rbt-no 2.4s ease-in-out infinite}}\n'
    return t
def markup(states,who='robot'):
    if who!='robot': return animal(states,who)
    e,m,p,b,hl,hd,tb,ft,h=pieces(states,who).values()
    return f'''<ellipse class="rbt-shadow rbt-o-shadow" cx="120" cy="217" rx="54" ry="6" fill="#0B1230" opacity=".16"/>
{b}<g class="rbt-a-hop">
<g class="rbt-l rbt-l-limb" stroke-width="10"><path class="rbt-a-ll" d="M105 190v14"/><path class="rbt-a-lr" d="M135 190v14"/></g>
<g class="rbt-pose rbt-p-torso"><g class="rbt-a-torso rbt-o-torso">{tb}
<rect class="rbt-limb" x="108" y="122" width="24" height="20" rx="4"/>
<rect class="rbt-shade" x="82" y="134" width="76" height="64" rx="27"/>
<path class="rbt-shell" d="M109 134h22a27 27 0 0 1 27 27v4a27 27 0 0 1-27 27h-22a27 27 0 0 1-27-27v-4a27 27 0 0 1 27-27z"/>
<rect class="rbt-light" x="103" y="152" width="34" height="26" rx="11"/><circle class="rbt-led rbt-accent" cx="120" cy="165" r="5.5"/>
<g class="rbt-pose rbt-p-head rbt-o-head"><g class="rbt-a-head rbt-o-head">
<g class="rbt-pose rbt-p-ant rbt-o-ant"><g class="rbt-a-ant rbt-o-ant"><path class="rbt-l rbt-l-limb" stroke-width="5" d="M120 58q-1-16 9-28"/><circle class="rbt-bulb rbt-accent rbt-o-bulb" cx="130" cy="27" r="8"/></g></g>
<rect class="rbt-limb" x="52" y="80" width="22" height="28" rx="9"/><rect class="rbt-limb" x="166" y="80" width="22" height="28" rx="9"/>
<rect class="rbt-shade" x="62" y="54" width="116" height="80" rx="35"/>
<path class="rbt-shell" d="M97 54h46a35 35 0 0 1 35 35v4a35 35 0 0 1-35 35H97a35 35 0 0 1-35-35v-4a35 35 0 0 1 35-35z"/>
<rect class="rbt-screen" x="74" y="67" width="92" height="54" rx="25"/>
<g class="rbt-pose rbt-p-eyes rbt-o-eyes"><g class="rbt-a-look"><g class="rbt-a-blink rbt-o-eyes">{e}</g></g></g>
<g class="rbt-a-mouth rbt-o-mouth">{m}</g>{hd}
</g></g>
{ft}<g class="rbt-pose rbt-p-al rbt-o-al"><g class="rbt-a-al rbt-o-al"><path class="rbt-l rbt-l-limb" stroke-width="11" d="M84 150L68 180"/>{hl}<circle class="rbt-hand" cx="66" cy="184" r="10"/></g></g>
<g class="rbt-pose rbt-p-ar rbt-o-ar"><g class="rbt-a-ar rbt-o-ar"><path class="rbt-l rbt-l-limb" stroke-width="11" d="M156 150L172 180"/>{h}<circle class="rbt-hand" cx="174" cy="184" r="10"/></g></g>
</g></g>
<g class="rbt-pose rbt-p-fl"><rect class="rbt-a-fl rbt-o-fl rbt-shade" x="89" y="199" width="28" height="17" rx="8.5"/></g>
<g class="rbt-pose rbt-p-fr"><rect class="rbt-a-fr rbt-o-fr rbt-shade" x="123" y="199" width="28" height="17" rx="8.5"/></g>
</g>
{p}'''
def css(states):
    out=BASE; seen=set(); names={}
    for s in states:
        for l in S[s].strip().split('\n'):
            if l.startswith('@keyframes'):
                if l in seen: continue
                seen.add(l); n=l.split('{')[0]
                assert n not in names,f'{n} défini deux fois différemment ({names[n]}, {s})'
                names[n]=s
            else: l=l.replace('@ ',f'.rbt[data-state="{s}"] ')
            out+=l+'\n'
    return out
def svg(states,title,who='robot'):
    k=PERSOS[who]; c=css(states); title=title.replace('Robot',k['nom'],1) if who!='robot' else title
    if who!='robot': c=css_perso(c,who)
    t=f'<svg xmlns="http://www.w3.org/2000/svg" class="rbt companion" data-state="{states[0]}" viewBox="0 0 240 240" width="240" height="240" role="img" aria-label="{title}">\n<style>{c}</style>\n<g transform="translate(0 14)">\n{markup(states,who)}\n</g>\n</svg>\n'
    return re.sub(r'\brbt\b',k['px'],t)   # préfixe propre à chaque personnage : ils peuvent cohabiter dans une page
def chemin(who,nom): return f'svg/robot-{nom}.svg' if who=='robot' else f'svg/{who}/{who}-{nom}.svg'
def ecrit(f,t):
    os.makedirs(os.path.dirname(f) or '.',exist_ok=True); open(f,'w',encoding='utf-8').write(t)
if '--seulement' in sys.argv:
    who=sys.argv[sys.argv.index('--perso')+1] if '--perso' in sys.argv else 'robot'
    if who not in PERSOS: sys.exit('Personnages : '+', '.join(PERSOS))
    only=sys.argv[sys.argv.index('--seulement')+1].split(',')
    bad=[x for x in only if x not in liste(who)]
    if bad: sys.exit(f'Actions inconnues pour {who} : '+', '.join(bad))
    f=chemin(who,'leger'); ecrit(f,svg(only,'Robot companion',who)); print(f'{f} : {len(only)} actions'); sys.exit()
full={}
for who in PERSOS:
    for s in liste(who): ecrit(chemin(who,s),svg([s],STATES[s],who))
    full[who]=svg(liste(who),'Robot companion',who); ecrit(chemin(who,'complet'),full[who])
def bouton(k):
    f=(f' data-only="{ONLY[k]}"' if k in ONLY else '')+(f' data-sauf="{SAUF[k]}"' if k in SAUF else '')
    return f'<button data-s="{k}"{f} title="{INFO[k][1]}" aria-pressed="false">{LABELS.get(k,k.capitalize())}</button>'
sec=''.join(f'<section><h2>{c} <span></span></h2><div>'+''.join(map(bouton,l))+'</div></section>' for c,l in CATS)
def page(autres=''):
    t=open('tools/page.html',encoding='utf-8').read()
    choix=''.join(f'<button type="button" data-perso="{w}" aria-pressed="{str(w=="robot").lower()}">{k["nom"]}</button>' for w,k in PERSOS.items())
    for a,b in (('{{SVG}}',full['robot']),('{{PERSOS}}',choix),('{{SECTIONS}}',sec),('{{AUTRES}}',autres),('{{TOTAL}}',str(sum(len(liste(w)) for w in PERSOS)))): t=t.replace(a,b)
    return t
ecrit('index.html',page()); readme()
if '--autonome' in sys.argv:   # page en un seul fichier, sans chargement externe
    ecrit(sys.argv[sys.argv.index('--autonome')+1],page(''.join(f'<template data-perso="{w}">{full[w]}</template>' for w in PERSOS if w!='robot')))
