<p align="center"><img src="assets/demo.gif" alt="ARA 1574 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1574 logo" width="120"></p>

# ARA 1574 — Planificador de Documentos de Inmigración

**Planificador carpeta-pasaporte para documentos de inmigración y residencia: listos, pendientes o faltantes — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1574/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1574 planifica documentos de inmigración y residencia (identidad, residencia, trabajo, familia, viaje), sigue el estado listo/pendiente/faltante y las copias archivadas, señala vacíos urgentes y arma una lista de preparación para las citas.

- Panel oscuro premium con panel héroe propio (Pestañas de la carpeta-pasaporte), registros clicables y barras de prioridad
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico generado por el propio código

## Interfaz

![ARA 1574](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1574 demo
./bin/ara1574 plan exemplo/documents.json
./bin/ara1574 grafico assets/grafico.svg
./bin/ara1574 serve   # http://127.0.0.1:15740
make check
```

## Demo determinista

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

## Ejemplo de entrada

Ver [`exemplo/`](exemplo/) — datos ficticios fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Cada ítem: `name`, `kind`, `level` (1–5), `status`, `evidence` (nº de evidencias/documentos archivados).

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1574","porta":15740}` |
| GET | `/api/demo` | deterministic demo |
| POST | `/api/plan` | analyze `{"items":[...]}` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Límites jurídicos honestos: este es un organizador local y guía en lenguaje sencillo, basado solo en los datos que aportas. NO es asesoramiento jurídico y no sustituye a un abogado, la defensoría pública ni organismos oficiales. Las leyes, plazos y procedimientos varían según el lugar y cambian con el tiempo: confirma siempre en fuentes oficiales y con profesionales cualificados antes de actuar.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
