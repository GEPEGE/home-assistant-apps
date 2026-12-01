"""Packaging-only support routing for upstream 404 and 500 pages (AGPL-3.0)."""
from pathlib import Path

OLD = '''If you believe this was a bug, please <a href="https://github.com/fuzzygrim/yamtrack/issues"
    class="text-indigo-400 hover:underline">report the issue.</a>'''
NEW = '''For this unofficial Home Assistant app, please <a href="https://github.com/GEPEGE/home-assistant-apps/issues"
    class="text-indigo-400 hover:underline">report the issue to the packaging maintainer.</a>
          Application issues reproduced in the official version can be reported to
          <a href="https://github.com/FuzzyGrim/Yamtrack/issues"
    class="text-indigo-400 hover:underline">upstream Yamtrack.</a>'''


def patch(root):
    paths = [root / 'templates' / name for name in ('404.html', '500.html')]
    contents = [path.read_text() for path in paths]
    if any(content.count(OLD) != 1 for content in contents):
        raise ValueError('Upstream error templates changed; review support patch')
    for path, content in zip(paths, contents):
        path.write_text(content.replace(OLD, NEW))


if __name__ == '__main__':
    patch(Path('/yamtrack'))
