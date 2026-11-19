#!/usr/bin/env python3
"""Reduce a LaTeX source to exactly the text that reaches the PDF.

    python3 strip_comments.py SRC DST [LINEMAP]

Removes, in this order: everything after \\end{document}; every `comment`
environment; every `%`-comment.  Writes the result to DST and, if LINEMAP is
given, a TSV mapping each line of DST back to its line in SRC.

Two rules keep the output byte-identical to the original once typeset:

* A `%` glued to the preceding character suppresses the newline, so the note
  is removed but a bare `%` is left in its place.  A `%` with whitespace before
  it does not, so the whole tail goes.
* A line that is nothing but a comment is deleted, not blanked: a blank line
  would start a new paragraph.

Refuses to run on a file it cannot strip safely (verbatim-like material, an
unbalanced `comment` environment, a `comment` delimiter sharing its line).
Always verify the result by compiling both files and diffing `pdftotext`.
"""
import re
import sys

VERBATIM = re.compile(r'\\begin\{(verbatim|lstlisting|minted|alltt)\}|\\verb[^a-zA-Z]')


def first_unescaped_percent(line):
    """Index of the first `%` that starts a comment, or -1."""
    for m in re.finditer('%', line):
        i = m.start()
        backslashes = len(line[:i]) - len(line[:i].rstrip('\\'))
        if backslashes % 2 == 0:
            return i
    return -1


def strip(text):
    lines = text.split('\n')

    end = next((i for i, l in enumerate(lines) if l.strip() == r'\end{document}'), None)
    if end is None:
        raise SystemExit(r'no \end{document} found')
    dropped_tail = len(lines) - end - 1
    lines = lines[:end + 1]

    for i, l in enumerate(lines, start=1):
        if VERBATIM.search(l):
            raise SystemExit(f'line {i}: verbatim-like material; strip by hand')
        s = l.strip()
        if s.startswith((r'\begin{comment}', r'\end{comment}')) and s not in (
                r'\begin{comment}', r'\end{comment}'):
            raise SystemExit(f'line {i}: comment delimiter shares its line')

    out, lmap, in_comment = [], [], False
    for i, l in enumerate(lines, start=1):
        s = l.strip()
        if s == r'\begin{comment}':
            if in_comment:
                raise SystemExit(f'line {i}: nested comment environment')
            in_comment = True
            continue
        if s == r'\end{comment}':
            if not in_comment:
                raise SystemExit(f'line {i}: \\end{{comment}} without a begin')
            in_comment = False
            continue
        if in_comment:
            continue

        j = first_unescaped_percent(l)
        if j == -1:
            new = l
        else:
            head = l[:j]
            if head.strip() == '':
                continue                      # the whole line was a comment
            new = head + ('%' if head[-1] not in ' \t' else '')
            if not new.endswith('%'):
                new = new.rstrip()
        out.append(new)
        lmap.append(i)

    if in_comment:
        raise SystemExit('unbalanced comment environment')
    return out, lmap, dropped_tail


def main():
    if not 3 <= len(sys.argv) <= 4:
        raise SystemExit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    text = open(src, encoding='utf-8').read()
    out, lmap, dropped_tail = strip(text)
    open(dst, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    if len(sys.argv) == 4:
        with open(sys.argv[3], 'w', encoding='utf-8') as f:
            f.write('clean_line\toriginal_line\n')
            for k, o in enumerate(lmap, start=1):
                f.write(f'{k}\t{o}\n')
    print(f'{src}: {len(text.splitlines())} lines')
    print(f'dropped after \\end{{document}}: {dropped_tail}')
    print(f'{dst}: {len(out)} lines')


if __name__ == '__main__':
    main()
