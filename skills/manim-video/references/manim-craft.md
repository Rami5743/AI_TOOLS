# Manim craft

Manim Community Edition. Verified against **0.22.1**.

## The style is the default

The look asked for is 3Blue1Brown's, and Manim's defaults already are it:
black background, white strokes, `BLUE`/`YELLOW`/`GREEN`/`RED` for accents,
`MathTex` set in Computer Modern. So **set no theme and import no style file.**
Every line of configuration spent on appearance is a line that moves the video
away from the target.

What is worth setting, and nothing else:

| Setting | Where | Value |
|---|---|---|
| resolution and frame rate | the render command | `-qm` while working, `-qh` for the approved take |
| colour of an object that carries meaning | at construction | from the built-in palette |
| `font_size` | at construction | the defaults are tuned for 1080p, change one only when a label does not fit |

The frame is 8 units high and `config.frame_width` wide — 14.22 at 16:9. An
object placed past ±7.1 horizontally or ±4 vertically is off screen, and that is
the single most common defect in a first draft.

## The idioms worth using

| Want | Use |
|---|---|
| a formula | `MathTex(r"…")` — raw string, always |
| a formula with prose in it | `MathTex(r"\pi(x)=\#\{p\le x\}")`, prose inside `\text{…}` |
| one formula turning into another | `TransformMatchingTex(a, b)` |
| a label following an object | `always_redraw(lambda: label.next_to(dot, UP))` |
| a number counting up | `DecimalNumber` with a `ValueTracker` and `add_updater` |
| a graph | `Axes(...)` then `axes.plot(f, x_range=…)` |
| a point on a graph | `axes.c2p(x, y)` — never raw coordinates |
| drawing a curve left to right | `Create(curve, run_time=t, rate_func=linear)` |
| highlighting part of a formula | `tex[0][3:7].set_color(YELLOW)`, or index by `substrings_to_isolate` |
| stacking objects | `VGroup(...).arrange(DOWN, buff=0.4)` |
| fitting a group to the frame | `group.scale_to_fit_width(12)` |

`rate_func=linear` matters more than it looks. Manim's default easing makes an
animation start and end slowly, which is right for a move and wrong for anything
the narration tracks in real time — a curve being traced, a counter climbing.

## Timing

`self.play(..., run_time=t)` and `self.wait(t)` are the only two clocks, and
their sum is the scene's duration. Build the scene so that the sum is exactly
the duration in `description.md`:

```python
CUES = [(0.8, 3.4), (3.55, 6.9), ...]   # (start, end) per subtitle, seconds

def hold_until(scene, t, clock):
    """Wait until absolute time t. Returns the new clock."""
    dt = round(t - clock, 3)
    if dt > 0:
        scene.wait(dt)
    return max(t, clock)
```

Carrying an explicit clock through `construct` is worth the few extra lines: it
makes a drift visible in the source rather than in the finished render, and it
makes the timeline table of the plan checkable line by line.

## Hebrew on screen

Hebrew goes through `Text`, never through `Tex` or `MathTex`. `Text` is rendered
by Pango, which applies the bidirectional algorithm and shapes the letters
correctly. `Tex` would need XeLaTeX and a Hebrew language package, which this
toolchain does not install.

```python
Text("כמה מספרים ראשוניים יש עד איקס?", font="DejaVu Sans", font_size=40)
```

Name the font. `DejaVu Sans` and `FreeSerif` both cover Hebrew and both are
installed by `references/environment.md`; the default font may not. Verified:
both render the line above with the letters in the right order and the question
mark on the left.

A line that mixes Hebrew with a formula is two mobjects, not one — a `Text` for
the Hebrew and a `MathTex` for the formula, arranged with `VGroup(...).arrange`.
Putting a formula inside a Hebrew `Text` gets it reordered.

## Pitfalls

- **A `MathTex` that fails to compile** stops the render with the LaTeX log
  attached. Read the log. It is almost always an unescaped backslash from
  forgetting the `r` prefix, or a package the template does not load.
- **Indexing into a `MathTex`** is by glyph, and the glyph count is not the
  character count. Use `substrings_to_isolate=[...]` at construction and index
  by substring, or print `len(tex[0])` once and index from what you see.
- **`Transform` between objects of different shape** produces a smear. Use
  `TransformMatchingTex` for formulas and `ReplacementTransform` when the old
  object should stop existing.
- **An object added with `self.add` and never removed** survives into the next
  `self.play` and into screenshots. If the plan says the scene leaves it behind,
  that is correct. If not, `FadeOut` it.
- **`always_redraw` with a closure over a loop variable** captures the last
  value. Bind it with a default argument.
- **Partial movie files** are cached under `media/videos/…/partial_movie_files`
  and are reused. After editing a scene, if the render looks unchanged, pass
  `--disable_caching`.
- **Rendering at `-qh` is roughly eight times `-qm`.** Stay at `-qm` for the
  whole fix loop and go to `-qh` once.

## The render commands

```bash
# draft, while fixing: 1280x720 at 30 fps
/opt/manim-venv/bin/manim -qm --media_dir ./media scene.py SceneName

# a single frame, for checking a layout without rendering the animation
/opt/manim-venv/bin/manim -qm -s --media_dir ./media scene.py SceneName

# the approved take: 1920x1080 at 60 fps, written where the plan wants it
/opt/manim-venv/bin/manim -qh --media_dir ./media \
  -o ../../out/02-counting-primes.mp4 scene.py SceneName
```

`-o` is relative to the media directory's video folder, so check where the file
actually landed rather than trusting the flag. Manim prints the absolute path of
what it wrote on the last `INFO` line, and that line is the one to believe.
