#!/usr/bin/env python3
"""Build a pinned, combined legal review snapshot. Never modifies effective docs."""
import argparse
import difflib
import json
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/review/release.json'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def read(ref, name):
    return subprocess.check_output(['git', 'show', f'{ref}:docs/{name}'], cwd=ROOT, text=True)


def merge(base, ads, diagnostics):
    # The two PRs change the date independently. Keep the diagnostics PR's
    # date header; all remaining text must merge cleanly or generation fails.
    def without_dates(text):
        return re.sub(r'^\*\*(?:Last updated|Effective):[^\n]*\n(?:\n(?=\*\*Effective:))?', '', text, flags=re.M)
    with tempfile.TemporaryDirectory() as tmp:
        files = [Path(tmp) / n for n in ('diagnostics', 'base', 'ads')]
        for path, data in zip(files, (diagnostics, base, ads)):
            path.write_text(without_dates(data))
        result = subprocess.run(['git', 'merge-file', '-p', *map(str, files)], text=True, capture_output=True)
        if result.returncode:
            raise RuntimeError('Policy merge requires manual review:\n' + result.stdout + result.stderr)
    text = result.stdout
    last = re.search(r'^\*\*Last updated:[^\n]*', diagnostics, flags=re.M).group(0)
    effective = re.search(r'^\*\*Effective:[^\n]*', diagnostics, flags=re.M).group(0)
    return text.replace('# Privacy Policy for Remote Desktop Commander\n', f'# Privacy Policy for Remote Desktop Commander\n\n{last}\n\n{effective}', 1)


def blocks(text):
    # Preserve complete Markdown paragraphs, lists and tables for rendering.
    return re.split(r'\n[ \t]*\n+', text.strip())


def changes(before, after):
    a, b = blocks(before), blocks(after)
    result = []
    for tag, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal':
            result.append({'kind': 'same', 'text': '\n\n'.join(a[i:j])})
        else:
            if i != j:
                result.append({'kind': 'removed', 'text': '\n\n'.join(a[i:j])})
            if k != l:
                result.append({'kind': 'added', 'text': '\n\n'.join(b[k:l])})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', required=True)
    parser.add_argument('--ads', required=True)
    parser.add_argument('--diagnostics', required=True)
    args = parser.parse_args()
    base, ads, diag = [git('rev-parse', '--verify', f'{r}^{{commit}}') for r in (args.base, args.ads, args.diagnostics)]
    for ref in (ads, diag):
        subprocess.run(['git', 'merge-base', '--is-ancestor', base, ref], cwd=ROOT, check=True)
    items = []
    for key, title, filename, proposed in [
        ('terms', 'Terms of Service', 'terms_of_service_2026_11_09.md', read(diag, 'terms_of_service_service_diagnostics.md')),
        ('remote-privacy', 'Remote Desktop Commander Privacy Policy', 'remote_privacy_policy.md', merge(read(base, 'remote_privacy_policy.md'), read(ads, 'remote_privacy_policy.md'), read(diag, 'remote_privacy_policy.md'))),
        ('website-privacy', 'Website Privacy Policy', 'website_privacy_policy.md', read(ads, 'website_privacy_policy.md')),
        ('cookies', 'Cookie Policy', 'cookie_policy.md', read(ads, 'cookie_policy.md')),
        ('mcp-privacy', 'Desktop Commander MCP Privacy Policy', 'mcp-privacy-policy.md', read(diag, 'mcp-privacy-policy.md')),
    ]:
        current = read(base, filename)
        diff = changes(current, proposed)
        for kind, original in [('removed', current), ('added', proposed)]:
            reconstructed = '\n\n'.join(x['text'] for x in diff if x['kind'] in ('same', kind))
            assert blocks(reconstructed) == blocks(original), key
        items.append({'id': key, 'title': title, 'current': current, 'proposed': proposed, 'changes': diff})
    payload = {'status': 'draft', 'sources': {'base': base, 'ads': ads, 'diagnostics': diag}, 'documents': items}
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    print('Generated', OUT, 'with', len(items), 'documents')


if __name__ == '__main__':
    main()
