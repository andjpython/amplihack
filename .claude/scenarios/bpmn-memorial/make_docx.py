# -*- coding: utf-8 -*-
"""Monta o Memorial Analitico corrigido (.docx) e o texto do campo de resposta.

As figuras ficam em secoes paisagem para que o texto dentro dos modelos BPMN
continue legivel; o restante do documento e retrato.

Run: python3 make_docx.py [output_dir]
"""

import sys
from pathlib import Path

import docx
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).parent))
import conteudo as C  # noqa: E402

INK = RGBColor(0x1A, 0x2A, 0x40)
SOFT = RGBColor(0x5A, 0x68, 0x7C)


def _set_margins(section, top=2.5, bottom=2.0, left=2.5, right=2.0):
    section.top_margin, section.bottom_margin = Cm(top), Cm(bottom)
    section.left_margin, section.right_margin = Cm(left), Cm(right)


def _portrait(section):
    section.orientation = WD_ORIENT.PORTRAIT
    section.page_width, section.page_height = Cm(21.0), Cm(29.7)
    _set_margins(section)


def _landscape(section):
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width, section.page_height = Cm(29.7), Cm(21.0)
    _set_margins(section, top=1.5, bottom=1.5, left=1.5, right=1.5)


def _body(doc, text, size=11, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=8, italic=False,
          color=INK, bold=False):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.font.size, r.font.color.rgb, r.italic, r.bold = Pt(size), color, italic, bold
    return p


def _heading(doc, text, level=1):
    sizes = {1: 14, 2: 12}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14 if level == 1 else 10)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    r.bold = True
    r.font.size, r.font.color.rgb = Pt(sizes[level], ), INK
    return p


def _table(doc, rows, widths=None):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, cell_text in enumerate(row):
            cell = t.cell(i, j)
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(cell_text)
            r.font.size = Pt(9)
            r.bold = (i == 0)
            r.font.color.rgb = INK
    if widths:
        for row in t.rows:
            for j, w in enumerate(widths):
                row.cells[j].width = Cm(w)
    return t


def _figure(doc, image_path, caption, width_cm=26.7):
    doc.add_picture(str(image_path), width=Cm(width_cm))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    _body(doc, caption, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, color=SOFT)


