#!/usr/bin/env python3
"""Word-frequency list of the printed text of a LaTeX source.

A misspelling is almost always a word that occurs once or twice while its
correct form occurs often, so the tail of this list is the candidate list for
the spelling pass.

What is stripped, because none of it is printed as prose: `%` comments, the
`comment` environment, everything after `\\end{document}`, math (`$...$`,
`$$...$$`, `\\(...\\)`, `\\[...\\]`, and the usual math environments), macro
names, label/ref/cite/url arguments, and verbatim-like environments.

    python3 words.py main.tex --max-count 3
    python3 words.py main.tex --max-count 3 --min-length 4
"""

import argparse
import re
import sys
from collections import defaultdict

MATH_ENVS = (
    "equation", "align", "gather", "multline", "flalign", "eqnarray",
    "displaymath", "math", "alignat", "split", "array", "cases",
)
VERBATIM_ENVS = ("verbatim", "lstlisting", "minted", "comment", "filecontents")

ARG_ONLY_MACROS = (
    "label", "ref", "cref", "Cref", "eqref", "autoref", "pageref", "nameref",
    "cite", "citep", "citet", "nocite", "bibliography", "bibliographystyle",
    "input", "include", "usepackage", "documentclass", "url", "href",
    "newcommand", "renewcommand", "DeclareMathOperator", "hyperlink",
    "hypertarget", "RequirePackage", "includegraphics", "bibitem",
)


def strip(text):
    """Return the source with everything that is not printed prose blanked out.

    Blanking keeps the byte offsets, so the line numbers stay honest.
    """
    def blank(match):
        return re.sub(r"[^\n]", " ", match.group(0))

    end = re.search(r"\\end\{document\}", text)
    if end:
        text = text[: end.start()] + re.sub(r"[^\n]", " ", text[end.start():])

    # `%` comments, honouring the escaped `\%`.
    text = re.sub(r"(?<!\\)%[^\n]*", blank, text)

    for env in VERBATIM_ENVS + MATH_ENVS:
        text = re.sub(
            r"\\begin\{" + env + r"\*?\}.*?\\end\{" + env + r"\*?\}",
            blank, text, flags=re.S,
        )

    text = re.sub(r"\$\$.*?\$\$", blank, text, flags=re.S)
    text = re.sub(r"(?<!\\)\$.*?(?<!\\)\$", blank, text, flags=re.S)
    text = re.sub(r"\\\[.*?\\\]", blank, text, flags=re.S)
    text = re.sub(r"\\\(.*?\\\)", blank, text, flags=re.S)

    # Macros whose argument is a name, not prose.
    text = re.sub(
        r"\\(?:" + "|".join(ARG_ONLY_MACROS) + r")\b\s*(\[[^\]]*\])?(\{[^{}]*\})*",
        blank, text,
    )

    # Macro names themselves; their braced arguments stay, being often prose.
    text = re.sub(r"\\[a-zA-Z@]+\*?", blank, text)
    text = re.sub(r"\\.", blank, text)

    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--max-count", type=int, default=3,
                    help="print only words occurring at most this many times")
    ap.add_argument("--min-length", type=int, default=3)
    args = ap.parse_args()

    where = defaultdict(list)
    for path in args.files:
        with open(path, encoding="utf-8", errors="replace") as handle:
            text = strip(handle.read())
        for lineno, line in enumerate(text.split("\n"), 1):
            for word in re.findall(r"[A-Za-z][A-Za-z'\u00c0-\u024f-]*", line):
                if len(word) >= args.min_length:
                    where[word].append("%s:%d" % (path, lineno))

    rare = [(len(v), w, v) for w, v in where.items() if len(v) <= args.max_count]
    rare.sort(key=lambda item: (item[0], item[1].lower()))
    for count, word, lines in rare:
        print("%3d  %-28s %s" % (count, word, " ".join(lines[:6])))
    print("\n%d words at most %d time(s), out of %d distinct words."
          % (len(rare), args.max_count, len(where)), file=sys.stderr)


if __name__ == "__main__":
    main()
