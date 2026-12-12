#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUTPUT="${1:-$ROOT/artifacts/hyperframes/episode-01}"
[[ "$OUTPUT" == /* ]] || OUTPUT="$ROOT/$OUTPUT"
for command in python3 node npx ffmpeg ffprobe; do
  command -v "$command" >/dev/null 2>&1 || { echo "Comando obrigatório ausente: $command" >&2; exit 1; }
done
python3 -c 'import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)' || { echo "Python >=3.10 obrigatório." >&2; exit 1; }
node -e 'const [a,b]=process.versions.node.split(".").map(Number); if(a<22||(a===22&&b<19)){console.error("Node.js >=22.19.0 obrigatório");process.exit(1)}'
export HYPERFRAMES_NO_TELEMETRY=1
# Reuse this renderer for other seven-scene editorial packages without changing the default episode.
EPISODE_SOURCE="${HYPERFRAMES_EPISODE_SOURCE:-$ROOT/docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md}"
python3 "$ROOT/scripts/build_hyperframes_episode.py" --source "$EPISODE_SOURCE" --output "$OUTPUT"
REPORTS="$OUTPUT/reports"; mkdir -p "$REPORTS" "$OUTPUT/assets"
cd "$OUTPUT"
npx --yes hyperframes@0.10.15 browser ensure
npx --yes hyperframes@0.10.15 doctor --json > "$REPORTS/doctor.json"
python3 - "$REPORTS/doctor.json" <<'PY'
import json,sys
from pathlib import Path
report=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
checks={item.get("name"):item.get("ok") for item in report.get("checks",[])}
missing=[name for name in ("FFmpeg","FFprobe") if checks.get(name) is not True]
if missing: raise SystemExit("Pré-requisitos HyperFrames ausentes: "+", ".join(missing))
PY
VOICE_ENV="$OUTPUT/.venv"
python3 -m venv "$VOICE_ENV"
"$VOICE_ENV/bin/python" -m pip install --disable-pip-version-check --quiet kokoro-onnx soundfile
export HYPERFRAMES_PYTHON="$VOICE_ENV/bin/python"
RAW_VOICEOVER="$OUTPUT/assets/voiceover-raw.wav"
VOICEOVER="$OUTPUT/assets/voiceover.wav"
TTS_VOICE="${HYPERFRAMES_TTS_VOICE:-pf_dora}"
# Conversational default; keep the selected Brazilian Portuguese voice unchanged.
# A candidate MP4 is retained by the workflow for human review even when the editorial duration gate rejects it.
TTS_SPEED="${HYPERFRAMES_TTS_SPEED:-0.90}"
export HYPERFRAMES_TTS_VOICE="$TTS_VOICE"
export HYPERFRAMES_TTS_SPEED="$TTS_SPEED"
npx --yes hyperframes@0.10.15 tts --text-file "$OUTPUT/narration.txt" \
  --voice "$TTS_VOICE" --lang pt-br --speed "$TTS_SPEED" --output "$RAW_VOICEOVER" --json > "$REPORTS/tts.json"
python3 - "$REPORTS/tts.json" <<'PY'
import json,sys
from pathlib import Path
result=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
if result.get("langApplied") is not True: raise SystemExit("Fonemização pt-BR não confirmada; render interrompido.")
if float(result.get("durationSeconds",0))<=0: raise SystemExit("Duração de narração inválida.")
PY
ffmpeg -hide_banner -loglevel error -y -i "$RAW_VOICEOVER" -af "apad=pad_dur=0.8" -c:a pcm_s16le "$VOICEOVER"
npx --yes hyperframes@0.10.15 transcribe "$VOICEOVER" --dir "$OUTPUT" \
  --engine whisper --model tiny --language pt --json > "$REPORTS/transcribe.json"
python3 "$ROOT/scripts/build_hyperframes_episode.py" --source "$EPISODE_SOURCE" --output "$OUTPUT" \
  --voiceover "$VOICEOVER" --transcript-file "$OUTPUT/transcript.json"
CHECK_EXIT=0
npx --yes hyperframes@0.10.15 check --json --at-transitions > "$REPORTS/check.json" || CHECK_EXIT=$?
python3 - "$REPORTS/check.json" "$CHECK_EXIT" <<'PY'
import json,sys
from pathlib import Path
report=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
for section in ("lint","runtime","layout","motion","contrast","craft","audio"):
    item=report.get(section)
    if isinstance(item,dict):
        print(f"{section}: errors={item.get('errorCount',0)} warnings={item.get('warningCount',0)}")
for section in ("layout","craft"):
    item=report.get(section)
    if isinstance(item,dict):
        print(f"{section}_detail=" + json.dumps(item, ensure_ascii=False))
layout=report.get("layout",{})
overlaps=[finding for finding in layout.get("findings",[]) if finding.get("code") in ("content_overlap","text_occluded")]
if (int(sys.argv[2])!=0 or report.get("ok") is not True or report.get("browserSkipped") is not False
    or layout.get("errorCount",0)>0 or layout.get("warningCount",0)>0 or overlaps):
    raise SystemExit("HyperFrames check não passou: sobreposição/oclusão ou warning de layout; detalhes preservados em reports/check.json.")
PY
npx --yes hyperframes@0.10.15 snapshot --at 0,3,8
mkdir -p "$OUTPUT/renders"
VIDEO="$OUTPUT/renders/episode-01-review.mp4"
npx --yes hyperframes@0.10.15 render --quality draft --output "$VIDEO"
test -s "$VIDEO"
DIMENSIONS="$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$VIDEO")"
[[ "$DIMENSIONS" == "1920x1080" ]] || { echo "Dimensões inesperadas: $DIMENSIONS" >&2; exit 1; }
ffprobe -v error -select_streams a:0 -show_entries stream=codec_type -of csv=p=0 "$VIDEO" | grep -qx audio
DURATION="$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$VIDEO")"
python3 - "$DURATION" <<'PY'
import sys
duration=float(sys.argv[1])
if not 150 <= duration <= 195: raise SystemExit(f"Duração fora do intervalo editorial previsto (150–195 s): {duration:.2f}s")
PY
printf '\nRender de revisão pronto: %s\nDimensões: %s\nDuração: %s s\n' "$VIDEO" "$DIMENSIONS" "$DURATION"
printf 'Nenhum upload, deploy, compartilhamento público ou publicação foi realizado.\n'
