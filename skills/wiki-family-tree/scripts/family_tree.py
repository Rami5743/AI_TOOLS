"""Build the wikitext of a Hebrew-Wikipedia family tree drawn with {{תרשים}}.

Every line cell is made of the new-toolbar parts ({{קטע}}, {{פינה}},
{{ממלא מקום}}), never {{מרצפת}}. Junctions are rounded the way the
Transform-tree converter does it: the line that passes through stays
straight, and every other arm bends toward the source of the line (the parent).

Columns are table cells. The table is right-to-left, so column 0 is the
RIGHTMOST cell on screen and column+1 is one step to the LEFT. Directions used
below are screen directions: 'u' up, 'd' down, 'l' left (column+1),
'r' right (column-1).

Usage (see SKILL.md for a full example):

    t = Tree(width=29, rows=13)
    t.box('A', row=4, col=17, text='[[אברהם סומך]]', sex='זכר', field='איש עסקים',
          years='?–[[1855]]')
    t.box('K', row=4, col=13, text='כאתון', sex='נקבה')
    t.marriage(row=4, col=16, children=True)          # between K (13..15) and A (17..19)
    t.family(row=5, source_col=16, children=['S', 'MT', 'AB'])
    print(t.render())
"""

SP = '{{ממלא מקום|גובה=2את|רוחב=2את}}'
MARRIAGE = '{{תרשים/הגדרות|נישואין}}'
CORNER = {frozenset('dl'): '1', frozenset('dr'): '3', frozenset('ul'): '7', frozenset('ur'): '9'}
OPP = {'u': 'd', 'd': 'u', 'l': 'r', 'r': 'l'}


def _style(dotted):
    return '|סגנון=מנוקד' if dotted else ''


