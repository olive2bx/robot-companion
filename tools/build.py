"""Génère svg/*.svg et apercu.html. Usage : python3 tools/build.py"""
import math, os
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
.rbt-o-torso{transform-origin:120px 198px}.rbt-o-head{transform-origin:120px 134px}.rbt-o-ant{transform-origin:120px 56px}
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
@ .rbt-p-torso{{transform:rotate(3deg)}}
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
def uses(s,i,k): return k==USE[s][i] if isinstance(USE[s][i],str) else k in USE[s][i]
def markup(states):
    e=''.join(EYES[k] for k in EYES if any(uses(s,0,k) for s in states))
    m=''.join(M[k] for k in M if any(uses(s,1,k) for s in states))
    p='\n'.join(P[s] for s in states if s in P)
    b=''.join(BACK[s] for s in states if s in BACK)
    hl,hd,tb,ft=(''.join(D[s] for s in states if s in D) for D in (HELD_L,HEAD,TORSO,FRONT))
    h=''.join(HELD[s] for s in states if s in HELD)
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
def svg(states,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" class="rbt" data-state="{states[0]}" viewBox="0 0 240 240" width="240" height="240" role="img" aria-label="{title}">\n<style>{css(states)}</style>\n<g transform="translate(0 14)">\n{markup(states)}\n</g>\n</svg>\n'
for s,t in STATES.items(): open(f'svg/robot-{s}.svg','w',encoding='utf-8').write(svg([s],t))
full=svg(list(STATES),'Robot companion'); open('svg/robot-complet.svg','w',encoding='utf-8').write(full)
btn=''.join(f'<button data-s="{s}" aria-pressed="{str(s=="attendre").lower()}">{LABELS.get(s,s.capitalize())}</button>' for s in STATES)
open('apercu.html','w',encoding='utf-8').write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Aperçu du robot</title><style>
:root{{color-scheme:light dark;--b:#EDF1FA;--t:#1E2943;--c:#fff}}@media(prefers-color-scheme:dark){{:root{{--b:#141B2E;--t:#EDF1FA;--c:#25304D}}}}
body{{margin:0;min-height:100vh;box-sizing:border-box;padding:24px 16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;background:var(--b);color:var(--t);font:600 16px system-ui,sans-serif}}
.rbt{{width:min(78vw,340px);height:auto;position:sticky;top:0;z-index:1;background:var(--b);box-shadow:-40vw 0 var(--b),40vw 0 var(--b);flex:none}}nav{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:min(100%,380px)}}
button{{font:inherit;color:inherit;background:var(--c);border:2px solid transparent;border-radius:14px;padding:12px 4px;font-size:14px;cursor:pointer}}button[aria-pressed=true]{{border-color:#FFB43D}}button:focus-visible{{outline:3px solid #7F8FD0}}
</style></head><body>{full}<nav>{btn}</nav><script>
const r=document.querySelector('.rbt'),b=[...document.querySelectorAll('button')];
b.forEach(x=>x.onclick=()=>{{r.dataset.state=x.dataset.s;b.forEach(y=>y.setAttribute('aria-pressed',y===x))}});
</script></body></html>''')
