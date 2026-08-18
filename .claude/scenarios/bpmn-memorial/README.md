# bpmn-memorial

Gerador do Memorial Analítico de BPM/BPMN 2.0 (Desafio Profissional GTI03).

O conteúdo do texto vive em `conteudo.py`, separado do código de formatação, para
que revisar o memorial não exija mexer em código de layout. Rodar o gerador
reproduz do zero as duas figuras BPMN, o `.docx` e o texto do campo de resposta.

## Uso

```bash
python3 make_figures.py            # gera as duas figuras em output/
python3 make_docx.py               # gera o .docx e o Texto_campo_resposta.txt
```

Saídas em `output/`:

| Arquivo | Descrição |
|---|---|
| `Figura1_AS-IS_corrigido.png` | Modelo BPMN do processo atual |
| `Figura2_TO-BE_corrigido.png` | Modelo BPMN do processo redesenhado |
| `Memorial_Analitico_BPM_Agendamento_Clinicas_corrigido.docx` | Memorial completo, com as figuras em páginas paisagem |
| `Texto_campo_resposta.txt` | Versão condensada para colar no AVA |

`make_docx.py` falha se o texto do campo de resposta ultrapassar o limite de
6.000 caracteres do formulário.

## O que foi corrigido nas figuras

As figuras anteriores tinham quatro defeitos de notação, todos reproduzíveis a
partir dos PNGs originais:

1. um fluxo de sequência com seta nas duas pontas, entre a atividade final e o
   evento de fim;
2. um fluxo saindo do meio de outro fluxo, em vez de sair do gateway;
3. uma atividade sem fluxo de saída e sem evento de fim (`Monitorar KPIs`);
4. a legenda coberta pelas caixas de destaque.

Além disso faltavam elementos que o enunciado pede explicitamente: eventos
intermediários e piscinas com fluxo de mensagem. Os modelos atuais têm piscina
nomeada para a rede de clínicas, piscina caixa-preta para o paciente, fluxos de
mensagem entre as duas, eventos intermediários de mensagem e de tempo, gateway
baseado em eventos, gateway paralelo e evento de fim em todos os caminhos.

## Páginas do livro da disciplina

`conteudo.PAGINAS` guarda as páginas citadas do livro de Gonçalves (2013). As
três que já constavam do memorial estão preenchidas. As demais estão em `None`
porque **não foi possível conferi-las**: o domínio da biblioteca virtual da
UNIASSELVI é bloqueado pelo proxy de rede. Com `None`, a citação sai sem página,
o que a NBR 10520 aceita para referência geral à obra. Depois de conferir cada
página no livro digital, preencha o dicionário e rode `make_docx.py` de novo.

## Estrutura

```
bpmn_draw.py     primitivas BPMN sobre Pillow (piscinas, raias, eventos, gateways, fluxos)
make_figures.py  layout das duas figuras
conteudo.py      texto do memorial, quadros, referências e texto do campo de resposta
make_docx.py     montagem do .docx
```
