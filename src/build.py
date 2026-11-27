"""Build index.html from src/game.html, inlining fonts, favicon and the TM wordmark.
Usage: python3 src/build.py   (from the repo root)"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = root / 'src'
s = (src / 'game.html').read_text(encoding='utf-8')
s = s.replace('/*FONTS*/', (src / 'fonts.css').read_text(encoding='utf-8'))
for key, name in (('/*FAV64*/', 'fav64.b64'), ('/*FAV180*/', 'fav180.b64'), ('/*WORDMARK*/', 'wm.b64')):
    s = s.replace(key, (src / 'assets' / name).read_text(encoding='utf-8').strip())
(root / 'index.html').write_text(s, encoding='utf-8')
print('Built index.html')
