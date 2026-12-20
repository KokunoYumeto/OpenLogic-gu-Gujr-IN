"""Build the Gujarati course book, its print interior and its cover with LuaLaTeX."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess


def build(destination):
    pkg = Path(__file__).resolve().parent
    destination = destination.resolve()
    if destination.exists() or destination.is_relative_to(pkg):
        raise SystemExit('Choose a new output directory outside this folder.')
    tree = destination / 'source'
    shutil.copytree(pkg / 'source', tree)
    for extra in (pkg / 'print').glob('*'):
        path = tree / 'assets' / 'logos' / extra.name
        if not path.is_file():
            shutil.copyfile(extra, path)
        elif path.read_bytes() != extra.read_bytes():
            raise ValueError('Different logo with the same name')
    info = json.loads((tree / 'ASSEMBLY.json').read_bytes())
    folder = tree / info['book_directory']
    if info['locale'] != 'gu' or not folder.resolve().is_relative_to(tree):
        raise ValueError('Expected the Gujarati course directory.')
    # Supply the recorded upstream revision to the gitinfo2 LaTeX package.
    revision = info['sources']['olp']['commit']
    if not re.fullmatch('[0-9a-f]{40}', revision):
        raise ValueError('Missing source revision')
    meta = folder / '.git' / 'gitHeadInfo.gin'
    meta.parent.mkdir()
    fields = [('AbbrevHash', revision[:8]), ('Hash', revision),
              ('AuthorDate', '2026-12-04'), ('Describe', revision[:8]), ('Branch', 'master')]
    meta.write_bytes(''.join('\\def\\git'+k+'{'+v+'}\n' for k,v in fields).encode())
    env = dict(os.environ)
    for key in ['BIBINPUTS', 'BSTINPUTS']:
        env[key] = str(tree / 'bib') + os.pathsep + env.get(key, '')
    env.update(MIKTEX_ENABLE_INSTALLER='0', MIKTEX_DISABLE_INSTALLER='1', max_print_line='360')
    for kind in ['slc-screen', 'slc-print', 'slc-print-cover']:
        name = kind + '-gu'
        def file(suffix):
            return folder / (name + suffix)
        def run(*cmd):
            print(name, cmd[0], flush=True)
            subprocess.run(cmd, check=True, env=env, cwd=folder, stdin=subprocess.DEVNULL)
        def state():
            return {ext: hashlib.sha256(file(ext).read_bytes()).digest()
                    for ext in ('.aux', '.glo', '.gls', '.bbl', '.toc', '.pcr', '.out', '.lof', '.lot')
                    if file(ext).is_file()}
        tex = ['lualatex', '-no-shell-escape', '-recorder', '-halt-on-error', '-interaction=nonstopmode',
               '-file-line-error', '-synctex=0', '-jobname=' + name, kind + '.tex']
        refs = glossary = None
        for _ in range(8):
            previous = state()
            run(*tex)
            if kind == 'slc-print-cover':
                break
            same = True
            citations = sorted(set(re.findall(rb'\\(?:bibdata|bibstyle|citation)\{([^}]+)}', file('.aux').read_bytes())))
            if refs != citations:
                run('bibtex', name)
                refs, same = citations, False
            terms = state()['.glo']
            if glossary != terms:
                run('makeglossaries', name)
                glossary, same = terms, False
            if same and previous == state():
                break
        else:
            raise RuntimeError('Unstable references in ' + name)
        output = destination / (name + '.pdf')
        shutil.copyfile(file('.pdf'), output)
        print('PDF', output, flush=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--out', type=Path, required=True)
    args = cli.parse_args()
    build(args.out)
