# -*- coding: utf-8 -*-
"""Texto do Memorial Analitico e do campo de resposta.

Separado do gerador para que a revisao de conteudo nao exija mexer em codigo
de formatacao.
"""

# ---------------------------------------------------------------------------
# Paginas do livro da disciplina.
#
# ATENCAO: as tres primeiras ja constavam da versao anterior do memorial. As
# demais foram sugeridas por uma revisao externa e NAO puderam ser conferidas
# aqui, porque o dominio da biblioteca virtual da UNIASSELVI e bloqueado pelo
# proxy de rede desta sessao. Confira cada uma no livro digital da disciplina
# antes de enviar. Deixe como None para que a citacao saia sem pagina, o que e
# aceitavel na NBR 10520 para referencia geral a obra.
# ---------------------------------------------------------------------------
PAGINAS = {
    "ciclo_bpm": "p. 55-130",       # ja constava do memorial
    "visao_ponta_a_ponta": "p. 3-12",  # ja constava do memorial
    "as_is_to_be": "p. 69-98",      # ja constava do memorial
    "bpmn_elementos": None,         # revisao externa sugeriu "p. 154-180"
    "desconexoes": None,            # revisao externa sugeriu "p. 81"
    "dono_do_processo": None,       # revisao externa sugeriu "p. 35"
    "beneficios": None,             # revisao externa sugeriu "p. 21"
    "abordagens_melhoria": None,    # revisao externa sugeriu "p. 87-97"
    "bpms": None,                   # revisao externa sugeriu "p. 185-193"
}


def cit(chave, autor="GONCALVES, 2013"):
    pagina = PAGINAS.get(chave)
    return f"({autor}, {pagina})" if pagina else f"({autor})"


CAPA = {
    "titulo": "MEMORIAL ANALÍTICO",
    "subtitulo": "Redesenho do Processo de Agendamento de Consultas",
    "linha3": "Aplicação de BPM e BPMN 2.0 em uma rede regional de clínicas ambulatoriais",
    "objetivo": ("Objetivo: representar o processo atual, diagnosticar desconexões e propor um "
                 "processo futuro com maior eficiência, padronização, qualidade de dados e melhor "
                 "experiência do paciente."),
    "identificacao": [
        "Acadêmico: Anderson Jacinto da Silveira",
        "Matrícula: 7349248",
        "Curso: Engenharia de Software",
        "Disciplina: Modelagem e Gestão de Processos de Negócios (GTI03)",
        "Avaliação III — Desafio Profissional — Individual",
        "Data: agosto de 2026",
    ],
}

