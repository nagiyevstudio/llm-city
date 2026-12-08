"""Отчёт по посещениям парка из журналов hit.php (JSONL).

Журналы лежат на хостинге в <папка сайта>/.stats/ГГГГ-ММ.jsonl. Забрать и посчитать одной командой
(SSH-доступ — в .claude/skills/update-park/deploy.local.md):
    ssh ... 'cat <папка сайта>/.stats/*.jsonl' | python tools/stats.py
    ssh ... 'cat <папка сайта>/.stats/*.jsonl' | python tools/stats.py --days 7
Или из файлов: python tools/stats.py 2026-12.jsonl

Визит — одна загрузка страницы (номер в памяти вкладки). Посетитель — хэш дня: один человек
в разные дни считается заново, поэтому «посетители» — сумма по дням.
"""
import argparse
import collections
import datetime as dt
import io
import json
import sys

ap = argparse.ArgumentParser()
ap.add_argument('files', nargs='*')
ap.add_argument('--days', type=int, help='только последние N дней')
ap.add_argument('--top', type=int, default=15)
args = ap.parse_args()

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
lines = []
if args.files:
    for f in args.files:
        lines += open(f, encoding='utf-8').read().splitlines()
else:
    lines = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8').read().splitlines()

rows = []
for ln in lines:
    try:
        r = json.loads(ln)
    except ValueError:
        continue
    if r.get('bot'):
        continue
    rows.append(r)
if args.days:
    since = (dt.datetime.utcnow() - dt.timedelta(days=args.days)).strftime('%Y-%m-%d')
    rows = [r for r in rows if r['ts'][:10] >= since]
if not rows:
    print('Нет записей.')
    sys.exit()

views = [r for r in rows if r['e'] == 'view']
visits = {r['v'] for r in rows}
by_visit = collections.defaultdict(list)
for r in rows:
    by_visit[r['v']].append(r)


def top(counter, title, n=args.top):
    print(f'\n{title}')
    if not counter:
        print('  —')
    for k, c in counter.most_common(n):
        print(f'  {c:5}  {k}')


print(f"Период: {rows[0]['ts'][:10]} — {rows[-1]['ts'][:10]}")
print(f'Визиты: {len(visits)}  ·  посетители (по дням): {len({(r["ts"][:10], r["u"]) for r in views})}')
times = [max(x.get('t', 0) for x in v) for v in by_visit.values()]
times.sort()
if times:
    print(f'Время на сайте: медиана {times[len(times) // 2]} с, больше минуты — {sum(t >= 60 for t in times)} визитов')
active = sum(any(x['e'] in ('card', 'animate', 'filter', 'search') for x in v) for v in by_visit.values())
print(f'Что-то нажали: {active} из {len(visits)} визитов')
print(f'Как приложение (PWA): {sum(r.get("pwa", 0) for r in views)} визитов')

days = collections.Counter(r['ts'][:10] for r in views)
print('\nПо дням')
for d in sorted(days):
    print(f'  {d}  {days[d]:4}  {"▇" * min(days[d], 60)}')

top(collections.Counter((r.get('ref') or '(прямой заход)').split('/')[0] for r in views), 'Откуда пришли')
top(collections.Counter(r['d'] for r in views if r.get('d')), 'Метки utm_source')
top(collections.Counter(r.get('tz', '?') for r in views), 'Часовой пояс (≈ страна)')
top(collections.Counter(r.get('lang', '?') for r in views), 'Язык браузера', 8)
top(collections.Counter(f"{r.get('os', '?')} / {r.get('br', '?')}" for r in views), 'Система / браузер', 8)
top(collections.Counter(r['d'] for r in rows if r['e'] == 'card'), 'Открытые здания')
top(collections.Counter(r['d'] for r in rows if r['e'] == 'animate'), '«Show it working»')
top(collections.Counter(r['d'] for r in rows if r['e'] == 'filter'), 'Фильтры')
top(collections.Counter(r['d'] for r in rows if r['e'] == 'search'), 'Поиск')
other = collections.Counter(r['e'] for r in rows if r['e'] in ('theme', 'intro', 'install'))
print(f"\nТема: {other['theme']}  ·  закрыли знакомство: {other['intro']}  ·  установили: {other['install']}")
