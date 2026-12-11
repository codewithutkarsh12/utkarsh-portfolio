"""Dependency-free static build. Copies only the public allowlist."""
from pathlib import Path
import shutil
ROOT = Path(__file__).resolve().parent
DEST = ROOT / 'dist'
def build():
    if DEST.exists():
        shutil.rmtree(DEST)
    DEST.mkdir()
    for name in ('index.html', 'robots.txt', 'sitemap.xml'):
        shutil.copy2(ROOT / name, DEST / name)
    shutil.copytree(ROOT / 'assets', DEST / 'assets')
    print('Built static site in dist/')
if __name__ == '__main__':
    build()
