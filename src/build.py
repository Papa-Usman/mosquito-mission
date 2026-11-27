"""Build index.html from src/game.html by inlining the embedded fonts.
Usage: python3 src/build.py   (run from the repo root)"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
game = (root / 'src' / 'game.html').read_text(encoding='utf-8')
fonts = (root / 'src' / 'fonts.css').read_text(encoding='utf-8')
(root / 'index.html').write_text(game.replace('/*FONTS*/', fonts), encoding='utf-8')
print('Built index.html')
