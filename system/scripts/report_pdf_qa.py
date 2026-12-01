"""Built-in PDF observations; visual judgements remain explicit Agent audit records."""
from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET


def inspect_pdf(path: Path, *, expected_pages: int | None = None,
                min_font_pt: float | None = None) -> dict:
    """Read an existing PDF without executing TeX or modifying it."""
    missing = [name for name in ('pdfinfo', 'pdffonts', 'pdftotext') if not shutil.which(name)]
    if missing:
        return {'status': 'tool_error', 'issues': ['missing tools: ' + ', '.join(missing)]}

    def run(args):
        result = subprocess.run(args, capture_output=True, timeout=30, check=False)
        if result.returncode:
            raise ValueError(result.stderr.decode(errors='replace')[:2000])
        return result.stdout.decode('utf-8', errors='replace')

    try:
        info = run(['pdfinfo', str(path)])
        match = re.search(r'^Pages:\s+(\d+)', info, re.M)
        if not match:
            raise ValueError('pdfinfo did not return page count')
        pages = int(match[1])
        fonts = run(['pdffonts', str(path)])
        # Parse from the right: font names may contain spaces; final fields are fixed.
        unembedded = []
        for line in fonts.splitlines()[2:]:
            columns = line.split()
            if len(columns) >= 8 and columns[-5] == 'no':
                unembedded.append(line)
        xml = run(['pdftotext', '-bbox', str(path), '-'])
        tree = ET.fromstring(xml)
        words = []
        outside = []
        for page in tree.iter():
            if page.tag.rsplit('}', 1)[-1] != 'page':
                continue
            width, height = float(page.attrib['width']), float(page.attrib['height'])
            for word in page.iter():
                if word.tag.rsplit('}', 1)[-1] != 'word':
                    continue
                words.append(word.text or '')
                box = [float(word.attrib[k]) for k in ('xMin', 'yMin', 'xMax', 'yMax')]
                if box[0] < -0.5 or box[1] < -0.5 or box[2] > width + 0.5 or box[3] > height + 0.5:
                    outside.append(word.text or '')
        issues = []
        if pages <= 0 or (expected_pages is not None and pages != expected_pages):
            issues.append(f'page count {pages} differs from expected {expected_pages}')
        if not words:
            issues.append('PDF has no extractable words')
        if '\ufffd' in ''.join(words):
            issues.append('replacement glyph found in extracted text')
        if unembedded:
            issues.append(f'{len(unembedded)} unembedded font(s)')
        if outside:
            issues.append(f'{len(outside)} text word(s) outside page bounds')
        font_sizes = []
        if min_font_pt is not None:
            if not shutil.which('pdftohtml'):
                return {'status': 'tool_error', 'issues': ['pdftohtml required for declared font floor']}
            font_xml = run(['pdftohtml', '-xml', '-zoom', '1', '-i', '-stdout', str(path)])
            ft = ET.fromstring(font_xml)
            for element in ft.iter('fontspec'):
                font_sizes.append(float(element.attrib['size']))
            if not font_sizes:
                issues.append('no font sizes extracted for declared font floor')
            elif min(font_sizes) < min_font_pt:
                issues.append(f'minimum extracted font size {min(font_sizes)} below {min_font_pt}')
        return {'status': 'failed' if issues else 'passed', 'issues': issues, 'pages': pages,
                'words': len(words), 'unembedded_fonts': len(unembedded),
                'outside_page_words': len(outside), 'minimum_extracted_font_pt': min(font_sizes) if font_sizes else None,
                'boundary': 'Text/font geometry only; images, occlusion and scientific meaning need Agent visual audit.'}
    except (OSError, ValueError, ET.ParseError, subprocess.SubprocessError) as exc:
        return {'status': 'tool_error', 'issues': [str(exc)]}


def render_pages(pdf: Path, destination: Path, *, dpi: int = 100) -> dict:
    """Render to a fresh explicit scratch directory, never over an existing run."""
    if not shutil.which('pdftoppm'):
        raise ValueError('pdftoppm unavailable')
    if destination.exists():
        raise ValueError('render destination must be new; keep old page evidence')
    destination.mkdir(parents=True)
    result = subprocess.run(['pdftoppm', '-png', '-r', str(dpi), str(pdf), str(destination / 'page')],
                            capture_output=True, timeout=120, check=False)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors='replace')[:2000])
    pages = sorted(destination.glob('page-*.png'), key=lambda p: int(p.stem.split('-')[-1]))
    if not pages:
        raise ValueError('no rendered pages')
    return {'pdf_sha256': sha256(pdf.read_bytes()).hexdigest(), 'dpi': dpi,
            'pages': [{'page': i, 'path': str(p), 'sha256': sha256(p.read_bytes()).hexdigest()}
                      for i, p in enumerate(pages, 1)]}
