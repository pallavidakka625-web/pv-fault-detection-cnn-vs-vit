# -*- coding: utf-8 -*-
"""Injects the report body into the university template, keeping its styles intact.

Strategy: parse word/document.xml into paragraphs, drop the blue guidance notes and
the 'Insert your text here' placeholders, then insert content after each heading.
Adapted from the build script used for the weather-forecasting report; tables now
come from an in-module dict rather than CSV files.
"""
import re, shutil, zipfile, os, sys
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report_content as C

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, 'MSc Project Report Template.docx')
OUT = os.path.join(HERE, 'PV_Fault_Detection_MSc_Project_Report.docx')
FIGDIR = os.path.join(HERE, 'figures')

EMU_PER_IN = 914400
MAX_W_IN = 5.9          # usable width inside the template's margins

_media = []             # (filename, bytes) queued for word/media/
_fig_n = [0]
_tab_n = [0]


def para(text, style='Normal'):
    return (f'<w:p><w:pPr><w:pStyle w:val="{style}"/></w:pPr>'
            f'<w:r><w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>')


def figure(fname, caption):
    """Inline image + numbered caption. Caption style feeds the List of Figures."""
    from PIL import Image
    src = os.path.join(FIGDIR, fname)
    with Image.open(src) as im:
        pw, ph = im.size
    w_in = MAX_W_IN
    h_in = MAX_W_IN * ph / pw
    if h_in > 7.0:                       # keep tall figures on one page
        h_in = 7.0; w_in = 7.0 * pw / ph
    cx, cy = int(w_in * EMU_PER_IN), int(h_in * EMU_PER_IN)

    idx = len(_media) + 2                # image1.png already exists in the template
    newname = f'image{idx}.png'
    _media.append((newname, open(src, 'rb').read()))
    rid = f'rIdFig{idx}'
    _fig_n[0] += 1

    drawing = (
      '<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
      f'<wp:inline distT="0" distB="0" distL="0" distR="0">'
      f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
      f'<wp:docPr id="{100+idx}" name="Figure {_fig_n[0]}"/>'
      '<wp:cNvGraphicFramePr><a:graphicFrameLocks '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/>'
      '</wp:cNvGraphicFramePr>'
      '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
      '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
      '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
      f'<pic:nvPicPr><pic:cNvPr id="{100+idx}" name="{newname}"/><pic:cNvPicPr/></pic:nvPicPr>'
      f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
      '<pic:spPr><a:xfrm><a:off x="0" y="0"/>'
      f'<a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
      '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
      '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
    )
    # Caption built with a real SEQ field so Word numbers it and the List of
    # Figures can pick it up. A plain text caption would not appear in that list.
    cap = ('<w:p><w:pPr><w:pStyle w:val="Caption"/><w:jc w:val="center"/></w:pPr>'
           '<w:r><w:t xml:space="preserve">Figure </w:t></w:r>'
           '<w:fldSimple w:instr=" SEQ Figure \\* ARABIC ">'
           f'<w:r><w:t>{_fig_n[0]}</w:t></w:r></w:fldSimple>'
           f'<w:r><w:t xml:space="preserve">: {escape(caption)}</w:t></w:r></w:p>')
    return drawing + cap, rid, newname


