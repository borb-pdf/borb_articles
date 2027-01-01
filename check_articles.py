#!/usr/bin/env python3
"""Check that all article folders contain matching, readable tutorial files."""
from pathlib import Path
import argparse
import json
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def check_article(folder: Path, rerun: bool = False) -> str:
    from PIL import Image

    info = json.loads((folder / 'article.json').read_text(encoding='utf-8'))
    n = folder.name
    pieces = []
    for i, step in enumerate(info['steps'], 1):
        assert step['title'] and step['explanation']
        s = folder / f'snippet_{n}_{i:02}.py'
        pieces.append(s.read_text(encoding='utf-8').rstrip())
    main = '\n\n'.join(pieces) + '\n'
    assert (folder / 'main.py').read_text(encoding='utf-8') == main, 'Snippets and main.py differ'
    compile(main, str(folder / 'main.py'), 'exec')
    readme = (folder / 'README.md').read_text(encoding='utf-8')
    assert readme.startswith(f'# ![borb logo](../logo/borb_square_64_64.png) article {n}: ')
    for field in ('**Difficulty:**', '**Other libraries needed:**', '**Time to complete:**', '**What you will learn:**', '## What we are going to build', '## Preview', '## Before you start', '## Build the example step by step', '## Run the complete example', '## Take it further', '## Want to learn more?'):
        assert field in readme, f'Missing {field}'
    for p in pieces:
        assert f'```python\n{p}\n```' in readme, 'README code differs from source'
    output = folder / 'output.pdf'
    assert output.read_bytes().startswith(b'%PDF-'), 'Not a PDF'
    with Image.open(folder / 'preview.png') as im:
        assert im.width >= 100 and im.height >= 100 and im.format == 'PNG'
        assert im.getpixel((0, 0)) == (0, 0, 0), 'Preview lacks black frame'
    if rerun:
        with tempfile.TemporaryDirectory() as temp:
            copied = Path(temp) / n
            shutil.copytree(folder, copied, ignore=shutil.ignore_patterns('__pycache__', 'output.pdf', 'preview.png'))
            subprocess.run([sys.executable, 'main.py'], cwd=copied, check=True, timeout=300)
            result = copied / 'output.pdf'
            assert result.read_bytes().startswith(b'%PDF-'), 'No PDF after running main.py'
            subprocess.run([sys.executable, str(ROOT / 'format_picture.py'), str(result), str(copied / 'preview.png'), '--full-page'], check=True, timeout=300)
    return info['title']


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='Run each example in a temporary directory, including preview generation')
    parser.add_argument('articles', nargs='*', help='Article numbers to check (default all existing articles)')
    args = parser.parse_args()
    numbers = args.articles or sorted(p.name for p in ROOT.iterdir()
                                     if p.is_dir() and len(p.name) == 2 and p.name.isdigit())
    for n in numbers:
        n = f'{int(n):02}'
        print(f'{n}: {check_article(ROOT / n, args.run)}', flush=True)
    print(f'{len(numbers)} article(s) checked.')


if __name__ == '__main__':
    main()