SECOES = [
    ("1. Delimitação e método", [
        "Este memorial analisa o processo de agendamento de consultas de uma rede regional de "
        "clínicas ambulatoriais. O escopo começa na solicitação do paciente e termina na realização "
        "da consulta e no registro dos resultados operacionais. A abordagem combina o conteúdo da "
        "disciplina com a notação BPMN 2.0, literatura científica sobre BPM em saúde e estudos de "
        "acesso e não comparecimento.",

        "Premissa de validade: o enunciado informa sintomas, mas não descreve todas as atividades "
        "reais. Por isso, o AS-IS apresentado é uma hipótese analítica consistente com o caso. "
        "Antes de qualquer implantação, deve ser validado por entrevistas, observação do trabalho, "
        "amostragem de cadastros e análise dos logs do sistema.",

        "O método proposto segue cinco movimentos: delimitar o processo ponta a ponta; levantar o "
        "AS-IS; localizar esperas, retrabalhos, erros e falhas de comunicação; desenhar o TO-BE; e "
        "definir indicadores, governança e ciclo de melhoria. Essa sequência é coerente com as "
        f"fases de modelagem, análise, desenho e gestão do desempenho apresentadas por Gonçalves "
        f"(2013{', ' + PAGINAS['ciclo_bpm'] if PAGINAS['ciclo_bpm'] else ''}).",
    ]),

    ("2. Fundamentação teórica", []),

    ("2.1 Gestão por processos e visão ponta a ponta", [
        "Processo de negócio é um conjunto de atividades inter-relacionadas que transforma entradas "
        "em saídas com valor. O BPM amplia essa visão ao integrar métodos, pessoas, aplicações, "
        "documentos e informação para identificar, desenhar, executar, medir, monitorar e controlar "
        "processos alinhados aos objetivos organizacionais. Seu foco deve permanecer no resultado "
        "ponta a ponta e no valor entregue ao cliente, evitando a otimização isolada de um setor "
        f"{cit('visao_ponta_a_ponta')}.",
    ]),

    ("2.2 BPMN 2.0 e seus elementos", [
        "A Business Process Model and Notation (BPMN) fornece uma linguagem gráfica comum para "
        "representar processos. Nos modelos deste trabalho, eventos marcam início, ocorrências "
        "intermediárias e término; atividades representam trabalho; gateways expressam decisões e "
        "paralelismo; fluxos de sequência indicam ordem; e as swimlanes explicitam "
        "responsabilidades. A especificação normativa vigente é a BPMN 2.0.2, publicada pela Object "
        "Management Group (OMG, 2013), e a documentação da Camunda detalha tarefas, gateways e "
        "eventos implementáveis (CAMUNDA, 2026).",

        "Na taxonomia adotada pela disciplina, os eventos classificam-se em inicial, quando disparam "
        "a instância; intermediário, quando algo ocorre durante a execução e altera seu curso, como "
        "o recebimento de uma confirmação ou o vencimento de um prazo; e final, quando encerram um "
        "caminho do processo. Os objetos de conexão ligam os elementos do fluxo. As swimlanes "
        "dividem-se em piscinas, que representam participantes autônomos e se comunicam entre si "
        "por fluxos de mensagem, e raias, que separam responsabilidades dentro de um mesmo "
        f"participante {cit('bpmn_elementos')}. Por essa razão, o paciente foi representado como "
        "piscina distinta da rede de clínicas nas duas figuras deste memorial.",
    ]),

    ("2.3 AS-IS, TO-BE, clientes e melhoria", [
        "O AS-IS registra como o trabalho ocorre no momento e cria entendimento comum para "
        "localizar falhas. O TO-BE especifica o processo futuro e corrige rupturas à luz dos "
        f"objetivos de desempenho {cit('as_is_to_be')}. O estudo das desconexões — pontos em que a "
        "informação, a responsabilidade ou o fluxo se interrompem entre participantes — é o "
        "instrumento que liga um modelo ao outro, pois cada desconexão identificada no AS-IS deve "
        f"ter tratamento explícito no TO-BE {cit('desconexoes')}.",

        "Neste caso, o paciente é o cliente externo; atendimento, recepção, unidades, médicos, TI e "
        "gestão são clientes internos, pois recebem e fornecem informações necessárias ao fluxo. A "
        "melhoria contínua depende de padrão, mensuração e revisão periódica. Automatizar sem "
        "corrigir regras e responsabilidades apenas acelera um processo defeituoso.",
    ]),

    ("2.4 Indicadores e evidência no contexto da saúde", [
        "Indicadores transformam objetivos em medidas e permitem verificar eficiência e eficácia. "
        "Em saúde, uma revisão sistemática encontrou evidência favorável ao uso de BPM para "
        "desenhar, otimizar e automatizar processos clínicos, com ênfase na participação das "
        "equipes e no suporte tecnológico (DE RAMÓN FERNÁNDEZ; RUIZ FERNÁNDEZ; SABUCO GARCÍA, "
        "2020). Em agendamento, uma revisão de 105 estudos identificou antecedência elevada e "
        "histórico de faltas entre os determinantes mais frequentes de não comparecimento, "
        "justificando medir tempo de acesso, confirmação e não comparecimento (DANTAS et al., 2018).",
    ]),

    ("2.5 Padronização e eliminação de desperdícios", [
        "Padronizar é fixar entradas, critérios de decisão e mensagens de modo que a mesma situação "
        "produza sempre o mesmo tratamento, reduzindo variação e dependência de conhecimento tácito "
        "individual. A partir desse padrão torna-se possível reconhecer o desperdício, entendido "
        "como qualquer atividade que consome tempo e recurso sem acrescentar valor para o cliente "
        "do processo: espera, transporte de informação, retrabalho de correção, busca repetida do "
        "mesmo dado e comunicação duplicada.",

        "Em processos administrativos e de serviços, o desperdício raramente aparece como estoque "
        "físico; ele se manifesta como fila, conferência manual e reentrada de dados. Medir o tempo "
        "de ciclo e a taxa de retrabalho é o que torna esse desperdício visível, já que ambos "
        "capturam, respectivamente, a duração total da instância e a proporção de instâncias que "
        "precisam voltar a uma etapa anterior. A redução de tempo de ciclo e de retrabalho está "
        "entre os benefícios diretamente atribuídos à gestão por processos, e as abordagens de "
        "melhoria disponíveis vão do redesenho incremental à reengenharia, conforme a magnitude da "
        f"mudança pretendida {cit('abordagens_melhoria')}.",
    ]),

    ("2.6 Automação como apoio à eficiência operacional", [
        "Automação, em BPM, é a execução por sistema de passos antes conduzidos manualmente: "
        "validação de dados, consulta de disponibilidade, reserva, sincronização de agendas, "
        "disparo de comunicações e registro de trilha de auditoria. Seu ganho é velocidade, "
        "rastreabilidade e consistência, nunca a substituição do julgamento sobre regras e "
        "responsabilidades. As suítes de gestão de processos de negócio (BPMS) são o meio técnico "
        f"usual dessa execução, integrando modelo, motor de execução e monitoramento {cit('bpms')}.",

        "Automatizar um processo cujas regras estão erradas apenas acelera o erro e aumenta a "
        "escala do retrabalho. Por isso a sequência correta é padronizar, corrigir a regra e só "
        "então automatizar, preservando canal humano para exceções e para o paciente com baixa "
        "autonomia digital.",
    ]),

    ("3. Processo atual (AS-IS)", [
        "A partir dos sintomas fornecidos, o fluxo atual foi reconstruído com o paciente como "
        "participante externo, representado em piscina própria, e a rede de clínicas organizada em "
        "três raias. O paciente solicita a consulta; a recepção coleta e registra dados, consulta "
        "agendas e comunica o resultado; o sistema armazena cadastro e agendamento; e a unidade "
        "recebe a agenda e presta o atendimento. Falta de vaga leva a um evento intermediário de "
        "tempo — a espera do paciente — e devolve a instância à busca; alteração posterior devolve "
        "a instância à consulta de agendas, gerando um ciclo de retrabalho.",
    ]),

    ("4. Processo redesenhado (TO-BE)", [
        "O redesenho propõe uma entrada padronizada e uma agenda integrada. Campos obrigatórios, "
        "validação de formato e verificação de duplicidade elevam a qualidade do cadastro. A "
        "disponibilidade é pesquisada em todas as unidades conforme regras de especialidade, "
        "profissional, prioridade e preferência. A reserva provisória evita dupla ocupação e é "
        "controlada por um gateway baseado em eventos: ou chega a confirmação do paciente, "
        "representada por evento intermediário de mensagem, ou o prazo vence, representado por "
        "evento intermediário de tempo, e a vaga retorna imediatamente à oferta. A confirmação "
        "sincroniza as agendas; lembretes permitem confirmar, cancelar ou remarcar; e um gateway "
        "paralelo garante que o encerramento da consulta alimente também o painel de indicadores.",
    ]),

    ("4.1 Regras e responsabilidades", []),
    ("4.2 Justificativa das melhorias", []),
    ("5. Indicadores de desempenho (KPIs)", [
        "As metas numéricas abaixo são propostas iniciais, não resultados observados. A clínica "
        "deve medir uma linha de base de pelo menos 30 dias, confirmar a qualidade dos dados e "
        "então aprovar metas por unidade e especialidade.",
    ]),

    ("6. Implantação, governança e riscos", []),

    ("7. Conclusão", [
        "O problema apresentado não é apenas tecnológico: decorre da organização do trabalho, da "
        "qualidade da informação e da coordenação entre participantes. O TO-BE transforma o "
        "agendamento em processo ponta a ponta, com entrada padronizada, agenda integrada, "
        "comunicação sincronizada, tratamento explícito de exceções e mensuração contínua. A "
        "proposta tende a reduzir espera, retrabalho, remarcações e erros, mas sua efetividade "
        "depende da validação do AS-IS, de uma linha de base confiável, da participação dos "
        "envolvidos e de implantação gradual.",
    ]),
]

