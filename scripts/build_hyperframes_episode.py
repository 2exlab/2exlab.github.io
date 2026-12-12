#!/usr/bin/env python3
"""Build a 16:9 HyperFrames project from the approved 2ex-lab Episode 01 package."""
from __future__ import annotations
import argparse, html, json, os, re, shutil, subprocess
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md"
WIDTH, HEIGHT, FPS = 1920, 1080, 30
FINAL_CAPTION_HOLD = 0.8
CAPTION_GAP_SECONDS = 0.08
# Semantic families follow D-013; exact master-image HEX values remain unverified.
COLORS = {"background": "midnightblue", "surface": "teal", "ink": "white",
          "muted": "lightsteelblue", "accent": "goldenrod"}
SCENE_RE = re.compile(
    r"^### Cena\s+(\d+)\s+—\s+([^\n]+?)\s+\(([^)]+)\)\s*\n\s*\*\*Narração\*\*\s*\n\s*“(.*?)”\s*\n\s*\*\*Tela:\*\*\s*“(.*?)”",
    re.M | re.S,
)

def tokens(value: str) -> list[str]:
    return re.findall(r"\w+", value.casefold(), flags=re.UNICODE)

def sentences(value: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", value.strip()) if part.strip()]

def parse_episode(markdown: str) -> list[dict[str, str]]:
    scenes = []
    for match in SCENE_RE.finditer(markdown):
        number, title, timing, narration, screen = match.groups()
        scenes.append({"number": int(number), "title": title.strip(), "timing_reference": timing.strip(),
                       "narration": " ".join(narration.split()).strip(), "screen": " ".join(screen.split()).strip()})
    if len(scenes) != 7:
        raise ValueError(f"O pacote do Episódio 01 deve conter 7 cenas; encontradas: {len(scenes)}.")
    if [s["number"] for s in scenes] != list(range(1, 8)):
        raise ValueError("As cenas precisam estar numeradas de 1 a 7, em sequência.")
    if any(not s["narration"] or not s["screen"] for s in scenes):
        raise ValueError("Cada cena precisa conter narração e texto de tela.")
    return scenes

def probe_duration(path: Path) -> float:
    result = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
        "-of","default=noprint_wrappers=1:nokey=1",str(path)],check=True,capture_output=True,text=True)
    duration = float(result.stdout.strip())
    if duration <= 0: raise ValueError("Duração de áudio inválida.")
    return duration

def observed_words(path: Path, duration: float):
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list): raise ValueError("Formato de transcrição inválido.")
    observed = []
    for item in payload:
        if not isinstance(item, dict): continue
        try: start, end = float(item["start"]), float(item["end"])
        except (KeyError, TypeError, ValueError): continue
        if 0 <= start <= end <= duration + .5:
            observed.extend((word,start,end) for word in tokens(str(item.get("text",""))))
    if not observed: raise ValueError("Transcrição sem palavras temporizadas.")
    return observed

def align(scenes, transcript: Path, duration: float):
    expected, sentence_rows, scene_ranges = [], [], []
    for scene in scenes:
        first = len(expected)
        for sentence in sentences(scene["narration"]):
            words = tokens(sentence)
            if words:
                start = len(expected); expected.extend(words)
                sentence_rows.append((sentence,start,len(expected),scene["number"]))
        scene_ranges.append((first,len(expected)))
    observed = observed_words(transcript,duration)
    matcher = SequenceMatcher(a=expected,b=[x[0] for x in observed],autojunk=False)
    mapping = {}
    for block in matcher.get_matching_blocks():
        for offset in range(block.size): mapping[block.a+offset] = block.b+offset
    coverage = len(mapping)/max(1,len(expected))
    if coverage < .80: raise ValueError(f"Correspondência roteiro/transcrição insuficiente ({coverage:.1%}).")
    def span(first,last):
        hits=[observed[mapping[i]] for i in range(first,last) if i in mapping]
        if not hits: raise ValueError("Trecho do roteiro não localizado na transcrição.")
        return max(0,min(x[1] for x in hits)-.04), min(duration,max(x[2] for x in hits)+.08)
    cues=[]
    for sentence,first,last,scene_no in sentence_rows:
        start,end=span(first,last)
        cues.append({"text":sentence,"start":start,"end":max(start+.25,end),"scene":scene_no})
    for index in range(len(cues)-1):
        safe_end=cues[index+1]["start"]-CAPTION_GAP_SECONDS
        if cues[index]["end"]>safe_end:
            if safe_end<=cues[index]["start"]+.25:
                raise ValueError("Frases consecutivas não permitem intervalo seguro de legenda; revise ou una as frases no roteiro.")
            cues[index]["end"]=safe_end
    spans=[span(a,b) for a,b in scene_ranges]
    boundaries=[0.0]
    for i in range(len(spans)-1):
        point=(spans[i][1]+spans[i+1][0])/2
        lo=boundaries[-1]+.5; hi=duration-.5*(len(spans)-i-1)
        if hi<lo: raise ValueError("Áudio curto demais para distribuir as cenas.")
        boundaries.append(max(lo,min(point,hi)))
    boundaries.append(duration)
    return [(boundaries[i],boundaries[i+1]-boundaries[i]) for i in range(len(scenes))],cues,coverage

