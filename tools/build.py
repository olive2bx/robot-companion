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
def markup(states):
    e=''.join(EYES[k] for k in EYES if any(USE[s][0]==k for s in states))
    m=''.join(M[k] for k in M if any(USE[s][1]==k for s in states))
    p='\n'.join(P[s] for s in states if s in P)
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
<g class="rbt-pose rbt-p-al rbt-o-al"><g class="rbt-a-al rbt-o-al"><path class="rbt-l rbt-l-limb" stroke-width="11" d="M84 150L68 180"/><circle class="rbt-shell" cx="66" cy="184" r="10"/></g></g>
<g class="rbt-pose rbt-p-ar rbt-o-ar"><g class="rbt-a-ar rbt-o-ar"><path class="rbt-l rbt-l-limb" stroke-width="11" d="M156 150L172 180"/><circle class="rbt-shell" cx="174" cy="184" r="10"/></g></g>
</g></g>
<g class="rbt-pose rbt-p-fl"><rect class="rbt-a-fl rbt-o-fl rbt-shade" x="89" y="199" width="28" height="17" rx="8.5"/></g>
<g class="rbt-pose rbt-p-fr"><rect class="rbt-shade" x="123" y="199" width="28" height="17" rx="8.5"/></g>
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
    return f'<svg xmlns="http://www.w3.org/2000/svg" class="rbt" data-state="{states[0]}" viewBox="0 -14 240 240" width="240" height="240" role="img" aria-label="{title}">\n<style>{css(states)}</style>\n{markup(states)}\n</svg>\n'
for s,t in STATES.items(): open(f'svg/robot-{s}.svg','w',encoding='utf-8').write(svg([s],t))
full=svg(list(STATES),'Robot companion'); open('svg/robot-complet.svg','w',encoding='utf-8').write(full)
btn=''.join(f'<button data-s="{s}" aria-pressed="{str(s=="attendre").lower()}">{s.capitalize()}</button>' for s in STATES)
open('apercu.html','w',encoding='utf-8').write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Aperçu du robot</title><style>
:root{{color-scheme:light dark;--b:#EDF1FA;--t:#1E2943;--c:#fff}}@media(prefers-color-scheme:dark){{:root{{--b:#141B2E;--t:#EDF1FA;--c:#25304D}}}}
body{{margin:0;min-height:100vh;box-sizing:border-box;padding:24px 16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;background:var(--b);color:var(--t);font:600 16px system-ui,sans-serif}}
.rbt{{width:min(78vw,380px);height:auto}}nav{{display:grid;grid-template-columns:1fr 1fr;gap:10px;width:min(100%,380px)}}
button{{font:inherit;color:inherit;background:var(--c);border:2px solid transparent;border-radius:14px;padding:14px;cursor:pointer}}button[aria-pressed=true]{{border-color:#FFB43D}}button:focus-visible{{outline:3px solid #7F8FD0}}
</style></head><body>{full}<nav>{btn}</nav><script>
const r=document.querySelector('.rbt'),b=[...document.querySelectorAll('button')];
b.forEach(x=>x.onclick=()=>{{r.dataset.state=x.dataset.s;b.forEach(y=>y.setAttribute('aria-pressed',y===x))}});
</script></body></html>''')