RESPONSAVEIS = [
    ("Atendimento / recepção", "Apoiar o paciente, tratar exceções e garantir que a solicitação siga o padrão."),
    ("Sistema integrado", "Validar dados, pesquisar disponibilidade, reservar, sincronizar agendas, registrar trilha de auditoria e disparar comunicações."),
    ("Médico / unidade", "Manter disponibilidade atualizada, receber alterações em tempo real e realizar check-in e atendimento."),
    ("Dono do processo", "Acompanhar indicadores, remover causas de recorrência e autorizar mudanças de regra."),
    ("Paciente", "Confirmar, cancelar ou remarcar pelo canal disponível, com alternativa de apoio humano."),
]

TAB_DESCONEXOES = [
    ("Desconexão", "Causa provável a validar", "Efeito no processo"),
    ("Dados incorretos ou incompletos", "Campos livres, ausência de validação e duplicidade de cadastro",
     "Correção posterior, demora e risco de comunicação incorreta"),
    ("Tempo de espera elevado", "Consulta fragmentada de agendas e dependência de conferência manual",
     "Maior tempo entre solicitação e confirmação"),
    ("Alto número de remarcações", "Mudanças tratadas fora de fluxo único e sem reaproveitamento imediato da vaga",
     "Retrabalho, ociosidade e insatisfação"),
    ("Falhas de comunicação", "Canais diferentes, ausência de confirmação e atualização não simultânea",
     "Paciente, médico e unidade operam com versões distintas"),
]