def estimate(scenes):
    weights=[max(1,len(tokens(s["narration"]))) for s in scenes]
    durations=[max(4.0,n/2.35+1.0) for n in weights]
    timings=[]; cues=[]; cursor=0.0
    for scene,duration in zip(scenes,durations):
        timings.append((cursor,duration)); parts=sentences(scene["narration"])
        total=max(1,sum(len(tokens(x)) for x in parts)); local=cursor
        for part in parts:
            span=duration*len(tokens(part))/total
            cues.append({"text":part,"start":local,"end":local+span,"scene":scene["number"]}); local+=span
        cursor+=duration
    return timings,cues,cursor

def srt_time(seconds):
    ms=round(seconds*1000); hours,ms=divmod(ms,3600000); minutes,ms=divmod(ms,60000); secs,ms=divmod(ms,1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{ms:03}"

def wrap_caption(value,limit=58):
    words=value.split(); lines=[]; current=""
    for word in words:
        candidate=(current+" "+word).strip()
        if len(candidate)>limit and current: lines.append(current); current=word
        else: current=candidate
    if current: lines.append(current)
    if len(lines)>2:
        mid=(len(words)+1)//2; lines=[" ".join(words[:mid])," ".join(words[mid:])]
    return "\n".join(lines)

def diagram(index):
    if index in (1,6):
        return '<div class="diagram dual"><div class="path path-a">FACILIDADE EM UMA TAREFA</div><div class="path path-b">ESFORÇO EM OUTRA</div><div class="coexist">AS DUAS EXPERIÊNCIAS<br>NA MESMA PESSOA</div></div>'
    if index==2:
        return '<div class="diagram overlap"><div class="circle circle-a">POTENCIALIDADES</div><div class="circle circle-b">NECESSIDADES<br>DE APOIO</div><div class="overlap-label">2e</div></div>'
    if index==3:
        return '<div class="diagram metrics"><div class="metric"><strong>301</strong><span>crianças</span></div><div class="metric"><strong>7–16</strong><span>anos</span></div><div class="metric"><strong>FR</strong><span>França</span></div><div class="group-shapes"><span></span><span></span><span></span></div></div>'
    if index==4:
        return '<div class="diagram profile"><div class="sheet">FICHA DE AVALIAÇÃO</div><div class="expansion">→</div><div class="context"><span>CONTEXTO</span><span>MÚLTIPLAS DIMENSÕES</span></div></div>'
    if index==5:
        return '<div class="diagram cautions"><div>CONTEXTO FRANCÊS</div><div>DIVERGÊNCIAS RELATADAS</div><div>NECESSIDADE DE REPLICAÇÃO</div></div>'
    return '<div class="diagram closing"><strong>2ex-lab</strong><i></i><small>LEIA O ARTIGO</small></div>'

def caption_html(index,text_value):
    cid=f"caption-{index:03d}"; safe=html.escape(wrap_caption(text_value)).replace("\n","<br>")
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:transparent}}
#root{{position:absolute;inset:0;background:transparent}}
.caption{{position:absolute;left:12%;right:12%;bottom:7%;padding:18px 30px;border-radius:12px;background:rgba(0,0,0,.82);
color:white;font:600 44px/1.2 Inter,Arial,sans-serif;text-align:center;text-wrap:balance}}</style></head><body>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080"><div class="caption" data-hold>{safe}</div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines=window.__timelines||{{}};window.__timelines["{cid}"]=tl;</script>
</body></html>'''

def render_project(scenes, output: Path, voiceover: Path|None=None, transcript: Path|None=None):
    output.mkdir(parents=True,exist_ok=True); (output/"assets").mkdir(exist_ok=True)
    comps=output/"compositions"; comps.mkdir(exist_ok=True)
    if voiceover and not voiceover.is_file(): raise FileNotFoundError(voiceover)
    if transcript and not voiceover: raise ValueError("Transcrição exige narração correspondente.")
    voice_duration=probe_duration(voiceover) if voiceover else None
    if transcript:
        timings,cues,coverage=align(scenes,transcript,voice_duration)
        total=voice_duration
        if cues:
            cues[-1]["end"]=min(total,cues[-1]["end"]+FINAL_CAPTION_HOLD)
    else: timings,cues,total=estimate(scenes); coverage=None
    (output/"narration.txt").write_text("\n\n".join(s["narration"] for s in scenes)+"\n",encoding="utf-8")
    audio=""; voice_name=None
    if voiceover:
        voice_name="voiceover"+(voiceover.suffix.lower() or ".wav"); dest=output/"assets"/voice_name
        if voiceover.resolve()!=dest.resolve(): shutil.copy2(voiceover,dest)
        audio=f'<audio id="voiceover" class="clip" data-start="0" data-duration="{voice_duration:.3f}" data-track-index="1" src="assets/{voice_name}"></audio>'
    hosts=[]
    for scene,(start,duration) in zip(scenes,timings):
        i=scene["number"]; cid=f"scene-{i:02d}"
        title=html.escape(scene["title"]); screen=html.escape(scene["screen"])
        page=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
:root{{--navy:{COLORS['background']};--teal:{COLORS['surface']};--ink:{COLORS['ink']};--muted:{COLORS['muted']};--amber:{COLORS['accent']}}}
*{{box-sizing:border-box}}html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:var(--navy)}}
#root{{position:absolute;inset:0;background:var(--navy);color:var(--ink);font-family:Inter,Arial,sans-serif}}
.scene{{position:absolute;inset:0;padding:92px 132px 150px;display:grid;grid-template-columns:1.05fr .95fr;gap:70px;align-items:center;
background:radial-gradient(circle at 82% 46%,rgba(0,128,128,.22),transparent 38%),var(--navy)}}
.eyebrow{{font-size:32px;letter-spacing:.16em;text-transform:uppercase;color:var(--amber);font-weight:700;margin:0 0 32px}}
h1{{font-size:66px;line-height:1.08;letter-spacing:-.025em;margin:0 0 28px;max-width:850px;font-weight:700}}
.screen{{font-size:32px;line-height:1.35;color:var(--muted);max-width:820px;margin:0}}
.brand{{position:absolute;top:48px;right:132px;left:auto;bottom:auto;font-size:28px;letter-spacing:.08em;color:var(--amber);font-weight:800}}
.diagram{{height:540px;position:relative;display:flex;align-items:center;justify-content:center;color:var(--ink)}}
.path{{position:absolute;left:8%;right:8%;height:116px;border:3px solid var(--teal);border-radius:70px;display:flex;align-items:center;padding:0 34px;font-size:34px;letter-spacing:.1em;font-weight:700}}
.path-a{{top:10%}}.path-b{{bottom:10%;border-color:var(--amber);justify-content:flex-end}}
.coexist{{position:absolute;background:var(--navy);border:2px solid var(--muted);border-radius:16px;padding:24px 32px;text-align:center;font-size:34px;line-height:1.3;letter-spacing:.08em}}
.overlap .circle{{position:absolute;width:340px;height:340px;border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:32px;font-weight:700;line-height:1.3;border:3px solid var(--teal);background:rgba(0,128,128,.18)}}
.circle-a{{left:4%}}.circle-b{{right:4%;border-color:var(--amber)!important;background:rgba(218,165,32,.15)!important}}
.overlap-label{{position:absolute;top:0;left:50%;transform:translateX(-50%);z-index:2;background:var(--navy);border:2px solid var(--muted);border-radius:50%;width:90px;height:90px;display:grid;place-items:center;font-size:42px;font-weight:800}}
.metrics{{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr auto;gap:18px;align-items:stretch}}.metric{{border:2px solid var(--teal);border-radius:18px;padding:30px 16px;display:flex;flex-direction:column;justify-content:center;text-align:center}}
.metric:nth-child(2){{border-color:var(--amber)}}.metric strong{{font-size:65px;color:var(--amber)}}.metric span{{font-size:34px;color:var(--muted);margin-top:14px}}.group-shapes{{grid-column:1/-1;display:flex;justify-content:space-evenly;align-items:center;padding:8px}}.group-shapes span{{width:62px;height:62px;border:3px solid var(--teal);border-radius:50%;background:rgba(255,255,255,.04)}}.group-shapes span:nth-child(2){{border-color:var(--amber)}}
.profile{{flex-direction:row;gap:18px}}.profile .sheet,.profile .context{{padding:34px 26px;border:2px solid var(--teal);border-radius:14px;font-size:34px;letter-spacing:.08em;text-align:center;min-width:210px}}.profile .expansion{{font-size:52px;color:var(--amber)}}.profile .context{{display:flex;flex-direction:column;gap:24px;border-color:var(--amber)}}.profile .context span:last-child{{font-weight:800;color:var(--amber)}}
.cautions{{flex-direction:column;gap:28px}}.cautions div{{width:100%;padding:30px;border-left:8px solid var(--amber);background:rgba(255,255,255,.07);font-size:34px;letter-spacing:.08em}}
.closing{{flex-direction:column;gap:24px}}.closing strong{{font-size:94px;font-weight:800;letter-spacing:-.04em}}.closing i{{width:110px;height:8px;background:var(--amber);display:block}}
.closing small{{font-size:34px;letter-spacing:.12em;color:var(--muted)}}</style></head><body>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080"><section class="scene" data-hold>
<div id="{cid}-content"><p class="eyebrow">{title}</p><h1>{screen}</h1><p class="screen">EPISÓDIO 01 · DUPLA EXCEPCIONALIDADE</p></div>
{diagram(i)}<div class="brand">2ex-lab</div></section></div>
<script>const tl=gsap.timeline({{paused:true}});tl.fromTo("#{cid}-content",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.45,ease:"power2.out"}},0);
window.__timelines=window.__timelines||{{}};window.__timelines["{cid}"]=tl;</script></body></html>'''
        (comps/f"{cid}.html").write_text(page,encoding="utf-8")
        hosts.append(f'<div id="{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{start:.3f}" data-duration="{duration:.3f}" data-track-index="0" data-width="1920" data-height="1080"></div>')
    caption_hosts=[]; srt=[]
    for n,cue in enumerate(cues,1):
        cid=f"caption-{n:03d}"; (comps/f"{cid}.html").write_text(caption_html(n,cue["text"]),encoding="utf-8")
        caption_hosts.append(f'<div id="{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{cue["start"]:.3f}" data-duration="{max(.25,cue["end"]-cue["start"]):.3f}" data-track-index="2" data-width="1920" data-height="1080"></div>')
        srt.append(f'{n}\n{srt_time(cue["start"])} --> {srt_time(cue["end"])}\n{wrap_caption(cue["text"])}\n')
    html_doc=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>2ex-lab · Episódio 01</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>*{{box-sizing:border-box}}html,body{{margin:0;width:100%;height:100%;overflow:hidden;background:{COLORS['background']}}}