def table(key, caption):
    """Render TABLES[key] as a Word table, with the numbered caption above it."""
    rows = C.TABLES[key]
    ncol = max(len(r) for r in rows)
    total = int(MAX_W_IN * 1440)
    colw = total // ncol
    _tab_n[0] += 1
    # narrower body text for wide tables so they stay on the page
    sz = '16' if ncol >= 7 else ('18' if ncol >= 5 else '20')

    def cell(text, header=False):
        shade = '<w:shd w:val="clear" w:color="auto" w:fill="D9E2F3"/>' if header else ''
        rpr = ('<w:rPr>' + ('<w:b/>' if header else '')
               + f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>')
        return (f'<w:tc><w:tcPr><w:tcW w:w="{colw}" w:type="dxa"/>{shade}</w:tcPr>'
                f'<w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
                f'<w:r>{rpr}<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p></w:tc>')

    xml = ['<w:p><w:pPr><w:pStyle w:val="Caption"/></w:pPr>'
           '<w:r><w:t xml:space="preserve">Table </w:t></w:r>'
           '<w:fldSimple w:instr=" SEQ Table \\* ARABIC ">'
           f'<w:r><w:t>{_tab_n[0]}</w:t></w:r></w:fldSimple>'
           f'<w:r><w:t xml:space="preserve">: {escape(caption)}</w:t></w:r></w:p>']
    xml.append('<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/>'
               f'<w:tblW w:w="{total}" w:type="dxa"/>'
               '<w:tblBorders>'
               + ''.join(f'<w:{e} w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
                         for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
               + '</w:tblBorders></w:tblPr>')
    xml.append('<w:tblGrid>' + ''.join(f'<w:gridCol w:w="{colw}"/>' for _ in range(ncol)) + '</w:tblGrid>')
    for i, r in enumerate(rows):
        r = list(r) + [''] * (ncol - len(r))
        trPr = '<w:trPr><w:tblHeader/></w:trPr>' if i == 0 else ''
        xml.append('<w:tr>' + trPr + ''.join(cell(c, i == 0) for c in r) + '</w:tr>')
    xml.append('</w:tbl>')
    xml.append(para(''))     # spacer so the next paragraph is not glued to the table
    return ''.join(xml)


_rels = []      # (rId, target) for images


def block(items):
    """Turn a list of strings into paragraphs. '3.1 Title' becomes a Heading2,
    [[FIG:file|caption]] becomes an image, [[TAB:key|caption]] a table."""
    out = []
    for t in items:
        mf = re.match(r'^\[\[FIG:([^|]+)\|(.+)\]\]$', t, re.S)
        mt = re.match(r'^\[\[TAB:([^|]+)\|(.+)\]\]$', t, re.S)
        if mf:
            xml, rid, name = figure(mf.group(1).strip(), ' '.join(mf.group(2).split()))
            _rels.append((rid, name))
            out.append(xml)
        elif mt:
            out.append(table(mt.group(1).strip(), ' '.join(mt.group(2).split())))
        elif re.match(r'^\d\.\d\s+[A-Z]', t) and len(t) < 90:
            out.append(para(re.sub(r'^\d\.\d\s+', '', t), 'Heading2'))
        elif re.match(r'^Appendix [A-Z] - ', t):
            out.append(para(t, 'Headingbackmatter'))
        else:
            out.append(para(t))
    return ''.join(out)


# heading text -> content to insert after it
AFTER = {
    'Abstract': block(C.ABSTRACT),
    'Introduction': block(C.CH1_INTRO),
    'Problem Description, Context and Motivation': block(C.CH1_PROBLEM),
    'Objectives': block(C.CH1_OBJECTIVES),
    'Methodology': block(C.CH1_METHODOLOGY),
    'Legal, Social, Ethical and Professional Considerations': block(C.CH1_LEGAL),
    'Background': block(C.CH1_BACKGROUND),
    'Structure of Report': block(C.CH1_STRUCTURE),
    'Literature - Technology Review': block(C.CH2_INTRO),
    'Literature Review': block(C.CH2_LIT),
    'Technology Review': block(C.CH2_TECH),
    'Summary': block(C.CH2_SUMMARY),
    'Implementation': block(C.CH3_IMPL),
    'Evaluation and Results': block(C.CH4_EVAL),
    'Related Works': block(C.CH4_RELATED),
    'Conclusion': block(C.CH5_CONC),
    'Future Work': block(C.CH5_FUTURE),
    'Reflection': block(C.CH5_REFLECT),
    'References': ''.join(para(r) for r in C.REFERENCES),
}
for k, v in C.APPENDICES.items():
    AFTER[k] = block(v)


def toc_field(kind):
    """A real Table of Figures / Tables field. The template leaves these headings
    empty, so without this there is nothing for Word to populate on refresh."""
    return ('<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            f'<w:r><w:instrText xml:space="preserve"> TOC \\h \\z \\c "{kind}" </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
            '<w:r><w:t xml:space="preserve">Select this list and press F9 to populate it.</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')


TITLE = ('Fault Detection and Classification in Photovoltaic Solar Panels Using Deep Learning '
         'and Infrared Thermography')
SUBTITLE = 'A controlled comparison of convolutional and transformer architectures'
AUTHOR = '[YOUR NAME]'
DATE = '[DATE]'

SIGN_OFF = (para(f'Name: {AUTHOR}')
            + para(f'Date: {DATE}')
            + para('Signature: ______________________')
            + para(''))

BEFORE = {'Acknowledgements': SIGN_OFF}

AFTER['Acknowledgements'] = block(C.ACKNOWLEDGEMENTS)
AFTER['List of Figures'] = toc_field('Figure')
AFTER['List of Tables'] = toc_field('Table')

# title-page fields the template leaves for the student to complete
FILL = [
    ('Project Report Title', TITLE),
    ('Your Name', AUTHOR),
    ('Computing /Data Science /Web Development', 'Data Science'),
    ('Subtitle if required', SUBTITLE),
]


def main():
    zin = zipfile.ZipFile(TEMPLATE)
    doc = zin.read('word/document.xml').decode('utf-8')

    # Fill the title-page fields. Word splits text across several <w:r> runs, so a
    # phrase visible in the document often is not contiguous in the XML. Match on the
    # paragraph's combined text instead, then rewrite that paragraph's runs as one.
    def fill_titles(xml):
        def repl(m):
            p = m.group(0)
            text = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p)).strip()
            for placeholder, value in FILL:
                if text == placeholder:
                    pPr = re.search(r'<w:pPr>.*?</w:pPr>', p, re.S)
                    rPr = re.search(r'<w:rPr>.*?</w:rPr>', p, re.S)
                    return ('<w:p>' + (pPr.group(0) if pPr else '') +
                            '<w:r>' + (rPr.group(0) if rPr else '') +
                            f'<w:t xml:space="preserve">{escape(value)}</w:t></w:r></w:p>')
            return p
        return re.sub(r'<w:p[ >].*?</w:p>', repl, xml, flags=re.S)

    doc = fill_titles(doc)

    # split the body into paragraph-level chunks, keeping non-paragraph xml intact
    parts = re.split(r'(<w:p[ >].*?</w:p>)', doc, flags=re.S)

    used, out = set(), []
    for p in parts:
        if not p.startswith('<w:p'):
            out.append(p); continue

        style_m = re.search(r'w:pStyle w:val="([^"]+)"', p)
        style = style_m.group(1) if style_m else 'Normal'
        text = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p)).strip()

        # drop the template's blue guidance notes and every placeholder variant
        # (the template uses both 'Insert your text here' and 'Insert text here')
        if style == 'Guidancenotes' or re.fullmatch(
                r'insert\s+(your\s+)?text\s+here[.:]?', text, re.I):
            continue

        key0 = text.replace('–', '-').replace('—', '-').strip()
        HEADINGS = ('Heading1', 'Heading2', 'Headingbackmatter', 'Appendixes')
        if style in HEADINGS and key0 in BEFORE:
            out.append(BEFORE.pop(key0))

        out.append(p)

        if style in HEADINGS:
            key = key0
            for k in AFTER:
                if k not in used and (key == k or key.replace('-', '–') == k):
                    out.append(AFTER[k]); used.add(k); break

    newdoc = ''.join(out)

    # The template's guidance boxes were tables. Deleting the guidance paragraphs
    # empties them but leaves the borders, which render as blank boxes - strip any
    # table left with no text at all.
    def drop_empty_tables(xml):
        def repl(m):
            body = m.group(0)
            text = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', body)).strip()
            return '' if not text else body
        return re.sub(r'<w:tbl>.*?</w:tbl>', repl, xml, flags=re.S)

    newdoc = drop_empty_tables(newdoc)

    zout = zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED)
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == 'word/document.xml':
            data = newdoc.encode('utf-8')
        elif item.filename == 'word/_rels/document.xml.rels' and _rels:
            rels = data.decode('utf-8')
            add = ''.join(
                f'<Relationship Id="{rid}" '
                'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
                f'Target="media/{name}"/>' for rid, name in _rels)
            rels = rels.replace('</Relationships>', add + '</Relationships>')
            data = rels.encode('utf-8')
        zout.writestr(item, data)
    for name, blob in _media:
        zout.writestr(f'word/media/{name}', blob)
    zout.close(); zin.close()

    missing = [k for k in AFTER if k not in used]
    print(f'inserted {len(used)}/{len(AFTER)} sections')
    if missing:
        print('NOT MATCHED:', missing)
    print('figures:', _fig_n[0], '| tables:', _tab_n[0])
    print('written:', OUT)


if __name__ == '__main__':
    main()