TAB_MELHORIAS = [
    ("Princípio aplicado", "Mudança no TO-BE", "Resultado esperado"),
    ("Visão ponta a ponta", "Agenda e comunicação tratadas como um único processo", "Menos transferências e versões divergentes"),
    ("Padronização", "Campos, critérios e mensagens uniformes", "Menor variação e menos registros defeituosos"),
    ("Eliminação de desperdícios", "Remoção de buscas repetidas, correções e avisos duplicados", "Menor tempo de ciclo e menor taxa de retrabalho"),
    ("Automação com controle", "Validação, reserva com prazo, lembretes e sincronização automáticos", "Velocidade, rastreabilidade e confiabilidade"),
    ("Orientação ao cliente", "Alternativas, confirmação e autosserviço assistido", "Melhor previsibilidade e experiência do paciente"),
]

TAB_KPIS = [
    ("KPI e fórmula", "Finalidade", "Frequência / meta inicial"),
    ("Tempo médio de agendamento = soma do tempo solicitação–confirmação / solicitações confirmadas",
     "Medir velocidade do processo administrativo", "Diário e semanal / reduzir 30% em 90 dias"),
    ("Tempo médio de acesso = soma do tempo solicitação–consulta / consultas realizadas",
     "Medir espera percebida pelo paciente", "Semanal / reduzir conforme capacidade e prioridade clínica"),
    ("Tempo de ciclo por instância = instante de encerramento – instante de solicitação",
     "Expor desperdício de espera e de retrabalho", "Semanal / linha de base antes da meta"),
    ("Taxa de retrabalho = instâncias que retornam a etapa anterior / instâncias iniciadas × 100",
     "Medir correções e novos ciclos evitáveis", "Semanal / reduzir 25% em 90 dias"),
    ("Índice de remarcações = consultas remarcadas / consultas agendadas × 100",
     "Controlar instabilidade da agenda", "Semanal / reduzir 20% em 90 dias"),
    ("Registros incorretos = cadastros reprovados / cadastros auditados × 100",
     "Controlar qualidade da informação", "Semanal / abaixo de 2%"),
    ("Taxa de confirmação = consultas confirmadas / consultas elegíveis × 100",
     "Medir alcance e resposta às comunicações", "Diário / acima de 90%"),
    ("Taxa de não comparecimento = faltas / consultas confirmadas × 100",
     "Avaliar perda de capacidade e barreiras de acesso", "Semanal / reduzir 15% em 90 dias"),
    ("Ocupação efetiva = consultas realizadas / horários disponíveis × 100",
     "Equilibrar uso da capacidade sem induzir sobrecarga", "Semanal / meta por especialidade"),
]

IMPLANTACAO = [
    "Descobrir e validar. Realizar entrevistas, observação, análise de 30 dias de logs e amostra de "
    "cadastros; validar o AS-IS com recepção, médicos, unidades, TI e representantes dos pacientes.",
    "Projetar e configurar. Definir dono do processo, dados obrigatórios, regras de disponibilidade, "
    "prazo da reserva provisória, mensagens, integrações, perfis de acesso, exceções e critérios de aceite.",
    "Pilotar. Executar o TO-BE em uma unidade por quatro semanas, comparar KPIs com a linha de base "
    "e registrar incidentes e feedback.",
    "Corrigir e expandir. Ajustar regras e treinamento antes de ampliar para a rede; publicar "
    "procedimento operacional e plano de contingência.",
    "Melhorar continuamente. Revisão semanal no piloto e mensal após estabilização, com backlog "
    "priorizado pelo dono do processo.",
]