class Tree:
    def __init__(self, width, rows):
        self.W, self.R = width, rows
        self.cells = [[None] * width for _ in range(rows)]   # None, ('box'|'raw'|'cover', ...)
        self.arms = {}      # (r, c) -> {dir: dotted?}
        self.pivot = {}     # (r, c) -> dir of the line's source
        self.boxes = {}     # key -> (row, col)

    # ---------- placing ----------
    def _claim(self, r, c, what):
        if not (0 <= r < self.R and 0 <= c < self.W):
            raise ValueError(f'cell {r},{c} is outside the {self.R}x{self.W} grid')
        if self.cells[r][c] is not None or (r, c) in self.arms:
            raise ValueError(f'cell {r},{c} is already used ({self.cells[r][c] or "line"}); cannot place {what}')
        self.cells[r][c] = what

    def box(self, key, row, col, text, sex, field=None, years=None, note=None):
        """A person, three cells wide (col..col+2). field: a key of
        {{תרשים/הגדרות}} (רב, איש עסקים, איש ציבור, מדען, ...) or None for a
        white box (in the tree only for the family links)."""
        bg = '{{תרשים/הגדרות|%s}}' % field if field else 'לבן'
        body = text
        if note:
            body += '{{ש}}{{כתב מוקטן|%s}}' % note
        if years:
            body += '{{ש}}{{כתב מוקטן|%s}}' % years
        frame = '{{תרשים/הגדרות|%s}}' % sex
        self._claim(row, col, ('box', '| colspan="3" |{{תרשים/תיבה|צבע רקע=%s|צבע מסגרת=%s|טקסט=%s}}' % (bg, frame, body)))
        for k in (1, 2):
            self._claim(row, col + k, ('cover',))
        self.boxes[key] = (row, col)

    def wide(self, row, col, span, wikitext, rowspan=1):
        """Any other wide cell: a link to another tree, the legend."""
        rs = f' rowspan="{rowspan}"' if rowspan > 1 else ''
        self._claim(row, col, ('raw', f'| colspan="{span}"{rs} |{wikitext}'))
        for r in range(row, row + rowspan):
            for c in range(col, col + span):
                if (r, c) != (row, col):
                    self._claim(r, c, ('cover',))

    def center(self, key):
        return self.boxes[key][1] + 1

    # ---------- lines ----------
    def _arm(self, r, c, d, dotted=False):
        if self.cells[r][c] is not None:
            raise ValueError(f'line through cell {r},{c}, which holds {self.cells[r][c][0]}')
        self.arms.setdefault((r, c), {})[d] = dotted

    def vline(self, col, r0, r1, dotted=False):
        """A vertical line through rows r0..r1 (inclusive), entering from above."""
        for r in range(r0, r1 + 1):
            self._arm(r, col, 'u', dotted)
            self._arm(r, col, 'd', dotted)

    def family(self, row, source_col, children, dotted=()):
        """The bar of a sibling group in `row`, fed from above at source_col
        (a parent's center, or the column of the parents' marriage cell).
        children: box keys in the row below. dotted: child keys whose
        connection is dotted (several generations, or unknown)."""
        cols = {self.center(k): (k in dotted) for k in children}
        lo, hi = min(list(cols) + [source_col]), max(list(cols) + [source_col])

        def seg_dotted(x):
            """The segment between columns x and x+1 is dotted when every
            child on its far side (away from the source) is dotted."""
            far = [d for c, d in cols.items() if (c > x if x >= source_col else c <= x)]
            return bool(far) and all(far)

        self._arm(row, source_col, 'u')
        self.pivot[(row, source_col)] = 'u'
        for c, dt in cols.items():
            self._arm(row, c, 'd', dt)
        for x in range(lo, hi):
            dt = seg_dotted(x)
            self._arm(row, x, 'l', dt)
            self._arm(row, x + 1, 'r', dt)
        for c in range(lo, hi + 1):
            if c != source_col:
                self.pivot[(row, c)] = 'l' if source_col > c else 'r'

    def marriage(self, row, col, children=False, year=None):
        """The one-cell gap between spouses. children=True adds the line down
        to the children. year: '[[1876]]', or '[[1935]]–[[1971]]' when the
        marriage ended in divorce (no end year when it ended by death)."""
        if year:
            # A caption must be followed by the direct templates {{קטע46}} and
            # {{קטע2}}, with no spacer: {{קטע|...}} starts with a line break,
            # which after the caption opens an empty paragraph and makes the
            # whole row taller. The {{ש}} inside the caption lifts it above
            # the line.
            cell = '{{כיתוב קו|%s{{ש}}}}{{קטע46|צבע=%s}}' % (year, MARRIAGE) + ('{{קטע2}}' if children else '')
        else:
            cell = '{{קטע|46|צבע=%s}}' % MARRIAGE + ('{{קטע|2}}' if children else '') + SP
        self._claim(row, col, ('raw', '|' + cell))

    # ---------- output ----------
    def _line_cell(self, r, c):
        a = self.arms[(r, c)]
        ds = set(a)
        piece = lambda kind, n, dotted: '{{%s|%s%s}}' % (kind, n, _style(dotted))
        if len(ds) == 2:
            if ds == {'l', 'r'}:
                return piece('קטע', '46', a['l'] or a['r']) + SP
            if ds == {'u', 'd'}:
                return piece('קטע', '28', a['u'] or a['d']) + SP
            return piece('פינה', CORNER[frozenset(ds)], any(a.values())) + SP
        if len(ds) == 1:
            (d,) = ds
            return piece('קטע', {'u': '8', 'd': '2', 'l': '4', 'r': '6'}[d], a[d]) + SP
        p = self.pivot.get((r, c))
        if p is None:
            raise ValueError(f'junction at {r},{c} has no source direction')
        out = []
        through = OPP[p] in ds
        if through:
            out.append(piece('קטע', '28' if p in 'ud' else '46', a[OPP[p]]))
        for d in [x for x in 'udlr' if x in ds and x not in (p, OPP[p])]:   # fixed order: stable output
            out.append(piece('פינה', CORNER[frozenset(p + d)], a[d]))
        return ''.join(out) + SP

    def render(self):
        out = ['{{תרשים}}', '{| class="DiagramTable"']
        for r in range(self.R):
            out.append('|-')
            for c in range(self.W):
                cell = self.cells[r][c]
                if cell is None:
                    out.append('|' + (self._line_cell(r, c) if (r, c) in self.arms else SP))
                elif cell[0] in ('box', 'raw'):
                    out.append(cell[1])
        out.append('|}')
        out.append('<noinclude>{{נוצר באמצעות תרשים}}</noinclude>')
        return '\n'.join(out)