body{{font-family:Inter,Arial,sans-serif}}#episode-01{{position:relative;width:1920px;height:1080px;overflow:hidden}}</style></head><body>
<div id="episode-01" data-composition-id="episode-01" data-start="0" data-duration="{total:.3f}" data-fps="30" data-width="1920" data-height="1080">
{chr(10).join(hosts)}{chr(10).join(caption_hosts)}{audio}
<script>window.__timelines=window.__timelines||{{}};window.__timelines["episode-01"]=gsap.timeline({{paused:true}});</script></div></body></html>'''
    (output/"index.html").write_text(html_doc,encoding="utf-8")
    (output/"captions.srt").write_text("\n".join(srt),encoding="utf-8")
    metadata={"project":"2ex-lab-episode-01","source":"docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md",
      "composition":{"width":WIDTH,"height":HEIGHT,"fps":FPS,"duration_seconds":round(total,3)},"scene_count":len(scenes),
      "caption_count":len(cues),"voiceover":{"included":bool(voiceover),"file":voice_name,"voice":os.environ.get("HYPERFRAMES_TTS_VOICE","pf_dora") if voiceover else None,"speed":float(os.environ.get("HYPERFRAMES_TTS_SPEED","0.90")) if voiceover else None,"duration_seconds":voice_duration,"final_caption_hold_seconds":FINAL_CAPTION_HOLD if transcript else 0},
      "caption_timing":"local-whisper-word-aligned; burned-in and SRT; human review required" if transcript else "estimated; human review required",
      "transcript_alignment_coverage":round(coverage,4) if coverage is not None else None,"palette":COLORS,
      "palette_status":"semantic draft based on D-013; exact master-image values not verified",
      "publication_status":"internal-review-only","publish_authorized":False,"human_review_required":True}
    (output/"production.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (output/"README.md").write_text("# 2ex-lab — Episódio 01\n\nRender 16:9 de revisão. Narração e transcrição locais; legendas queimadas no MP4 e entregues em SRT. Artefato não aprovado para publicação.\n",encoding="utf-8")
    return metadata

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=DEFAULT_SOURCE)
    parser.add_argument("--output",type=Path,default=Path("artifacts/hyperframes/episode-01"))
    parser.add_argument("--voiceover",type=Path)
    parser.add_argument("--transcript-file",type=Path)
    args=parser.parse_args()
    scenes=parse_episode(args.source.read_text(encoding="utf-8"))
    result=render_project(scenes,args.output,args.voiceover,args.transcript_file)
    print(json.dumps({"output":str(args.output),**result},ensure_ascii=False,indent=2))

if __name__=="__main__": main()
