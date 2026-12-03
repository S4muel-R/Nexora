# Registro de ejecución de pruebas — Nexora

| Campo | Valor |
|---|---|
| Norma | ISO/IEC/IEEE 29119-3, "Test Execution Log" |
| Versión | 1.3 |
| Fecha | 2026-12-03 |
| Casos | [Especificación de casos](Especificacion-de-casos.md) |

Cada ejecución registra cuándo, dónde y sobre qué versión se probó, el resultado y la evidencia (anexo del avance 1,
sección 7: comando reproducible, versión del código, ambiente y resultado real). Las fallas del **producto** se
registran como incidentes; las fallas del **script de prueba** se corrigen en el script y se anotan aquí (no son
defectos del producto).

## 1. Ejecuciones

| ID | Fecha | Tipo | Ambiente | Versión (commit) | Ejecutadas | Aprobadas | Fallidas | Resultado / hallazgo | Evidencia |
|---|---|---|---|---|---|---|---|---|---|
| EJ-01 | 2026-11-04 | API e integración (pytest) | Local, Windows, Python 3.13, SQLite | `33870ec` | 54 | 53 | 1 | **Falla de producto**: CP-A16 (HU07-E1), el estudiante queda inactivo → **INC-001** (ADLCDS-103) | `evidencias/EV_pytest_ejecucion-1_20261104.txt` |
| EJ-02 | 2026-11-04 | Reprueba INC-001 + regresión (pytest) | Local, SQLite | `356df07` | 56 | 56 | 0 | INC-001 corregido; cobertura 96 % | `evidencias/EV_pytest_reprueba-INC-001_20261104.txt` |
| EJ-03 | 2026-11-04 | Regresión (pytest) tras datos ficticios | Local, SQLite | rama `feature/ADLCDS-26-datos-ficticios` | 57 | 57 | 0 | Sin hallazgos | Salida de consola (no archivada) |
| EJ-04 | 2026-11-04 | Unitarias de interfaz (Vitest) | Local, Node 22, jsdom | rama `feature/ADLCDS-33-frontend-incremento` | 12 | 8 | 4 | **Falla del script de prueba**: faltaba limpiar el DOM entre pruebas (`cleanup`); se corrigió `src/test/setup.ts` | — |
| EJ-05 | 2026-11-04 | Unitarias de interfaz (Vitest) | Local, Node 22, jsdom | `45664d9` | 12 | 12 | 0 | Sin hallazgos | `frontend/reports/junit.xml` |
| EJ-06 | 2026-11-04 | Exploratoria EXP-01 (ver abajo) | Local, Chrome 1024 px y 375 px | `45664d9` | — | — | — | **Falla de producto**: mensaje técnico con fecha vacía → **INC-002** (ADLCDS-104) | `evidencias/EV_INC-002_falla_20261104.jpg` |
| EJ-07 | 2026-11-04 | Reprueba INC-002 + regresión (pytest) | Local, SQLite | `5418908` | 60 | 60 | 0 | INC-002 corregido en la API | Salida de consola; ver EJ-08 |
| EJ-08 | 2026-11-04 | Reprueba INC-002 en la interfaz (manual) | Local, Chrome 1024 px | `5418908` | 1 | 1 | 0 | El campo muestra "Ingrese una fecha de nacimiento válida." | `evidencias/EV_INC-002_reprueba_20261104.jpg` |
| EJ-09 | 2026-11-04 | Sistema (Playwright) | Local, Chromium 1280 × 800 y Pixel 7 | rama `test/ADLCDS-41-playwright` | 30 | 28 | 2 | **Falla del script de prueba**: selector ambiguo en CP-S07 (el nombre aparecía en la alerta y en la tabla); se corrigió el selector | — |
| EJ-10 | 2026-11-04 | Sistema (Playwright) | Local, Chromium 1280 × 800 y Pixel 7 | `2ee5e0a` | 30 | 30 | 0 | Sin hallazgos; incluye la reprueba de INC-002 (CP-S13). Las capturas quedaron con fecha UTC (`_20261105`): falla del script corregida en EJ-14 | `evidencias/EV_playwright_ejecucion-1_20261104.txt` · capturas en el historial de git (`2ee5e0a`) |
| EJ-11 | 2026-11-05 | Regresión completa en CI: análisis estático, pytest con **PostgreSQL 16**, Vitest, compilación y Playwright | GitHub Actions, Ubuntu, Python 3.12, Node 22 | PR #1 – #10 (sección 2) | 10 ejecuciones | 8 | 2 | PR #4: **INC-001** reproducido en PostgreSQL (esperado: la corrección está en #5). PR #10: CP-S11 falla → **INC-004**. PR #9 en verde, pero CP-S11 falló una vez y pasó al reintentar (INC-004 oculto) | Sección 2 · `evidencias/EV_INC-001_falla-CI_20261105.txt` · `evidencias/EV_INC-004_falla-CI_*` · `evidencias/ci/` |
| EJ-12 | Pendiente | Aceptación manual por Wilberth | Local o Docker | Versión integrada en `main` | — | — | — | Ejecutar CP-S01 – CP-S21 a mano y tomar capturas | — |
| EJ-13 | 2026-11-05 | Reproducción y reprueba de INC-004 (Vitest) | Local, Node 22, jsdom | `a487970` → `7a36635` | 13 | 12 → 13 | 1 → 0 | CP-U05 falla sin la corrección y pasa con ella | `evidencias/EV_INC-004_falla_20261105.txt` · `EV_INC-004_reprueba_20261105.txt` |
| EJ-14 | 2026-11-05 | Sistema (Playwright), con accesibilidad (CP-S16, CP-S17) y reprueba de INC-004 (CP-S18) | Local, Chromium 1280 × 800 y Pixel 7, axe-core 4.10 | `265b6cd` | 36 | 36 | 0 | 0 violaciones WCAG detectables en 6 estados de pantalla × 2 dispositivos. CP-S18 contra la versión sin corregir: falla (esperado). **Falla del script**: capturas con fecha UTC → fecha local | `evidencias/EV_playwright_ejecucion-2_20261105.txt` · `evidencias/accesibilidad/*.json` · `EV_INC-004_falla-local-sin-correccion_20261105.png` |
| EJ-15 | 2026-11-05 | Revisión de seguridad: dependencias, secretos y código contra el avance 1 | Local; npm 10, pip-audit 2.9.0 | `a487970` – `265b6cd` | 4 | 3 | 1 | `npm audit`: 2 críticos y 11 moderados en desarrollo → **INC-005**. `pip-audit`: 0. Secretos: 7 coincidencias, todas valores de prueba. Revisión de sesión: token en `localStorage` → **INC-006** | `evidencias/seguridad/` · [Revisión de seguridad](Revision-seguridad.md) |
| EJ-16 | 2026-11-05 | Configuración de despliegue (`check --deploy`) y regresión pytest | Local, SQLite | `a487970` → `e867548` | 62 | 62 | 0 | Antes: 4 advertencias → **INC-003**. Después: solo W021 (aceptada) | `evidencias/seguridad/EV_INC-003_check-deploy_20261105.txt` |
| EJ-17 | 2026-11-05 | Regresión completa en CI (PR #11, ejecución 1) | GitHub Actions, PostgreSQL 16 | `265b6cd` | 111 | 111 | 0 | En verde, pero CP-S10 falló una vez en teléfono y pasó al reintentar → **INC-007** | [Ejecución 42147274526](https://github.com/S4muel-R/Nexora/actions/runs/42147274526) · `evidencias/EV_INC-007_falla-CI_*` |
| EJ-18 | 2026-11-05 | Reproducción, corrección y regresión completa tras INC-007 | Local, SQLite, Chromium | `265b6cd` → `9599320` | 116 + 40 | 116 + 40 | 0 | CP-A27, CP-U06 (INC-007) y CP-S19 fallan sin la corrección y pasan con ella. pytest 63/63 (94 %), Vitest 15/15, Playwright 38/38. Estabilidad: CP-S10, CP-S11, CP-S18 y CP-S19 × 5 sin reintentos, 40/40 | `evidencias/EV_INC-007_falla-local_*` · `EV_pytest_ejecucion-4_20261105.txt` · `EV_vitest_ejecucion-2_20261105.txt` · `EV_playwright_ejecucion-3_20261105.txt` · `EV_playwright_estabilidad_20261105.txt` |
| EJ-19 | 2026-11-05 | Regresión completa en CI (PR #11, ejecución 2) | GitHub Actions, PostgreSQL 16 | `9599320` | 116 | 116 | 0 | Sin fallas ni pruebas intermitentes | [Ejecución 42148745101](https://github.com/S4muel-R/Nexora/actions/runs/42148745101) |
| EJ-20 | 2026-11-05 | Regresión completa en CI (PR #11, ejecución 3), primera con `failOnFlakyTests` | GitHub Actions, PostgreSQL 16 | `b403436` | 116 | 115 | 1 | CP-S09 falló en teléfono y pasó al reintentar; ahora eso hace fallar el CI → **INC-008** | [Ejecución 42148970848](https://github.com/S4muel-R/Nexora/actions/runs/42148970848) · `evidencias/ci/` |
| EJ-21 | 2026-11-05 | Robustez: suite de sistema contra la API con latencia aleatoria de 0 a 700 ms por petición, sin reintentos, 2 repeticiones | Local, Chromium; ajustes temporales con un middleware de latencia (no versionados) | `b403436` + INC-008 | 80 | 75 | 5 | CP-S11 falla 4 de 4 → **INC-004 reabierto** (se podía guardar antes de cargar los niveles). CP-S16 en teléfono queda con la sesión anterior → **INC-009** | `evidencias/EV_playwright_latencia-1_20261105.txt` · `EV_INC-008_falla-local_*` · `EV_INC-009_falla-local_*` |
| EJ-22 | 2026-11-05 | Corrección de INC-004, INC-008 e INC-009 y regresión completa | Local, SQLite, Chromium | `f15dec5` | 121 + 84 | 121 + 84 | 0 | CP-U07, CP-S20 y CP-S21 fallan sin la corrección y pasan con ella. pytest 63/63 (94 %), Vitest 16/16, Playwright 42/42 sin reintentos; con latencia 84/84 sin reintentos | `EV_pytest_ejecucion-5_20261105.txt` · `EV_vitest_ejecucion-3_20261105.txt` · `EV_playwright_ejecucion-4_20261105.txt` · `EV_playwright_latencia-2_20261105.txt` |
| EJ-23 | 2026-11-05 | Regresión completa en CI (PR #11, ejecución 4), con `failOnFlakyTests` | GitHub Actions, PostgreSQL 16 | `f15dec5` | 121 | 121 | 0 | En verde sin pruebas intermitentes | [Ejecución 42152244891](https://github.com/S4muel-R/Nexora/actions/runs/42152244891) |
| EJ-24 | 2026-11-05 | Corrección de INC-006 (sesión en cookie HttpOnly con CSRF), A11Y-01/02 y pruebas de formularios; regresión en desarrollo, sobre la versión compilada y con latencia | Local, SQLite, Chromium; `vite preview`; `NEXORA_LATENCIA_MAX_MS=700` | `61c4593` | 139 + 42 + 84 | 139 + 42 + 84 | 0 | Primera versión con latencia: 3 fallas en 80 (el cierre pendiente borraba la cookie de la sesión nueva), corregido antes del commit. CP-S21 falla sin la marca de cierre pendiente. Final: pytest 69/69 (95 %), Vitest 28/28 (91,6 % de líneas), Playwright 42/42, compilada 42/42, latencia 84/84 | `EV_pytest_ejecucion-6_20261105.txt` · `EV_vitest_ejecucion-4_20261105.txt` · `EV_playwright_ejecucion-5_20261105.txt` · `EV_playwright_compilada_20261105.txt` · `EV_playwright_latencia-3_INC-006-falla_20261105.txt` · `EV_playwright_latencia-4_20261105.txt` · `EV_INC-009_falla-cookie-sin-cierre-pendiente_*` |
| EJ-25 | 2026-11-05 | Regresión completa en CI con auditoría de dependencias y recorridos sobre la versión compilada | GitHub Actions, PostgreSQL 16 | `61c4593` | 139 + 21 | 139 + 21 | 0 | `pip-audit`: 0; `npm audit --omit=dev`: 0 altos; pytest 69/69, Vitest 28/28, Playwright 42/42 y 21/21 sobre la versión compilada, sin intermitentes | [Ejecución 42159260303](https://github.com/S4muel-R/Nexora/actions/runs/42159260303) · `evidencias/ci/EV_EJ-25_PR11-verde-auditoria-compilada_20261105.png` |
| EJ-26 | 2026-11-18 | Tercer incremento (HU05-E5, HU08 – HU12): pytest, Vitest y Playwright en desarrollo, sobre la versión compilada y con latencia | Local, Windows, Python 3.13, SQLite, Chromium; `vite preview`; `NEXORA_LATENCIA_MAX_MS=700` | `0766d60`, `67f59b4` | 110 + 47 + 64 + 32 + 64 | 110 + 47 + 64 + 31 + 58 | 3 de producto (4 sin ejecutar por el modo en serie) | **Fallas de producto**: CP-S25 sobre la versión compilada → **INC-010**; CP-S29 con latencia en computadora y teléfono → **INC-011** (la asistencia se guardó con fecha 2026-11-18 en lugar de 2026-11-02). **Fallas del script** en la primera corrida en desarrollo (56/64): texto oculto en teléfono (CP-S23), selector ambiguo "Listado" (CP-S25, CP-S28), celdas sin rol en el modo tarjeta (CP-S27) y un grupo asumido como único (CP-S29); se corrigieron los selectores y CP-S25 deja al docente solo en 4-A | Salida de consola; `evidencias/EV_INC-010-011_falla_20261118.txt` reproduce ambas fallas con Vitest |
| EJ-27 | 2026-11-18 | Corrección de INC-010, INC-011 e INC-012 y regresión completa | Local, igual que EJ-26 | `a5fe124` → `be47f1c` | 111 + 50 + 68 + 68 + 68 | 111 + 50 + 68 + 68 + 68 | 0 en la ejecución final | Con `a5fe124`, la suite con latencia falló 2 de 64: CP-S10 en teléfono → **INC-012** (la respuesta tardía del cierre borraba la sesión siguiente) y CP-S26 en computadora (no reproducida en 33 ejecuciones más; ver Informes de incidente). CP-U12, CP-U13, CP-U15, CP-A50 y CP-S33 fallan sin su corrección y pasan con ella; CP-S34 no discrimina. Ejecución final sobre `be47f1c`: pytest 111/111 (1015/1068 (95 %)), Vitest 50/50 (627/717 (87,44 %)), Playwright 68/68 en desarrollo con `CI=1`, 68/68 compilada y 68/68 con latencia, sin reintentos. Una corrida anterior con latencia no se cuenta: un `git stash` usado para la evidencia de falla cambió el código durante la ejecución (falla del procedimiento) | `EV_pytest_ejecucion-7_20261118.txt` · `EV_vitest_ejecucion-4_20261118.txt` · `EV_INC-010-011_reprueba_20261118.txt` · `EV_INC-012_*_20261118.txt` · `EV_playwright_latencia-3_20261118.txt` · `EV_playwright_compilada-2_20261118.txt` · `EV_playwright_ejecucion-5_20261118.txt` · capturas `e2e/EV_CP-S*_20261118.png` · informes `accesibilidad/axe_*` |
| EJ-28 | 2026-11-18 | Regresión completa en CI del PR #12 | GitHub Actions, PostgreSQL 16 | `be47f1c` | 161 + 68 + 34 | 161 + 68 + 34 | 0 | En verde: pytest 111/111 con PostgreSQL, Vitest 50/50, Playwright 68/68 y 34/34 sobre la versión compilada, sin intermitentes (`failOnFlakyTests`) | [Ejecución 44441650355](https://github.com/S4muel-R/Nexora/actions/runs/44441650355) |
| EJ-29 | 2026-12-03 | CI del PR #12 tras incorporar `main` (`git merge -s ours`, contenido sin cambios) | GitHub Actions, PostgreSQL 16 (API) · SQLite (sistema) | `ba350ad` | 161 + 68 + 34 (×2) | 1.ª: todas · 2.ª: 161 + 67 + 34 | 0 · 1 intermitente | Dos ejecuciones del mismo commit: [47007555086](https://github.com/S4muel-R/Nexora/actions/runs/47007555086) en verde y [47007555270](https://github.com/S4muel-R/Nexora/actions/runs/47007555270) en rojo: CP-S26 en teléfono falló y pasó al reintentar (`failOnFlakyTests`); el registro del servidor muestra «database is locked» en el traslado → **INC-013**. El PR se integró con esa ejecución en rojo | [Ejecución 47007555270](https://github.com/S4muel-R/Nexora/actions/runs/47007555270) |
| EJ-30 | 2026-12-03 | CI de `main` tras integrar el PR #12 | GitHub Actions, igual que EJ-29 | `34772bf` | 161 + 68 + 34 | 161 + 67 + 34 | 1 intermitente | Misma falla de CP-S26 en teléfono y el mismo error del servidor (INC-013); `main` queda en rojo. Localmente sobre `34772bf`: pytest 111/111, ruff y `makemigrations --check` sin hallazgos, Vitest 50/50, `vite build` correcto | [Ejecución 47224095320](https://github.com/S4muel-R/Nexora/actions/runs/47224095320) · `evidencias/EV_INC-013_ci-main_20261203.txt` |
| EJ-31 | 2026-12-03 | Corrección de INC-013 y regresión | Local, Windows 11, Python 3.13, SQLite 3.50.4, Chromium (Playwright 1.64.1), `CI=1` | rama `fix/ADLCDS-127-sqlite-bloqueo` | 114 + 68 | 114 + 68 | 0 | pytest 114/114 (cobertura 95 %) y ruff sin hallazgos; CP-A51 discrimina: el control con transacciones diferidas reproduce el bloqueo y sin la corrección la prueba de la configuración falla. Playwright 68/68 con `CI=1`, sin reintentos ni «database is locked» en el registro del servidor. Estrés del traslado: 47 de 200 con error sobre `main`, 0 de 200 y 0 de 500 con la corrección | `evidencias/EV_INC-013_estres_20261203.txt` · `EV_INC-013_reprueba_20261203.txt` · `EV_INC-013_reprueba-e2e_20261203.txt` |

## 2. Detalle de EJ-11, EJ-17 – EJ-20, EJ-23, EJ-25, EJ-28 – EJ-30 (GitHub Actions)

Cada PR ejecuta el flujo `.github/workflows/ci.yml` (desde `f4e6a01` también en los PR encadenados). Los artefactos
`reportes-backend` (cobertura y JUnit), `reportes-frontend` y `evidencias-e2e` (informe HTML de Playwright y capturas)
quedan en cada ejecución.

| PR | Rama | Commit | Ejecución | Backend (pytest, PostgreSQL) | Frontend (Vitest) | Sistema (Playwright) | Resultado |
|---|---|---|---|---|---|---|---|
| [#1](https://github.com/S4muel-R/Nexora/pull/1) | `feature/ADLCDS-9-estructura-base` | `f4e6a01` | [42144499910](https://github.com/S4muel-R/Nexora/actions/runs/42144499910) | 3/3 · 92 % | 6/6 | — | Verde |
| [#2](https://github.com/S4muel-R/Nexora/pull/2) | `docs/ADLCDS-14-requisitos` | `2812d03` | [42144505060](https://github.com/S4muel-R/Nexora/actions/runs/42144505060) | 3/3 | 6/6 | — | Verde |
| [#3](https://github.com/S4muel-R/Nexora/pull/3) | `feature/ADLCDS-18-arquitectura-api` | `d5d1529` | [42144508641](https://github.com/S4muel-R/Nexora/actions/runs/42144508641) | 3/3 | 6/6 | — | Verde |
| [#4](https://github.com/S4muel-R/Nexora/pull/4) | `feature/ADLCDS-28-backend-incremento` | `85f3bb8` | [42144515765](https://github.com/S4muel-R/Nexora/actions/runs/42144515765) | **53/54** (INC-001) | 6/6 | — | **Rojo** (esperado) |
| [#5](https://github.com/S4muel-R/Nexora/pull/5) | `fix/ADLCDS-103-estudiante-inactivo` | `2250ae2` | [42144520512](https://github.com/S4muel-R/Nexora/actions/runs/42144520512) | 56/56 · 96 % | 6/6 | — | Verde |
| [#6](https://github.com/S4muel-R/Nexora/pull/6) | `feature/ADLCDS-26-datos-ficticios` | `81248e8` | [42144523534](https://github.com/S4muel-R/Nexora/actions/runs/42144523534) | 57/57 | 6/6 | — | Verde |
| [#7](https://github.com/S4muel-R/Nexora/pull/7) | `feature/ADLCDS-33-frontend-incremento` | `11a1ea5` | [42144528739](https://github.com/S4muel-R/Nexora/actions/runs/42144528739) | 57/57 | 12/12 | — | Verde |
| [#8](https://github.com/S4muel-R/Nexora/pull/8) | `fix/ADLCDS-104-mensaje-fecha` | `db66013` | [42144534570](https://github.com/S4muel-R/Nexora/actions/runs/42144534570) | 60/60 · 96 % | 12/12 | — | Verde |
| [#9](https://github.com/S4muel-R/Nexora/pull/9) | `test/ADLCDS-41-playwright` | `218bbd4` | [42144538741](https://github.com/S4muel-R/Nexora/actions/runs/42144538741) | 60/60 | 12/12 | 29 + **1 intermitente** (CP-S11) | Verde (INC-004 oculto) |
| [#10](https://github.com/S4muel-R/Nexora/pull/10) | `docs/ADLCDS-24-documentacion-pruebas` | `a487970` | [42144543564](https://github.com/S4muel-R/Nexora/actions/runs/42144543564) | 60/60 | 12/12 | 28 + 1 intermitente + **1 fallida** (CP-S11) | **Rojo** (INC-004) |
| [#11](https://github.com/S4muel-R/Nexora/pull/11) | `test/ADLCDS-92-accesibilidad-seguridad` | `265b6cd` | [42147274526](https://github.com/S4muel-R/Nexora/actions/runs/42147274526) | 62/62 · 94 % | 13/13 | 35 + **1 intermitente** (CP-S10) | Verde (INC-007 oculto) |
| #11 | ídem | `9599320` | [42148745101](https://github.com/S4muel-R/Nexora/actions/runs/42148745101) | 63/63 · 94 % | 15/15 | 38/38 | Verde |
| #11 | ídem | `b403436` | [42148970848](https://github.com/S4muel-R/Nexora/actions/runs/42148970848) | 63/63 | 15/15 | 37 + **1 intermitente** (CP-S09) → falla por `failOnFlakyTests` | **Rojo** (INC-008) |
| #11 | ídem | `f15dec5` | [42152244891](https://github.com/S4muel-R/Nexora/actions/runs/42152244891) | 63/63 · 94 % | 16/16 | 42/42, sin intermitentes | Verde |
| #11 | ídem | `ff429da`, `ae91c0d` (documentación) | [42153460203](https://github.com/S4muel-R/Nexora/actions/runs/42153460203) · [42153547160](https://github.com/S4muel-R/Nexora/actions/runs/42153547160) | 63/63 | 16/16 | 42/42 | Verde |
| #11 | ídem | `61c4593` | [42159260303](https://github.com/S4muel-R/Nexora/actions/runs/42159260303) | 69/69 · 95 % · `pip-audit` 0 | 28/28 · `npm audit` 0 altos | 42/42 + 21/21 compilada | Verde |
| [#12](https://github.com/S4muel-R/Nexora/pull/12) | `feature/ADLCDS-112-docentes-grupos-asistencia-reportes` | `be47f1c` | [44441650355](https://github.com/S4muel-R/Nexora/actions/runs/44441650355) | 111/111 · `pip-audit` 0 | 50/50 · `npm audit` 0 altos | 68/68 + 34/34 compilada | Verde |
| #12 | ídem | `ba350ad` (incorpora `main`) | [47007555086](https://github.com/S4muel-R/Nexora/actions/runs/47007555086) · [47007555270](https://github.com/S4muel-R/Nexora/actions/runs/47007555270) | 111/111 | 50/50 | 68/68 · 67 + **1 intermitente** (CP-S26) | Verde · **Rojo** (INC-013) |
| `main` | — | `34772bf` (integración del PR #12) | [47224095320](https://github.com/S4muel-R/Nexora/actions/runs/47224095320) | 111/111 | 50/50 | 67 + **1 intermitente** (CP-S26) | **Rojo** (INC-013) |

Las diferencias de SQLite a PostgreSQL que preocupaban en el plan (unicidad sin distinguir mayúsculas, restricciones)
no produjeron fallas: las mismas pruebas pasan en ambos motores.

## 3. Sesión exploratoria EXP-01

| Campo | Valor |
|---|---|
| Charter | Explorar el formulario y la lista de estudiantes con datos vacíos, duplicados e inválidos, en computadora y teléfono, para descubrir mensajes confusos o datos que se guarden mal |
| Duración | 15 minutos |
| Responsable | Samuel |
| Datos | Escuela Los Robles (`seed_demo`), cuenta `admin@robles.test` |
| Observaciones | 1) Guardar el formulario vacío muestra un mensaje técnico de formato en la fecha → INC-002. 2) Identificación duplicada muestra el mensaje correcto (HU07-E4). 3) En 375 px la tabla se convierte en tarjetas y no hay desplazamiento horizontal (`scrollWidth = clientWidth = 375`), cumple RNF03. |
| Ideas para siguientes sesiones | Mensajes de "Este campo no puede estar en blanco." de nombre y apellidos (claros pero genéricos); visibilidad de la alerta cuando el formulario es largo en teléfono |

## 4. Resumen

| Ejecución final por nivel | Ejecutadas | Aprobadas | % |
|---|---|---|---|
| API e integración (EJ-31) | 114 | 114 | 100 % |
| Unitarias de interfaz (EJ-30, sin cambios en EJ-31) | 50 | 50 | 100 % |
| Sistema, incluida accesibilidad (EJ-31, `CI=1`) | 68 | 68 | 100 % |
| **Total automatizadas** | **232** | **232** | **100 %** |
| Sistema sobre la versión compilada (EJ-27) | 68 | 68 | 100 % |
| Robustez con latencia (EJ-27) | 68 | 68 | 100 % |
| Revisiones de seguridad (CP-SEG01 – CP-SEG04) | 4 | 4 | 100 % (CP-SEG04 tras INC-006) |
