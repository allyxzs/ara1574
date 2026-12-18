<p align="center"><img src="assets/demo.gif" alt="ARA 1574 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1574 logo" width="120"></p>

# ARA 1574 — Planejador de Documentos de Imigração

**Planejador pasta-passaporte para documentos de imigração e residência: prontos, pendentes ou faltantes — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1574/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1574 planeja documentos de imigração e residência (identidade, residência, trabalho, família, viagem), acompanha status pronto/pendente/faltante e cópias arquivadas, sinaliza lacunas urgentes e monta uma lista de preparação para os atendimentos.

- Dashboard escuro premium com painel-herói próprio (Abas da pasta-passaporte), registros clicáveis e barras de prioridade
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico gerado pelo próprio código

## Interface

![ARA 1574](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1574 demo
./bin/ara1574 plan exemplo/documents.json
./bin/ara1574 grafico assets/grafico.svg
./bin/ara1574 serve   # http://127.0.0.1:15740
make check
```

## Demo determinística

```text
ARA 1574 — Immigration Document Planner (demo, 2026-12-18)
- Passport valid 2 years · identity · level 5/5 · ready · evidence 2
- Residence permit renewal form · residence · level 5/5 · pending · evidence 1
- Birth certificate translation · family · level 4/5 · missing · evidence 0
- Work contract copy · work · level 4/5 · ready · evidence 3
- Proof of address · residence · level 3/5 · ready · evidence 2
- Travel insurance policy · travel · level 2/5 · missing · evidence 0
6 records · readiness 58% · urgent open 2 · avg level 3.83
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios fixos (data de referência 2026-12-18), totalmente offline. Cada item: `name`, `kind`, `level` (1–5), `status`, `evidence` (nº de evidências/documentos arquivados).

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1574","porta":15740}` |
| GET | `/api/demo` | deterministic demo |
| POST | `/api/plan` | analyze `{"items":[...]}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

Limites jurídicos honestos: este é um organizador local e guia em linguagem simples, baseado apenas nos dados que você fornece. NÃO é aconselhamento jurídico e não substitui advogado, Defensoria Pública nem órgãos oficiais. Leis, prazos e procedimentos variam por lugar e mudam com o tempo — confirme sempre em fontes oficiais e com profissionais qualificados antes de agir.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
