#!/usr/bin/env python3
"""Pick a poem clip for a video and log it.

  python3 audio/pick.py TAG [--date YYYY-MM-DD] [--clip ID] [--peek]

Prints one clip id (a file audio/<id>.m4a). TAG is whatever names the video: a book code for a
Trial Reel, a day folder name for a TikTok video. Rules, in order:
  1. TAG already has a clip logged for this date: the same clip again (a re-render changes nothing).
  2. TAG had a clip logged yesterday: the same clip again. In a two-day test block day 2 repeats
     day 1's books with the openings swapped, so each book keeps its audio and the two openings
     are compared on the same sound.
  3. Otherwise the clip used longest ago, never one from the poem that was picked last.
--clip forces a clip. --peek prints the choice without logging it.
The log is audio/used.csv (date,tag,clip). Commit it with the day's other files.
Dates are New York dates."""
import sys, os, csv, datetime
try:
    from zoneinfo import ZoneInfo
    TODAY = datetime.datetime.now(ZoneInfo('America/New_York')).date()
except Exception:
    TODAY = datetime.date.today()
HERE = os.path.dirname(os.path.abspath(__file__))
USED = os.path.join(HERE, 'used.csv')


def clips():
    with open(os.path.join(HERE, 'index.csv'), newline='', encoding='utf-8') as f:
        return [r for r in csv.DictReader(f) if os.path.exists(os.path.join(HERE, r['id'] + '.m4a'))]


def log():
    if not os.path.exists(USED):
        open(USED, 'w', encoding='utf-8').write('date,tag,clip\n')
    with open(USED, newline='', encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f) if r.get('clip')]
    # TikTok studio: each day folder keeps its clip in poem.txt, so the rotation still moves on
    # if a run forgot to commit used.csv.
    import glob
    seen = {(r['date'], r['tag']) for r in rows}
    for pt in sorted(glob.glob(os.path.join(HERE, '..', 'days', '*', 'poem.txt'))):
        tag = os.path.basename(os.path.dirname(pt))
        clip = open(pt, encoding='utf-8').read().strip().split('\n')[0]
        if clip and (tag[:10], tag) not in seen:
            rows.append({'date': tag[:10], 'tag': tag, 'clip': clip})
    rows.sort(key=lambda r: r['date'])
    return rows


def pick(tag, date=None, force=None, peek=False):
    date = date or TODAY.isoformat()
    all_ = clips()
    ids = [c['id'] for c in all_]
    poem = {c['id']: c['poem'] for c in all_}
    if not ids:
        raise SystemExit('audio/index.csv lists no clips')
    rows = log()
    yday = (datetime.date.fromisoformat(date) - datetime.timedelta(days=1)).isoformat()
    choice = None
    if force:
        if force not in ids:
            raise SystemExit(f'no clip called {force}. Clips: {" ".join(ids)}')
        choice = force
    for d in (date, yday):
        if choice is None:
            for r in reversed(rows):
                if r['tag'] == tag and r['date'] == d and r['clip'] in ids:
                    choice = r['clip']
                    break
    if choice is None:
        last = {}
        for i, r in enumerate(rows):
            last[r['clip']] = i
        last_poem = poem.get(rows[-1]['clip']) if rows else None
        poem_last = {}
        for i, r in enumerate(rows):
            poem_last[poem.get(r['clip'])] = i
        order = sorted(ids, key=lambda c: (poem[c] == last_poem, last.get(c, -1), poem_last.get(poem[c], -1), ids.index(c)))
        choice = order[0]
    already = any(r['tag'] == tag and r['date'] == date and r['clip'] == choice for r in rows)
    if not peek and not already:
        new = not os.path.exists(USED)
        with open(USED, 'a', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            if new:
                w.writerow(['date', 'tag', 'clip'])
            w.writerow([date, tag, choice])
    return choice


def path(clip_id):
    return os.path.join(HERE, clip_id + '.m4a')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'):
        print(__doc__); sys.exit(0)
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    print(pick(a[0], opt('--date'), opt('--clip'), '--peek' in a))