RISCOS = [
    "Proteção de dados: dados de saúde são dados pessoais sensíveis. O processo deve observar "
    "finalidade, necessidade, adequação, controle de acesso, trilha de auditoria, retenção "
    "compatível e medidas técnicas e administrativas de segurança. A LGPD exige limitar o "
    "tratamento ao mínimo necessário e proteger os dados contra acessos e alterações não "
    "autorizados (BRASIL, 2018).",

    "Riscos relevantes incluem integração incompleta entre agendas, baixa adesão das equipes, "
    "excesso de mensagens, exclusão de pacientes com baixa alfabetização digital e automação de "
    "regras inadequadas. As respostas são piloto controlado, canal humano alternativo, treinamento "
    "por função, monitoramento de falhas, governança de mudanças e revisão periódica das regras.",
]

REFERENCIAS = [
    "BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais. "
    "Brasília, DF: Presidência da República, 2018. Disponível em: "
    "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm. "
    "Acesso em: 15 ago. 2026.",

    "CAMUNDA. BPMN 2.0 implementation reference. Berlim: Camunda, 2026. Disponível em: "
    "https://docs.camunda.org/manual/latest/reference/bpmn20/. Acesso em: 15 ago. 2026.",

    "DANTAS, L. F.; FLECK, J. L.; CYRINO OLIVEIRA, F. L.; HAMACHER, S. No-shows in appointment "
    "scheduling: a systematic literature review. Health Policy, v. 122, n. 4, p. 412-421, 2018. "
    "DOI: https://doi.org/10.1016/j.healthpol.2018.02.002.",

    "DE RAMÓN FERNÁNDEZ, A.; RUIZ FERNÁNDEZ, D.; SABUCO GARCÍA, Y. Business Process Management for "
    "optimizing clinical processes: a systematic literature review. Health Informatics Journal, "
    "v. 26, n. 2, p. 1305-1320, 2020. DOI: https://doi.org/10.1177/1460458219877092.",

    "GONÇALVES, Peterson Martins. Modelagem e gestão de processos de negócios. Indaial: UNIASSELVI, "
    "2013. 205 p. ISBN 978-85-7830-770-7.",

    "OBJECT MANAGEMENT GROUP. Business Process Model and Notation (BPMN), version 2.0.2. Needham: "
    "OMG, 2013. Disponível em: https://www.omg.org/spec/BPMN/2.0.2/. Acesso em: 15 ago. 2026.",
]


# ---------------------------------------------------------------------------
# Texto do campo de resposta do AVA (limite de 6.000 caracteres com espacos).
# O gerador falha se o limite for ultrapassado.
# ---------------------------------------------------------------------------
LIMITE_CAMPO_RESPOSTA = 6000

