#!/usr/bin/env python3
"""Flag report voice/style review candidates; never classify authorship or auto-rewrite."""
import argparse
import importlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

RULES = {
    'en': [
        ('outside_author', r'\bthe project owner\b|\bthe user (?:asked|requested|instructed)\b|\bthe group should\b|\beach member should\b|\bretrieved for report preparation\b|\breport-time audit\b'),
        ('assistant_voice', r'\bas an (?:AI|artificial intelligence)(?: assistant| model)?\b|\bhere is (?:your|the requested) report\b|\bI (?:can|will) (?:help|write|draft) (?:you|your)\b'),
        ('stock_contrast', r'\bnot (?:just|only|merely|simply)\b[^.;\n]{2,90}\bbut\b|\bless about\b[^.;\n]{2,70}\bthan\b'),
        ('style_candidate', r'\b(?:delve|tapestry|seamless(?:ly)?|game.chang(?:er|ing)|holistic|synergy)\b|\bin today.s fast.paced\b|\bit.s worth noting\b'),
        ('unsupported_guarantee', r'\b100\s*%\s*(?:human.written|AI.free)\b|\bguaranteed to (?:pass|avoid) (?:an? )?AI detect\w*\b'),
    ],
    'th': [
        ('outside_author', r'ผู้ใช้(?:ขอ|สั่ง|ต้องการ)ให้|เจ้าของโครงการ(?:ขอ|สั่ง|ต้องการ)|กลุ่มควร(?:นำ|เติม|ตรวจ|ทำ)|สมาชิกแต่ละคนควร'),
        ('assistant_voice', r'ในฐานะ(?:โมเดล|ผู้ช่วย|ปัญญาประดิษฐ์|เอไอ|\s*AI)|ต่อไปนี้คือรายงาน(?:ที่คุณขอ|ของคุณ)|ฉันจะช่วยคุณ(?:เขียน|ทำ)รายงาน'),
        ('style_candidate', r'ทำการดำเนินการ|ดำเนินการทำการ|ในยุค(?:ดิจิทัล|ปัจจุบัน)ที่เปลี่ยนแปลงอย่างรวดเร็ว|ไม่เพียงแต่[^\n]{2,90}แต่ยัง'),
        ('unsupported_guarantee', r'รับประกัน[^\n]{0,35}(?:AI detector|ตรวจจับ\s*AI)|ผ่าน\s*AI detector\s*(?:แน่นอน|100\s*%)|มนุษย์เขียน\s*100\s*%'),
    ],
}
AUTHOR_RULES = {
    ('en', 'group'): r'\b(?:I|my)\b',
    ('en', 'individual'): r'\b(?:we|our)\b',
    ('th', 'group'): r'(?:ผม|ดิฉัน|กระผม|ข้าพเจ้า)',
    ('th', 'individual'): r'คณะผู้จัดทำ|กลุ่มของเรา',
}


def extract_units(path):
    suffix = path.suffix.lower()
    if suffix in {'.txt', '.md', '.markdown'}:
        return [(f'line {i}', line) for i, line in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1)]
    if suffix == '.docx':
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        result = []
        with ZipFile(path) as archive:
            parts = [n for n in archive.namelist() if n == 'word/document.xml' or re.fullmatch(r'word/(?:header|footer)\d+\.xml', n)]
            for part in parts:
                tree = ET.fromstring(archive.read(part))
                for i, par in enumerate(tree.findall('.//w:p', ns), 1):
                    value = ''.join(t.text or '' for t in par.findall('.//w:t', ns))
                    if value.strip():
                        result.append((f'{part} paragraph {i}', value))
        return result
    if suffix == '.pdf':
        try:
            pypdf = importlib.import_module('pypdf')
        except ImportError as exc:
            raise ValueError('PDF extraction requires pypdf; use the available workspace dependency runtime or audit the DOCX/text source.') from exc
        result = []
        for page_no, page in enumerate(pypdf.PdfReader(path).pages, 1):
            text = page.extract_text() or ''
            if not text.strip():
                raise ValueError(f'Page {page_no} has no extractable text. Inspect/OCR it with the appropriate PDF workflow; an empty scan is not a clean report.')
            result.extend((f'page {page_no} line {i}', line) for i, line in enumerate(text.splitlines(), 1))
        return result
    raise ValueError('Use a UTF-8 .txt/.md file, .docx, or text-based .pdf.')


def audit(units, language, author):
    findings = []
    languages = ['th', 'en'] if language == 'both' else [language]
    for location, value in units:
        for lang in languages:
            rules = list(RULES[lang])
            if author != 'impersonal':
                rules.append(('author_pronoun_review', AUTHOR_RULES[(lang, author)]))
            for category, pattern in rules:
                for match in re.finditer(pattern, value, re.I):
                    findings.append({'location': location, 'category': category, 'language': lang,
                        'match': match.group(0), 'excerpt': value[max(0, match.start()-55):match.end()+100]})
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    default_language = 'th' if Path(__file__).resolve().parents[1].name == 'report-th' else 'en'
    parser.add_argument('--language', choices=['th', 'en', 'both'], default=default_language)
    parser.add_argument('--author', choices=['group', 'individual', 'impersonal'], default='group')
    parser.add_argument('--output', type=Path, help='Optional JSON output file; input is never changed.')
    args = parser.parse_args(argv)
    try:
        units = extract_units(args.report)
        if not any(value.strip() for _, value in units):
            raise ValueError('No report text was extracted. An empty scan cannot establish a clean report.')
        findings = audit(units, args.language, args.author)
    except (OSError, ValueError, KeyError, ET.ParseError, BadZipFile) as exc:
        parser.exit(2, f'Cannot audit report: {exc}\n')
    result = {'file': str(args.report.resolve()), 'language': args.language, 'author': args.author,
        'units_read': len(units), 'review_candidates': len(findings),
        'interpretation': 'Review candidates only. Check context, quotations, references, forms, disclosure requirements and real actors. Zero matches does not prove factual correctness, authorship, natural prose or visual quality.',
        'findings': findings}
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered+'\n', encoding='utf-8')
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    print(rendered)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