def build(figdir: Path, out: Path):
    doc = docx.Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    _portrait(doc.sections[0])

    # ---- capa ------------------------------------------------------------
    _body(doc, C.CAPA["titulo"], size=20, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, bold=True)
    _body(doc, C.CAPA["subtitulo"], size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, bold=True)
    _body(doc, C.CAPA["linha3"], size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12, color=SOFT)
    _body(doc, C.CAPA["objetivo"], size=10, space_after=12, italic=True, color=SOFT)
    for linha in C.CAPA["identificacao"]:
        _body(doc, linha, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=1)

    secoes = dict((titulo, paras) for titulo, paras in C.SECOES)

    def secao(titulo, level=1):
        _heading(doc, titulo, level)
        for par in secoes.get(titulo, []):
            _body(doc, par)

    secao("1. Delimitação e método")
    secao("2. Fundamentação teórica")
    for sub in ["2.1 Gestão por processos e visão ponta a ponta", "2.2 BPMN 2.0 e seus elementos",
                "2.3 AS-IS, TO-BE, clientes e melhoria",
                "2.4 Indicadores e evidência no contexto da saúde",
                "2.5 Padronização e eliminação de desperdícios",
                "2.6 Automação como apoio à eficiência operacional"]:
        secao(sub, level=2)

    secao("3. Processo atual (AS-IS)")

    # ---- figura 1 (paisagem) --------------------------------------------
    _landscape(doc.add_section(WD_SECTION.NEW_PAGE))
    _figure(doc, figdir / "Figura1_AS-IS_corrigido.png",
            "Figura 1 - Modelo BPMN analítico do processo atual (AS-IS). "
            "Fonte: elaboração própria, 2026.")
    _portrait(doc.add_section(WD_SECTION.NEW_PAGE))

    _body(doc, "As desconexões identificadas no modelo atual estão sintetizadas no Quadro 1. "
               "Cada uma delas recebe tratamento explícito no processo redesenhado " + C.cit("desconexoes") + ".")
    _table(doc, C.TAB_DESCONEXOES, widths=[4.5, 6.0, 6.0])
    _body(doc, "Quadro 1 - Desconexões do processo atual. Fonte: elaboração própria, 2026.",
          size=9, align=WD_ALIGN_PARAGRAPH.CENTER, color=SOFT)

    secao("4. Processo redesenhado (TO-BE)")

    # ---- figura 2 (paisagem) --------------------------------------------
    _landscape(doc.add_section(WD_SECTION.NEW_PAGE))
    _figure(doc, figdir / "Figura2_TO-BE_corrigido.png",
            "Figura 2 - Modelo BPMN analítico do processo futuro (TO-BE). "
            "Fonte: elaboração própria, 2026.")
    _portrait(doc.add_section(WD_SECTION.NEW_PAGE))

    _heading(doc, "4.1 Regras e responsabilidades", 2)
    _body(doc, "O dono do processo é o papel responsável por manter o desempenho do fluxo ponta a "
               "ponta, e não apenas de um setor " + C.cit("dono_do_processo") + ".")
    for papel, desc in C.RESPONSAVEIS:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(f"{papel}: ")
        r.bold, r.font.size, r.font.color.rgb = True, Pt(11), INK
        r2 = p.add_run(desc)
        r2.font.size, r2.font.color.rgb = Pt(11), INK

    _heading(doc, "4.2 Justificativa das melhorias", 2)
    _table(doc, C.TAB_MELHORIAS, widths=[4.0, 6.5, 6.0])
    _body(doc, "Quadro 2 - Princípios aplicados no redesenho. Fonte: elaboração própria, 2026.",
          size=9, align=WD_ALIGN_PARAGRAPH.CENTER, color=SOFT)

    secao("5. Indicadores de desempenho (KPIs)")
    _table(doc, C.TAB_KPIS, widths=[7.0, 4.5, 5.0])
    _body(doc, "Quadro 3 - Indicadores de desempenho propostos. Fonte: elaboração própria, 2026.",
          size=9, align=WD_ALIGN_PARAGRAPH.CENTER, color=SOFT)

    _heading(doc, "6. Implantação, governança e riscos")
    for i, passo in enumerate(C.IMPLANTACAO, 1):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(f"{i}. {passo}")
        r.font.size, r.font.color.rgb = Pt(11), INK
    for par in C.RISCOS:
        _body(doc, par)

    secao("7. Conclusão")

    # ---- apendice --------------------------------------------------------
    doc.add_page_break()
    _heading(doc, "Apêndice A - Texto para colar no campo de resposta do AVA")
    total = len("\n\n".join(C.RESPOSTA))
    _body(doc, f"Versão condensada com {total} caracteres, incluindo espaços, "
               f"abaixo do limite de {C.LIMITE_CAMPO_RESPOSTA:,}".replace(",", ".") + " caracteres.",
          size=10, italic=True, color=SOFT)
    for par in C.RESPOSTA:
        _body(doc, par)

    _heading(doc, "Referências")
    for ref in C.REFERENCIAS:
        p = _body(doc, ref, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=6)
        p.paragraph_format.line_spacing = 1.0

    doc.save(str(out))
    return out


if __name__ == "__main__":
    base = Path(__file__).parent
    outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else base / "output"
    outdir.mkdir(parents=True, exist_ok=True)

    texto = "\n\n".join(C.RESPOSTA)
    if len(texto) > C.LIMITE_CAMPO_RESPOSTA:
        raise SystemExit(f"texto do campo de resposta com {len(texto)} caracteres, "
                         f"acima do limite de {C.LIMITE_CAMPO_RESPOSTA}")
    (outdir / "Texto_campo_resposta.txt").write_text(texto, encoding="utf-8")
    print(outdir / "Texto_campo_resposta.txt", f"({len(texto)} caracteres)")
    print(build(outdir, outdir / "Memorial_Analitico_BPM_Agendamento_Clinicas_corrigido.docx"))
