"""Exercise multiple books and partial translations without changing the library."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    site = Path(tmp) / 'site'
    for folder in ('layouts', 'i18n'):
        shutil.copytree(ROOT / folder, site / folder)
    shutil.copy(ROOT / 'hugo.toml',site)
    for key in ('first', 'second'):
        cover = site / 'static' / 'media' / key / 'assets' / 'cover.png'
        cover.parent.mkdir(parents=True)
        cover.touch()
        for lang in ('en', 'zh'):
            section = site / 'content' / lang / key
            section.mkdir(parents=True)
            settings = dict(
                title=key, subtitle=key, edition='1', year=2026, publisher='test',
                cover=f'{key}/assets/cover.png', start='01-intro', detail='00-01-detailed',
                groups=[dict(label='chapters', pages=['01-intro', '02-notes'])],
                chapters=2, translationKey=key,
            )
            (section / '_index.md').write_text(json.dumps(settings) + '\n')
            for stem, heading, text in [
                ('00-01-detailed', 'Contents', '## [Intro](01-intro.md)'),
                ('01-intro', '*Intro* and **examples**', f'{key} [Notes](02-notes.md)'),
                ('02-notes', 'Notes', 'Notes in English.'),
            ]:
                translated = (lang, key, stem) == ('zh', 'second', '01-intro')
                if translated:
                    heading, text = '引言', '中文版 [说明](02-notes.md)'
                meta = dict(
                    title=heading, heading=heading, translationKey=f'{key}/{stem}',
                    original=lang == 'zh' and not translated,
                )
                (section / f'{stem}.md').write_text(f'{json.dumps(meta)}\n\n{text}\n')
    hugo = os.path.abspath(os.environ.get('HUGO','')) if '/' in os.environ.get('HUGO','') else os.environ.get('HUGO','hugo')
    subprocess.run([hugo,'--baseURL','https://example.org/library/'],cwd=site,check=True)
    def rendered(path):
        return (site/'public'/path/'index.html').read_text()
    assert '中文版' in rendered('zh/second/01-intro')
    assert '中文版' not in rendered('zh/first/01-intro')
    assert '暂无中文译文' in rendered('zh/second/02-notes')
    assert '暂无中文译文' not in rendered('zh/second/01-intro')
    for path in ('/library/zh/second/02-notes/','/library/second/01-intro/','/library/zh/first/'):
        assert path in rendered('zh/second/01-intro'),path
    for lang in ('','zh'):
        heading = '<h1><em>Intro</em> and <strong>examples</strong></h1>'
        assert heading in rendered('first/01-intro' if not lang else 'zh/first/01-intro')
        home = rendered(lang)
        assert home.count('class="book-card"') == 2
        assert 'class="tree"' not in home and 'class="chapters"' not in home
        for key in ('first', 'second'):
            route = '/'.join(filter(None, (lang, key)))
            assert f'class="book-card" href="/library/{route}/"' in home
            assert 'class="tree"' in rendered(route)
        data=json.loads((site/'public'/lang/'index.json').read_text())
        assert len(data)==4 and {p['book'] for p in data}=={'first','second'}
    print('Multiple books, search, subdirectory URLs and partial translations passed')
