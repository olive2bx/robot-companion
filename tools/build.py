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
def markup(states):
    e=''.join(EYES[k] for k in EYES if any(k in ((USE[s][0],) if isinstance(USE[s][0],str) else USE[s][0]) for s in states))
    m=''.join(M[k] for k in M if any(USE[s][1]==k for s in states))
    p='\n'.join(P[s] for s in states if s in P)
    h=''.join(HELD[s] for s in states if s in HELD)
    return f'''<ellipse class="rbt-shadow rbt-o-shadow" cx="120" cy="217" rx="54" ry="6" fill="#0B1230" opacity=".16"/>
<g class="rbt-a-hop">
<g class="rbt-l rbt-l-limb" stroke-width="10"><path d="M105 190v14M135 190v14"/></g>
<g class="rbt-pose rbt-p-torso"><g class="rbt-a-torso rbt-o-torso">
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
<g class="rbt-a-mouth rbt-o-mouth">{m}</g>
</g></g>
<g class="rbt-pose rbt-p-al rbt-o-al"><g class="rbt-a-al rbt-o-al"><path class="rbt-l rbt-l-limb" stroke-width="11" d="M84 150L68 180"/><circle class="rbt-hand" cx="66" cy="184" r="10"/></g></g>
<g class="rbt-pose rbt-p-ar rbt-o-ar"><g class="rbt-a-ar rbt-o-ar"><path class="rbt-l rbt-l-limb" stroke-width="11" d="M156 150L172 180"/>{h}<circle class="rbt-hand" cx="174" cy="184" r="10"/></g></g>
</g></g>
<g class="rbt-pose rbt-p-fl"><rect class="rbt-a-fl rbt-o-fl rbt-shade" x="89" y="199" width="28" height="17" rx="8.5"/></g>
<g class="rbt-pose rbt-p-fr"><rect class="rbt-a-fr rbt-o-fr rbt-shade" x="123" y="199" width="28" height="17" rx="8.5"/></g>
</g>
{p}'''
def css(states):
    out=BASE; seen=set()
    for s in states:
        for l in S[s].strip().split('\n'):
            if l.startswith('@keyframes'):
                if l in seen: continue
                seen.add(l)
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
.rbt{{width:min(78vw,380px);height:auto}}nav{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:min(100%,380px)}}
button{{font:inherit;color:inherit;background:var(--c);border:2px solid transparent;border-radius:14px;padding:12px 4px;font-size:14px;cursor:pointer}}button[aria-pressed=true]{{border-color:#FFB43D}}button:focus-visible{{outline:3px solid #7F8FD0}}
</style></head><body>{full}<nav>{btn}</nav><script>
const r=document.querySelector('.rbt'),b=[...document.querySelectorAll('button')];
b.forEach(x=>x.onclick=()=>{{r.dataset.state=x.dataset.s;b.forEach(y=>y.setAttribute('aria-pressed',y===x))}});
</script></body></html>''')
