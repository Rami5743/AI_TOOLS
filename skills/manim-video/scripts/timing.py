"""Read a scene's timing.json and keep an explicit clock while building it.

    T = Timing(__file__)
    T.cue(3).start      # absolute start of cue 3, in seconds
    T.play(self, anim, at=5.10, run_time=0.8)   # waits until 5.10, then plays
    T.finish(self)      # waits until the planned duration
"""
import json, os


class _Span:
    def __init__(self, start, end):
        self.start, self.end = start, end


class Timing:
    def __init__(self, scene_file):
        here = os.path.dirname(os.path.abspath(scene_file))
        with open(os.path.join(here, "timing.json"), encoding="utf-8") as f:
            data = json.load(f)
        self.duration = data["duration"]
        self.cues = {c["n"]: _Span(c["start"], c["end"]) for c in data["cues"]}
        self.pauses = [(e["label"], _Span(e["start"], e["end"])) for e in data["events"] if e["kind"] == "pause"]
        self.clock = 0.0

    def cue(self, n):
        return self.cues[n]

    def pause(self, key):
        """A pause by its index or by a substring of its label."""
        if isinstance(key, int):
            return self.pauses[key][1]
        hits = [span for label, span in self.pauses if key in label]
        if len(hits) != 1:
            raise KeyError(f"{len(hits)} pauses match {key!r}")
        return hits[0]

    @staticmethod
    def now(scene):
        """Seconds of video actually rendered so far. Using this rather than a
        running sum of run_times absorbs the rounding of every animation to
        whole frames, so the scene cannot drift."""
        return scene.renderer.time

    def wait_until(self, scene, t):
        dt = round(t - self.now(scene), 4)
        if dt > 1e-3:
            scene.wait(dt)
        elif dt < -0.05:
            raise RuntimeError(f"timeline overrun: at {self.now(scene):.3f}, asked to wait until {t:.3f}")

    def play(self, scene, *anims, at=None, run_time=1.0, **kw):
        if at is not None:
            self.wait_until(scene, at)
        scene.play(*anims, run_time=run_time, **kw)

    def finish(self, scene):
        self.wait_until(scene, self.duration)
