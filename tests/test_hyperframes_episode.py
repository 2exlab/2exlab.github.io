import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from scripts.build_hyperframes_episode import parse_episode, render_project, align

SOURCE = Path(__file__).resolve().parents[1] / "docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md"

class HyperFramesEpisodeTests(unittest.TestCase):
    def setUp(self):
        self.markdown = SOURCE.read_text(encoding="utf-8")
        self.scenes = parse_episode(self.markdown)

    def test_parses_seven_scenes_from_approved_package(self):
        self.assertEqual(len(self.scenes), 7)
        self.assertIn("301 crianças", self.scenes[2]["narration"])
        self.assertIn("França", self.scenes[2]["screen"])
        self.assertIn("novo critério diagnóstico", self.scenes[4]["narration"])

    def test_rejects_missing_scene_screen_text(self):
        altered = self.markdown.replace(
            "**Tela:** “Altas habilidades podem coexistir com dificuldades de aprendizagem.”",
            "**Tela:** “ ”",
        )
        with self.assertRaises(ValueError):
            parse_episode(altered)

    def test_generates_landscape_composition_and_caption_tracks(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "episode"
            metadata = render_project(self.scenes, output)
            html_doc = (output / "index.html").read_text(encoding="utf-8")
            srt = (output / "captions.srt").read_text(encoding="utf-8")
            self.assertIn('id="episode-01" data-composition-id="episode-01"', html_doc)
            self.assertIn('data-width="1920" data-height="1080"', html_doc)
            self.assertIn('data-track-index="2"', html_doc)
            self.assertIn("1920px", html_doc)
            self.assertIn("FACILIDADE EM UMA TAREFA", (output / "compositions/scene-01.html").read_text(encoding="utf-8"))
            self.assertIn("POTENCIALIDADES", (output / "compositions/scene-02.html").read_text(encoding="utf-8"))
            self.assertIn("301", (output / "compositions/scene-03.html").read_text(encoding="utf-8"))
            self.assertIn("group-shapes", (output / "compositions/scene-03.html").read_text(encoding="utf-8"))
            self.assertIn("DIVERGÊNCIAS RELATADAS", (output / "compositions/scene-05.html").read_text(encoding="utf-8"))
            self.assertIn("LEIA O ARTIGO", (output / "compositions/scene-07.html").read_text(encoding="utf-8"))
            scene1 = (output / "compositions/scene-01.html").read_text(encoding="utf-8")
            self.assertIn("top:48px;right:132px", scene1)
            self.assertIn("font-size:32px", scene1)
            caption = (output / "compositions/caption-001.html").read_text(encoding="utf-8")
            self.assertIn("font:600 44px/1.2", caption)
            self.assertNotIn("bottom:58px", scene1)
            self.assertIn(".path-a{top:10%}", scene1)
            scene2 = (output / "compositions/scene-02.html").read_text(encoding="utf-8")
            self.assertIn(".overlap-label{position:absolute;top:0;left:50%", scene2)
            self.assertEqual(metadata["composition"]["width"], 1920)
            self.assertEqual(metadata["composition"]["height"], 1080)
            self.assertEqual(metadata["scene_count"], 7)
            self.assertFalse(metadata["publish_authorized"])
            self.assertIn("-->", srt)
            self.assertEqual(len(list((output / "compositions").glob("scene-*.html"))), 7)
            self.assertGreater(len(list((output / "compositions").glob("caption-*.html"))), 7)

    def test_aligns_narration_and_builds_sentence_subtitles(self):
        with tempfile.TemporaryDirectory() as temp:
            transcript = Path(temp) / "transcript.json"
            transcript.write_text(
                """[
                  {"text":"Olá","start":0.10,"end":0.25},
                  {"text":"mundo.","start":0.26,"end":0.50},
                  {"text":"Como","start":0.80,"end":0.95},
                  {"text":"você","start":0.96,"end":1.10},
                  {"text":"está?","start":1.11,"end":1.30}
                ]""",
                encoding="utf-8",
            )
            scenes = [{"number":1,"title":"Teste","timing_reference":"0:00",
                       "narration":"Olá mundo. Como você está?","screen":"Teste."}]
            timings, cues, coverage = align(scenes, transcript, 1.5)
            self.assertEqual(coverage, 1.0)
            self.assertEqual(len(cues), 2)
            self.assertEqual(cues[0]["text"], "Olá mundo.")
            self.assertEqual(cues[1]["text"], "Como você está?")
            self.assertEqual(len(timings), 1)

    def test_consecutive_caption_cues_keep_a_safe_gap(self):
        with tempfile.TemporaryDirectory() as temp:
            transcript = Path(temp) / "transcript.json"
            transcript.write_text(
                """[
                  {"text":"Olá","start":0.10,"end":0.70},
                  {"text":"mundo.","start":0.71,"end":0.95},
                  {"text":"Como","start":0.90,"end":1.00},
                  {"text":"você","start":1.01,"end":1.10},
                  {"text":"está?","start":1.11,"end":1.30}
                ]""",
                encoding="utf-8",
            )
            scenes = [{"number":1,"title":"Teste","timing_reference":"0:00",
                       "narration":"Olá mundo. Como você está?","screen":"Teste."}]
            _, cues, coverage = align(scenes, transcript, 1.5)
            self.assertEqual(coverage, 1.0)
            self.assertGreaterEqual(cues[1]["start"]-cues[0]["end"]+1e-6, 0.08)
            self.assertGreaterEqual(cues[0]["end"]-cues[0]["start"], 0.25)

    def test_final_caption_hold_stays_inside_padded_audio(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            voiceover = root / "voice.wav"
            voiceover.write_bytes(b"synthetic")
            transcript = root / "transcript.json"
            transcript.write_text(
                '[{"text":"Olá","start":0.10,"end":0.30},'
                '{"text":"mundo.","start":1.00,"end":1.50}]',
                encoding="utf-8",
            )
            scenes = [{"number":1,"title":"Teste","timing_reference":"0:00",
                       "narration":"Olá mundo.","screen":"Teste."}]
            output = root / "episode"
            with patch("scripts.build_hyperframes_episode.probe_duration", return_value=2.3):
                metadata = render_project(scenes, output, voiceover, transcript)
            html_doc = (output / "index.html").read_text(encoding="utf-8")
            self.assertIn('data-duration="2.300"', html_doc)
            self.assertAlmostEqual(metadata["composition"]["duration_seconds"], 2.3)
            self.assertAlmostEqual(metadata["voiceover"]["duration_seconds"], 2.3)
            self.assertEqual(metadata["voiceover"]["final_caption_hold_seconds"], 0.8)

    def test_escapes_source_markup(self):
        scenes = [{"number":1,"title":"Teste","timing_reference":"0:00",
                   "narration":"Texto seguro.","screen":"<script>alert(1)</script>"}]
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "episode"
            render_project(scenes, output)
            page = (output / "compositions/scene-01.html").read_text(encoding="utf-8")
            self.assertIn("&lt;script&gt;", page)
            self.assertNotIn("<script>alert(1)</script>", page)

if __name__ == "__main__":
    unittest.main()
