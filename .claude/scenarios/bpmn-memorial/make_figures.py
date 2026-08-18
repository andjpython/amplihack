"""Generates the two BPMN 2.0 figures for the Memorial Analitico.

Fixes applied against the previous version of the figures:
  * both pools are named; the Paciente is a separate black-box pool connected
    by message flows (the assignment requires "piscinas e raias");
  * intermediate events (message and timer) are present in both models, which
    the assignment requires explicitly and the old figures did not have;
  * every path terminates in an end event -- no activity is left dangling;
  * no sequence flow carries two arrowheads and none branches off the middle
    of another flow;
  * the legend has its own reserved strip, so nothing covers its text.

Run: python3 make_figures.py [output_dir]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bpmn_draw import Canvas, INK, INK_SOFT, WHITE  # noqa: E402

RED = (168, 51, 51)
RED_BG = (252, 244, 244)
TEAL = (23, 111, 97)
TEAL_BG = (240, 249, 246)
BLUE_BG = (238, 243, 250)
AMBER_BG = (253, 243, 222)

LEGEND = [
    "circulo fino = evento inicial",
    "circulo duplo = evento intermediario",
    "circulo grosso = evento final",
    "retangulo = atividade",
    "losango = gateway",
    "linha cheia = fluxo de sequencia",
    "linha tracejada = fluxo de mensagem",
]


def callouts(c, y, items, fg, bg, x0=220, total=3038, h=96):
    w = (total - 26 * (len(items) - 1)) / len(items)
    for i, txt in enumerate(items):
        x = x0 + i * (w + 26)
        c.d.rounded_rectangle(c._box(x, y - h / 2, x + w, y + h / 2),
                              radius=c._s(12), fill=bg, outline=fg, width=c._s(2))
        c.text(x + w / 2, y, txt, size=15, bold=True, color=fg, max_width=w - 30)


def build_as_is(out):
    c = Canvas(3500, 1780)
    c.title(60, 58, "PROCESSO ATUAL (AS-IS) - AGENDAMENTO DE CONSULTAS",
            "Hipotese analitica derivada do caso; deve ser validada por entrevistas, observacao do trabalho e analise de logs.")

    c.blackbox_pool(220, 130, 3400, 215, "PACIENTE (participante externo)")
    c.pool(220, 285, 3400, 1520, "Rede regional de clinicas ambulatoriais")
    c.lane(272, 285, 3400, 730, "Atendimento / recepcao")
    c.lane(272, 730, 3400, 1120, "Sistema de agendamento")
    c.lane(272, 1120, 3400, 1520, "Medico / unidade")

    a, s, m = 505, 925, 1320

    c.event(460, a, "start", "message", "Solicitacao recebida")
    c.task(680, a, "Coletar dados por canal", marker="user", fill=AMBER_BG)
    c.task(990, a, "Registrar cadastro manual", marker="user", fill=AMBER_BG)
    c.task(1350, a, "Consultar agendas separadamente", marker="user", fill=AMBER_BG)
    c.gateway(1620, a, "xor", "Ha horario disponivel?")
    c.task(1900, a, "Oferecer alternativa e aguardar", marker="user", fill=AMBER_BG)
    c.event(2160, a, "intermediate", "timer", "Espera do paciente")
    c.task(2470, a, "Comunicar paciente e unidade", marker="user", fill=AMBER_BG)
    c.gateway(2740, a, "xor", "Ha alteracao?")

    c.task(990, s, "Gravar dados e pedido", marker="service", fill=BLUE_BG)
    c.task(1620, s, "Registrar agendamento", marker="service", fill=BLUE_BG)

    c.event(2740, m, "intermediate", "message", "Agenda recebida")
    c.task(3000, m, "Realizar atendimento", marker="user", fill=AMBER_BG)
    c.event(3260, m, "end", None, "Consulta realizada")

    f = c.flow
    f([(490, a), (555, a)])
    f([(805, a), (865, a)])
    f([(990, a + 56), (990, s - 56)])
    f([(1115, s), (1350, s), (1350, a + 56)])
    f([(1475, a), (1578, a)])
    f([(1662, a), (1775, a)], label="Nao", label_at=(1718, a - 26))
    f([(2025, a), (2130, a)])
    f([(2160, a - 30), (2160, 345), (1300, 345), (1300, a - 56)],
      color=RED, label="Sem vaga: nova busca", label_at=(1730, 345))
    f([(1620, a + 42), (1620, s - 56)], label="Sim", label_at=(1620, 700))
    f([(1745, s), (2470, s), (2470, a + 56)])
    f([(2595, a), (2698, a)])
    f([(2740, a - 42), (2740, 400), (1400, 400), (1400, a - 56)],
      color=RED, label="Sim: remarcar (novo ciclo)", label_at=(2330, 400))
    f([(2740, a + 42), (2740, m - 30)], label="Nao", label_at=(2740, 1150))
    f([(2770, m), (2875, m)])
    f([(3125, m), (3230, m)])

    mf = c.message_flow
    mf([(460, 215), (460, a - 30)], label="Solicita consulta", label_at=(460, 300))
    mf([(680, 215), (680, a - 56)], label="Informa dados por telefone, balcao ou aplicativo", label_at=(770, 262))
    mf([(2470, a - 56), (2470, 215)], label="Horario comunicado", label_at=(2470, 258))

    callouts(c, 1610, ["Dados sem validacao obrigatoria", "Busca fragmentada e espera",
                       "Comunicacao nao padronizada", "Remarcacao gera novo ciclo manual"],
             RED, RED_BG)
    c.legend(220, 1720, LEGEND)
    return c.save(out)


def build_to_be(out):
    c = Canvas(3500, 2110)
    c.title(60, 58, "PROCESSO REDESENHADO (TO-BE) - AGENDAMENTO DE CONSULTAS",
            "Fluxo unico ponta a ponta: entrada padronizada, agenda integrada, comunicacao sincronizada e medicao continua.")

    c.blackbox_pool(220, 130, 3400, 215, "PACIENTE (participante externo)")
    c.pool(220, 285, 3400, 1850, "Rede regional de clinicas ambulatoriais")
    c.lane(272, 285, 3400, 690, "Atendimento / recepcao")
    c.lane(272, 690, 3400, 1240, "Sistema integrado")
    c.lane(272, 1240, 3400, 1580, "Medico / unidade")
    c.lane(272, 1580, 3400, 1850, "Gestao do processo")

    c.event(460, 470, "start", "message", "Solicitacao recebida")
    c.task(700, 470, "Capturar solicitacao padrao", marker="user", fill=TEAL_BG)
    c.task(1560, 470, "Apresentar opcoes ou incluir em fila", marker="service", fill=TEAL_BG)

    c.task(700, 930, "Validar campos e duplicidade", marker="service", fill=BLUE_BG)
    c.task(1050, 930, "Consultar disponibilidade integrada", marker="service", fill=BLUE_BG)
    c.gateway(1300, 930, "xor", "Ha vaga?")
    c.task(1590, 930, "Reservar horario provisorio", marker="service", fill=BLUE_BG)
    c.gateway(1860, 930, "event", "Aguarda resposta do paciente", label_dy=78)
    c.event(2100, 820, "intermediate", "message", "Confirmacao recebida")
    c.event(2100, 1110, "intermediate", "timer", "Prazo da reserva expira")
    c.task(2400, 820, "Confirmar e sincronizar agendas", marker="service", fill=BLUE_BG)
    c.task(2720, 820, "Enviar confirmacao e lembretes", marker="service", fill=BLUE_BG)

    c.task(2720, 1410, "Realizar check-in e consulta", marker="user", fill=TEAL_BG)
    c.gateway(3000, 1410, "and")
    c.event(3250, 1410, "end", None, "Consulta concluida")

    c.task(3000, 1715, "Monitorar KPIs e excecoes", marker="user", fill=TEAL_BG)
    c.event(3300, 1715, "end", None, "Indicadores atualizados")

    f = c.flow
    f([(490, 470), (575, 470)])
    f([(700, 526), (700, 874)])
    f([(825, 930), (925, 930)])
    f([(1175, 930), (1258, 930)])
    f([(1300, 888), (1300, 470), (1435, 470)], label="Nao", label_at=(1300, 660))
    f([(1560, 414), (1560, 360), (1050, 360), (1050, 874)],
      color=TEAL, label="Nova escolha do paciente", label_at=(1290, 360))
    f([(1342, 930), (1465, 930)], label="Sim", label_at=(1404, 904))
    f([(1715, 930), (1818, 930)])
    f([(1860, 888), (1860, 820), (2070, 820)])
    f([(1860, 972), (1860, 1110), (2070, 1110)])
    f([(2130, 820), (2275, 820)])
    f([(2100, 1140), (2100, 1200), (1050, 1200), (1050, 986)],
      color=TEAL, label="Reserva expira: vaga volta a oferta", label_at=(1640, 1200))
    f([(2525, 820), (2595, 820)])
    f([(2720, 876), (2720, 1354)])
    f([(2845, 1410), (2958, 1410)])
    f([(3042, 1410), (3220, 1410)])
    f([(3000, 1452), (3000, 1659)])
    f([(3125, 1715), (3270, 1715)])

    mf = c.message_flow
    mf([(460, 215), (460, 440)], label="Solicita consulta", label_at=(460, 300))
    mf([(1680, 414), (1680, 215)], label="Opcoes e posicao na fila", label_at=(1700, 262))
    mf([(2100, 215), (2100, 790)], label="Confirma, cancela ou remarca", label_at=(2100, 300))
    mf([(2720, 764), (2720, 215)], label="Confirmacao e lembretes", label_at=(2720, 262))

    callouts(c, 1940, ["Campos obrigatorios e trilha de auditoria", "Agenda unica e reserva com prazo",
                       "Lembretes com autosservico", "Ciclo de melhoria com KPIs"],
             TEAL, TEAL_BG)
    c.legend(220, 2050, LEGEND)
    return c.save(out)


if __name__ == "__main__":
    outdir = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "output")
    outdir.mkdir(parents=True, exist_ok=True)
    print(build_as_is(outdir / "Figura1_AS-IS_corrigido.png"))
    print(build_to_be(outdir / "Figura2_TO-BE_corrigido.png"))
