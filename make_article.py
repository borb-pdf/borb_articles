#!/usr/bin/env python3
"""Assemble a tutorial's complete script and matching Markdown article."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def make_article(folder: Path) -> None:
    folder = folder.resolve()
    number = folder.name
    if not number.isdigit() or len(number) != 2:
        raise ValueError(f"Expected a two-digit article folder: {folder}")
    info = json.loads((folder / 'article.json').read_text(encoding='utf-8'))
    steps = info['steps']
    code = []
    for i, step in enumerate(steps, 1):
        path = folder / f'snippet_{number}_{i:02}.py'
        code.append(path.read_text(encoding='utf-8').rstrip())
    main = '\n\n'.join(code) + '\n'
    compile(main, str(folder / 'main.py'), 'exec')
    (folder / 'main.py').write_text(main, encoding='utf-8')
    extra = ', '.join(f'`{x}`' for x in info['dependencies']) or 'None (Python standard library only)'
    sections = [
        f'# ![borb logo](../logo/borb_square_64_64.png) article {number}: {info["title"]}',
        f'**Difficulty:** {info["difficulty"]}  \n**Other libraries needed:** {extra}  \n**Time to complete:** {info["time"]}  \n**What you will learn:** {", ".join(info["keywords"])}',
        '## What we are going to build\n\n' + info['summary'].strip(),
        '## Preview\n\n![Preview of the PDF created by the example](preview.png)\n\n[Download the finished PDF](output.pdf).',
        '## Before you start\n\nInstall borb using the [repository setup instructions](../README.md#get-started).',
    ]
    if info['dependencies']:
        sections[-1] += '\n\nInstall the extra libraries used in this example:\n\n```bash\npython -m pip install ' + ' '.join(f'"{x}"' for x in info['dependencies']) + '\n```'
    if info.get('setup_note'):
        sections[-1] += '\n\n' + info['setup_note'].strip()
    sections.append('## Build the example step by step\n\nThe numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.')
    for i, (step, snippet) in enumerate(zip(steps, code), 1):
        sections.append(f'### Step {i}: {step["title"]}\n\n{step["explanation"].strip()}\n\n[`snippet_{number}_{i:02}.py`](snippet_{number}_{i:02}.py)\n\n```python\n{snippet}\n```')
    sections.append('## Run the complete example\n\nFrom this article’s directory, run:\n\n```bash\npython main.py\n```\n\n' + info['result'].strip())
    sections.append('## Take it further\n\n' + info['next'].strip())
    sections.append('## Want to learn more?\n\nIf you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).')
    (folder / 'README.md').write_text('\n\n'.join(sections) + '\n', encoding='utf-8')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, help='Two-digit article directory')
    make_article(parser.parse_args().folder)