RESPOSTA = [
    "O agendamento de consultas deve ser tratado de ponta a ponta, da solicitação até a realização "
    "da consulta e o registro do resultado, porque o BPM integra pessoas, regras, informações e "
    "tecnologia para gerar valor ao cliente, e não para otimizar setores isolados. O paciente é o "
    "cliente externo; atendimento, recepção, unidades, médicos, TI e gestão são clientes internos, "
    "pois dependem de informações corretas e tempestivas uns dos outros. A BPMN 2.0 representa esse "
    "fluxo por eventos de início, intermediários e fim, atividades, gateways, fluxos de sequência, "
    "piscinas e raias. Nos modelos deste trabalho o paciente aparece como piscina distinta da rede "
    "de clínicas, ligada a ela por fluxos de mensagem, e as raias separam atendimento, sistema, "
    "médico/unidade e gestão do processo, tornando responsabilidades e exceções explícitas "
    "(GONÇALVES, 2013; OMG, 2013).",

    "O AS-IS proposto, ainda a validar por entrevistas, observação e logs, inicia quando o paciente "
    "solicita a consulta. O atendente coleta dados pelo canal disponível, registra o cadastro, "
    "consulta agendas separadamente, oferece um horário e comunica paciente e unidade. Sem vaga, um "
    "evento intermediário de tempo representa a espera e devolve a instância à busca; quando "
    "paciente ou médico pede alteração, o fluxo retorna à consulta de agendas como novo ciclo "
    "manual. O estudo das desconexões aponta quatro rupturas: ausência de validação obrigatória de "
    "dados, consulta fragmentada de agendas, comunicação não padronizada e remarcação tratada fora "
    "de um fluxo único. Elas ampliam tempo de espera, retrabalho, conflito de agenda e insatisfação.",

    "No TO-BE, a solicitação entra por formulário ou atendimento guiado com campos obrigatórios, "
    "formato validado e verificação de duplicidade. Um sistema integrado consulta a disponibilidade "
    "de todas as unidades conforme especialidade, profissional, prioridade e preferência. "
    "Encontrada a vaga, o horário fica reservado por prazo definido e um gateway baseado em eventos "
    "aguarda dois desfechos: o evento intermediário de mensagem, quando o paciente confirma, que "
    "aciona a sincronização das agendas; ou o evento intermediário de tempo, quando o prazo vence e "
    "a vaga volta imediatamente à oferta. Sem vaga, o sistema apresenta alternativas ou inclui o "
    "paciente em fila rastreável. Lembretes automáticos com opção de confirmar, cancelar ou "
    "remarcar liberam o horário para reaproveitamento. No dia, o check-in reutiliza o cadastro "
    "validado e um gateway paralelo garante que o encerramento alimente o painel de indicadores. "
    "Todos os caminhos terminam em evento de fim.",

    "As melhorias decorrem diretamente dos conceitos levantados. Padronizar entradas, critérios e "
    "mensagens reduz variação e dependência de conhecimento tácito. Sobre esse padrão torna-se "
    "possível eliminar desperdícios de espera, busca repetida, conferência manual, reentrada de "
    "dados e comunicação duplicada, que em serviços aparecem como fila e retrabalho, não como "
    "estoque. A automação executa validação, reserva, sincronização e comunicação com velocidade e "
    "rastreabilidade, mas é apoio e não fim: automatizar regra errada apenas acelera o erro, por "
    "isso a ordem é padronizar, corrigir a regra e só então automatizar, preservando canal humano "
    "para exceções e para o paciente com baixa autonomia digital.",

    "Os KPIs propostos monitoram o resultado: tempo médio de agendamento, da solicitação à "
    "confirmação; tempo de acesso, da solicitação à consulta; tempo de ciclo por instância; taxa de "
    "retrabalho, instâncias que retornam a etapa anterior sobre instâncias iniciadas; índice de "
    "remarcações; taxa de registros incorretos ou incompletos, cadastros reprovados sobre "
    "auditados; taxa de confirmação; taxa de não comparecimento; e ocupação efetiva da agenda. Cada "
    "indicador precisa de responsável, fonte, periodicidade e meta fixada após linha de base de 30 "
    "dias. Como metas iniciais sujeitas a validação, sugere-se reduzir 30% o tempo médio de "
    "agendamento, 25% o retrabalho, 20% as remarcações e 15% as faltas em 90 dias, mantendo "
    "registros incorretos abaixo de 2% e confirmação acima de 90%. A literatura sustenta o "
    "caminho: BPM simplifica, padroniza e automatiza processos clínicos quando há participação das "
    "equipes e suporte tecnológico, e antecedência elevada e histórico de faltas são determinantes "
    "de não comparecimento (DE RAMÓN FERNÁNDEZ; RUIZ FERNÁNDEZ; SABUCO GARCÍA, 2020; DANTAS et "
    "al., 2018).",

    "A implantação ocorre em cinco passos: validar o AS-IS com os envolvidos; medir a linha de "
    "base; configurar regras, prazos, integrações, permissões e trilha de auditoria; executar "
    "piloto em uma unidade; e expandir após corrigir falhas. O dono do processo acompanha "
    "semanalmente os KPIs e conduz ciclo mensal de melhoria. Como dados de saúde são sensíveis, o "
    "TO-BE aplica finalidade, necessidade, controle de acesso, registro de operações, segurança e "
    "retenção compatível com a LGPD. Assim, a proposta une eficiência, padronização e experiência "
    "do paciente sem transformar a automação em objetivo isolado.",
]
