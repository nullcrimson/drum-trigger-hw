# Build the documentation images: schematic PDF + per-sheet PNG, per-layer PCB PNG (with F.Fab references),
# PCB PDF, 3D renders. Output: docs/ (PDFs) and docs/images/ (PNGs).
# Run from the repo root:  python tools/build_review.py   (needs PyMuPDF: pip install pymupdf)
# KiCad 10 bin folder: KICAD_BIN env var, default C:\Program Files\KiCad\10.0\bin.
# Reads the project only; the board copy with hidden values is made in a temp folder.
import os, re, subprocess, tempfile, shutil, glob, sys
import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRJ = os.path.join(ROOT, 'hardware')
PCB = os.path.join(PRJ, 'drum-trigger-module.kicad_pcb')
SCH = os.path.join(PRJ, 'drum-trigger-module.kicad_sch')
DOCS = os.path.join(ROOT, 'docs')
OUT = os.path.join(DOCS, 'images')
KBIN = os.environ.get('KICAD_BIN', r'C:\Program Files\KiCad\10.0\bin')
CLI = os.path.join(KBIN, 'kicad-cli.exe')
KPY = os.path.join(KBIN, 'python.exe')
PX = 4000  # PNG width

LAYERS = [  # (file, layers, mirror)
    ('02-top-copper', 'F.Cu,F.Fab,Edge.Cuts', False),
    ('03-in1-gnd', 'In1.Cu,F.Fab,Edge.Cuts', False),
    ('04-in2-power', 'In2.Cu,F.Fab,Edge.Cuts', False),
    ('05-bottom-copper', 'B.Cu,F.Fab,Edge.Cuts', False),
    ('06-top-silkscreen', 'F.Silkscreen,F.Mask,Edge.Cuts', False),
    ('07-bottom-silkscreen', 'B.Silkscreen,B.Mask,Edge.Cuts', True),
]


# default-theme colours that vanish on a white background -> readable ones
RECOLOR = {
    '#AFAFAF': '#000000',  # F.Fab (references, part outlines)
    '#F2EDA1': '#000000',  # F.Silkscreen
    '#E8B2A7': '#000000',  # B.Silkscreen
    '#D864FF': '#C8C8C8',  # F.Mask openings -> light grey pads
    '#D0D2CD': '#000000',  # Edge.Cuts
}


def run(args):
    r = subprocess.run(args, capture_output=True, text=True, errors="replace")
    if r.returncode:
        sys.exit(f'failed: {args}\n{r.stdout}\n{r.stderr}')


def to_png(src, dst, width=PX):
    doc = pymupdf.open(src)
    for n, page in enumerate(doc):
        z = width / page.rect.width
        pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
        pix.save(dst if len(doc) == 1 else dst.replace('.png', f'-{n + 1}.png'))


os.makedirs(OUT, exist_ok=True)
tmp = tempfile.mkdtemp()
try:
    # board copy with value fields hidden, so F.Fab shows references only
    bcopy = os.path.join(tmp, 'board.kicad_pcb')
    shutil.copy(PCB, bcopy)
    shutil.copy(PCB.replace('.kicad_pcb', '.kicad_pro'), os.path.join(tmp, 'board.kicad_pro'))
    # and parts outside the board edge removed (they would stretch the plot area)
    run([KPY, '-c', "import pcbnew,sys\nb=pcbnew.LoadBoard(sys.argv[1])\ne=b.GetBoardEdgesBoundingBox()\n"
         "[fp.Value().SetVisible(False) for fp in b.GetFootprints()]\n"
         "[b.Remove(fp) for fp in list(b.GetFootprints()) if not e.Contains(fp.GetPosition())]\n"
         "pcbnew.SaveBoard(sys.argv[1],b)", bcopy])

    # schematic: vector PDF + one PNG per sheet
    run([CLI, 'sch', 'export', 'pdf', '-o', os.path.join(DOCS, 'schematic.pdf'), SCH])
    sdir = os.path.join(tmp, 'sch')
    run([CLI, 'sch', 'export', 'svg', '-o', sdir, SCH])
    for f in sorted(glob.glob(os.path.join(sdir, '*.svg'))):
        name = os.path.splitext(os.path.basename(f))[0].replace('drum-trigger-module-', '').replace('drum-trigger-module', 'root')
        if name.startswith('Trigger Input 2'):
            continue  # second instance of the Trigger Input 1 sheets, same drawing
        name = {'Trigger Input 1': 'trigger-input', 'Trigger Input 1-Analog Frontend 1': 'analog-frontend'}.get(name, name)
        name = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
        to_png(f, os.path.join(OUT, f'sch-{name}.png'), 3500)

    # PCB layers: SVG -> PNG, white background
    for name, layers, mirror in LAYERS:
        svg = os.path.join(tmp, name + '.svg')
        args = [CLI, 'pcb', 'export', 'svg', '--mode-single', '--fit-page-to-board', '--exclude-drawing-sheet',
                '--drill-shape-opt', '2', '-l', layers, '-o', svg, bcopy]
        if mirror:
            args.insert(4, '--mirror')
        run(args)
        text = open(svg, encoding='utf-8').read()
        for old, new in RECOLOR.items():
            text = text.replace(old, new)
        open(svg, 'w', encoding='utf-8').write(text)
        to_png(svg, os.path.join(OUT, name + '.png'))

    # PCB vector PDF, one page per layer, references on every page
    run([CLI, 'pcb', 'export', 'pdf', '--mode-multipage', '-l',
         'F.Cu,In1.Cu,In2.Cu,B.Cu,F.Silkscreen,B.Silkscreen', '--cl', 'F.Fab,Edge.Cuts',
         '-o', os.path.join(DOCS, 'pcb-layers.pdf'), bcopy])

    # 3D renders
    for side, fn in (('top', '01-3d-top.png'), ('bottom', '08-3d-bottom.png')):
        run([CLI, 'pcb', 'render', '--side', side, '--quality', 'high', '-w', '3200', '-h', '2400',
             '--background', 'opaque', '-o', os.path.join(OUT, fn), PCB])
finally:
    shutil.rmtree(tmp, ignore_errors=True)
for d in (DOCS, OUT):
    for f in sorted(os.listdir(d)):
        if os.path.isfile(os.path.join(d, f)):
            print(f'  {os.path.relpath(os.path.join(d, f), ROOT):40s} {os.path.getsize(os.path.join(d, f)) // 1024:6d} KB')
