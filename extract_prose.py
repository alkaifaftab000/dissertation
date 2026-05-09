"""
extract_prose.py
================
Strips LaTeX commands from .tex files so plain prose can be
safely pasted into web humanizer tools (NoteGPT, Phrasly, QuillBot).

Usage:
  python extract_prose.py sections/06_background.tex

Output:
  sections/06_background_prose.txt  — clean text for humanizer
  sections/06_background_map.json   — command map for restoration (future use)
"""

import re
import sys
import json
from pathlib import Path


# --- Patterns to REMOVE entirely (replace with nothing) ---
REMOVE_PATTERNS = [
    r'\\begin\{[^}]*\}',
    r'\\end\{[^}]*\}',
    r'\\label\{[^}]*\}',
    r'\\vspace\{[^}]*\}',
    r'\\hspace\{[^}]*\}',
    r'\\noindent',
    r'\\clearpage',
    r'\\newpage',
    r'\\thispagestyle\{[^}]*\}',
    r'\\pagestyle\{[^}]*\}',
    r'\\centering',
    r'\\raggedright',
    r'\\raggedleft',
    r'\\small',
    r'\\large',
    r'\\Large',
    r'\\LARGE',
    r'\\huge',
    r'\\Huge',
    r'\\normalsize',
    r'\\footnotesize',
    r'\\scriptsize',
    r'\\hline',
    r'\\toprule',
    r'\\midrule',
    r'\\bottomrule',
    r'\\addcontentsline\{[^}]*\}\{[^}]*\}\{[^}]*\}',
    r'\\renewcommand\{[^}]*\}\{[^}]*\}',
    r'\\setstretch\{[^}]*\}',
    r'\\chapter\*?\{[^}]*\}',  # strip chapter headings (keep text separately)
    r'\\section\*?\{[^}]*\}',
    r'\\subsection\*?\{[^}]*\}',
    r'\\subsubsection\*?\{[^}]*\}',
    r'%.*',                    # comments
    r'\\\\',                   # line breaks
    r'&',                      # table column separators
]

# --- Patterns to REPLACE with placeholder (preserve for restoration) ---
PRESERVE_PATTERNS = [
    (r'\\cite\{[^}]*\}', 'CITE'),
    (r'\\ref\{[^}]*\}',  'REF'),
    (r'\\url\{[^}]*\}',  'URL'),
    (r'\$[^$]+\$',       'MATH'),
    (r'\$\$[^$]+\$\$',   'MATHBLOCK'),
    (r'\\href\{[^}]*\}\{[^}]*\}', 'HREF'),
]

# --- Patterns to UNWRAP (keep inner text, remove outer command) ---
UNWRAP_PATTERNS = [
    r'\\textbf\{([^}]*)\}',
    r'\\textit\{([^}]*)\}',
    r'\\texttt\{([^}]*)\}',
    r'\\emph\{([^}]*)\}',
    r'\\underline\{([^}]*)\}',
]


def extract_prose(tex_path: Path) -> tuple[str, dict]:
    text = tex_path.read_text(encoding='utf-8')
    preserved = {}
    counter = [0]

    # 1. Preserve important commands
    for pattern, tag in PRESERVE_PATTERNS:
        def replacer(m, t=tag, c=counter, p=preserved):
            key = f'[[{t}_{c[0]}]]'
            p[key] = m.group(0)
            c[0] += 1
            return key
        text = re.sub(pattern, replacer, text)

    # 2. Unwrap formatting commands (keep inner text)
    for pattern in UNWRAP_PATTERNS:
        text = re.sub(pattern, r'\1', text)

    # 3. Remove structural commands
    for pattern in REMOVE_PATTERNS:
        text = re.sub(pattern, ' ', text)

    # 4. Clean up remaining LaTeX braces and backslash commands
    text = re.sub(r'\\[a-zA-Z]+\*?\{[^}]*\}', ' ', text)  # any remaining \cmd{arg}
    text = re.sub(r'\\[a-zA-Z]+\*?', ' ', text)            # bare \commands
    text = re.sub(r'[{}]', '', text)                         # stray braces

    # 5. Clean up whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r' \n', '\n', text)
    text = text.strip()

    return text, preserved


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_prose.py <file.tex>")
        sys.exit(1)

    tex_path = Path(sys.argv[1])
    if not tex_path.exists():
        print(f"Error: {tex_path} not found.")
        sys.exit(1)

    prose, preserved = extract_prose(tex_path)

    prose_path = tex_path.with_name(tex_path.stem + '_prose.txt')
    map_path   = tex_path.with_name(tex_path.stem + '_map.json')

    prose_path.write_text(prose, encoding='utf-8')
    map_path.write_text(json.dumps(preserved, indent=2, ensure_ascii=False), encoding='utf-8')

    print(f"[OK] Prose saved to: {prose_path}")
    print(f"[OK] Command map saved to: {map_path}")
    print(f"     Preserved {len(preserved)} commands (CITE, REF, MATH, URL, HREF)")
    print()
    print("--- NEXT STEPS ---")
    print(f"1. Open {prose_path}")
    print("2. Paste into NoteGPT (free, no signup): https://notegpt.io/ai-humanizer")
    print("   OR Phrasly (aggressive mode): https://phrasly.ai")
    print("3. Copy humanized output")
    print("4. Manually re-inject preserved commands from the map file")
    print("5. Run ZeroGPT check — target <15% AI")


if __name__ == '__main__':
    main()
