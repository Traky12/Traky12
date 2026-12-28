#  CASTÚO-SYSTEM™

<p align="center">
  <img src="assets/brand/profile-header.svg" alt="Ingeniería de sistemas basada en evidencia: trazabilidad, funcionamiento offline-first y aseguramiento" width="100%" />
</p>

<!-- CASTUO:BRAND:START -->
<p align="center">
  <img src="https://raw.githubusercontent.com/Traky12/Traky12/main/assets/brand/castuo-system-header.png" alt="Imagen de marca CASTÚO-SYSTEM" width="100%" />
</p>
<!-- CASTUO:BRAND:END -->

<p align="center">
  <strong>Arquitecto de sistemas · Ingeniero de evidencia · Verificación y gobernanza documental</strong><br />
  Fundador y arquitecto principal de CASTÚO-SYSTEM™
</p>

<p align="center">
  Diseño sistemas capaces de operar sin conexión que preservan la procedencia de los datos, las comprobaciones de integridad y límites explícitos para las decisiones asistidas por IA.
</p>

<p align="center">
  <strong>Ningún claim sin procedencia. Ningún claim externo sin evidencia reproducible.</strong>
</p>

<p align="center">
  <a href="https://traky12.github.io/castuo-e3-001/">Probar la demo <em>(ejemplos sintéticos v0.1.1)</em></a> ·
  <a href="https://github.com/Traky12/castuo-e3-001">Código de e3bundle</a> ·
  <a href="https://github.com/Traky12/castuo-e3-001/labels/good%20first%20issue">Contribuir</a> ·
  <a href="https://discord.gg/tgxmnmPPD">Comunidad</a>
</p>

---

## Qué construyo · consulta el trabajo

| Enfoque | Herramientas del artefacto enlazado | Por dónde empezar |
|---|---|---|
| Verificación portable de evidencia | Python · SHA-256 · Ed25519 · JSON | [Alfa de e3bundle y sus límites](https://github.com/Traky12/castuo-e3-001) |
| Límites de decisión comprensibles | HTML · SVG · casos JSON sintéticos | [Explorador gobernado local](demos/governed-explorer/README.md) |
| Documentación técnica revisable | Markdown · YAML · procedencia y criterios de aceptación | [Dossieres públicos de evidencia](evidence-center/README.md) |

**Foco actual:** facilitar la reproducción de verificaciones, explicar los fallos y la abstención y mejorar las vías de contribución en inglés y español. Los artefactos enlazados muestran el alcance de este trabajo; no acreditan validación independiente ni preparación para producción.

## Prototipo de código abierto destacado · e3bundle

**[e3bundle](https://github.com/Traky12/castuo-e3-001)** es una herramienta CLI de Python con licencia MIT para crear, firmar y verificar paquetes de evidencia portables sin conexión.

- Registra hashes de archivos en un manifiesto SHA-256 y detecta archivos modificados, ausentes o no declarados.
- Verifica firmas Ed25519 frente a claves públicas de confianza configuradas explícitamente.
- Emite resultados delimitados y legibles por máquina para automatización y revisión.

> **Límite de la demostración:** Estos ejemplos son sintéticos y verificables localmente. Solo demuestran la integridad del paquete y las comprobaciones de la política de firmas. No validan datos de campo, rendimiento operativo ni preparación para producción.

### Prueba el recorrido de verificación

El repositorio incluye dos paquetes de ejemplo sintéticos y firmados: [válido](https://github.com/Traky12/castuo-e3-001/tree/main/examples/bundles/valid) y [alterado](https://github.com/Traky12/castuo-e3-001/tree/main/examples/bundles/tampered). El ejemplo alterado cambia un valor de `data/readings.csv`.

> **Aviso de seguridad · 28/12/2026.** La alfa publicada `v0.1.3` precede a la corrección de alias Base64 no canónicos en los campos de clave pública y firma Ed25519. Una codificación alternativa podía hacer que la misma clave contase más de una vez para alcanzar un umbral de multifirma y producir un resultado `VERIFIED` incorrecto. No uses la CLI, la GitHub Action ni la imagen de contenedor `v0.1.3` para decisiones de umbral. La corrección está en `main`; `0.1.4` sigue siendo una candidata no publicada. El HEAD actual de `main` (`21c0a9faa49c60b3854bc99627b309e477e4fad9`) no devuelve entradas de estado CI ni ejecuciones de workflow en la consulta del repositorio; por tanto, no se recomienda fijar un build de código fuente todavía. Consulta el [aviso de seguridad en CHANGELOG.md](https://github.com/Traky12/castuo-e3-001/blob/main/CHANGELOG.md#security-advisory-affects-013).

La demo del navegador utiliza ejemplos sintéticos `v0.1.1`: permite revisar la interfaz, pero no verifica la corrección de alias Base64.

Para reproducir los casos de manipulación de archivos, consulta el [tutorial en español](https://github.com/Traky12/castuo-e3-001/blob/main/docs/tutorial-dataset-tampering.es.md) o la [versión en inglés](https://github.com/Traky12/castuo-e3-001/blob/main/docs/tutorial-dataset-tampering.md). Son recorridos con datos sintéticos; no prueban la defensa frente a alias Base64 ni constituyen validación externa de campo.

## Estado público actual

La herramienta pública sigue siendo una **versión alfa**, no un lanzamiento autorizado para producción.

- Reproducción independiente de E3-001: `PENDIENTE` (`PENDING`).
- Las puertas de publicación y despliegue siguen abiertas.
- `CONSOLIDATION-1.0 = BLOCKED`.

`Traky12` es el read-model público, no la autoridad técnica. `Castuo-system` es la autoridad privada canónica para el estado técnico y la promoción. `castuo-evolution` es un espacio de trabajo no canónico.

Consulta la [evidencia fechada, los bloqueos y el historial de workflows](docs/PROFILE-STATUS-DETAIL.es.md). La capacidad actual no debe confundirse con la madurez: `DOCUMENTED ≠ IMPLEMENTED ≠ TESTED ≠ VALIDATED ≠ OPERATIONAL`.

## Sistemas gobernados · cómo se mueve la evidencia

<p align="center">
  <a href="https://www.linkedin.com/in/cast%C3%BAo-system-00b8493b8/"><img src="assets/diagrams/castuo-governed-orchestration.es.svg" alt="Flujo gobernado conceptual: las fuentes pasan controles de identidad, procedencia, integridad, permisos y calidad; las salidas simuladas se abstienen o se convierten en evidencia sintética enlazada con SHA-256. Sin datos en vivo ni claim de producción." width="100%" /></a>
</p>
<p align="center">
  <a href="https://github.com/Traky12">GitHub · @Traky12</a> ·
  <a href="https://www.linkedin.com/in/cast%C3%BAo-system-00b8493b8/">LinkedIn · CASTÚO-SYSTEM</a>
</p>


**Explora el dato:** [explorador interactivo local](demos/governed-explorer/README.md): seis casos sintéticos, controles paso a paso, motivos de abstención y exportación JSON. Descarga el HTML y ábrelo en el navegador; GitHub muestra su código, no lo ejecuta. El explorador interactivo está disponible solo en español.

<p align="center"><a href="assets/diagrams/castuo-governed-orchestration.es.svg">Diagrama estático (SVG)</a> · <a href="assets/diagrams/castuo-governed-orchestration.es.preview.mp4">Vídeo MP4 (reproducción con controles)</a></p>

Es una **simulación conceptual**: las fuentes, los umbrales y la temporización de la cola son ilustrativos, no mediciones ni integraciones en vivo. No representa validación de campo, acción autónoma ni preparación para producción. Consulta el [alcance y las preguntas de evidencia](docs/GOVERNED-ORCHESTRATION.md).

Trabajo seleccionado: [castuo-evidence](https://github.com/Traky12/castuo-evidence) · [castuo-agro-edge](https://github.com/Traky12/castuo-agro-edge) (experimentos edge/IoT; no se declara validación de campo) · [castuo-offline-field-operations](https://github.com/Traky12/castuo-offline-field-operations) (experimentos de flujo offline; no se declara validación de campo; la insignia del README indica AGPL-3.0 mientras que el fichero raíz `LICENSE` contiene Apache-2.0: discrepancia pendiente de reconciliación) · [castuo-geo-lab-](https://github.com/Traky12/castuo-geo-lab-) (laboratorio público de geoinformática agrícola y observación terrestre; sin producción ni integraciones autorizadas; no se verificó un fichero raíz `LICENSE`) · Cast-o (repositorio privado) (herramientas de assurance; el benchmarking no está demostrado y la licencia sigue bajo revisión de propiedad intelectual).

## No se declara

Un resultado `VERIFIED` significa que los archivos declarados coinciden con el manifiesto y se satisface la política de firmas configurada. No demuestra que el contenido sea verdadero ni establece de forma independiente la identidad real del firmante.

No se declaran como alcanzadas la reproducción independiente, la validación de campo o producción, la certificación, la conformidad regulatoria, los clientes de pago, los ingresos recurrentes ni la autonomía de IA en producción. Capacidad no equivale a madurez: `DOCUMENTED ≠ IMPLEMENTED ≠ TESTED ≠ VALIDATED ≠ OPERATIONAL`.

## Contribuir

Empieza con una contribución acotada y reproducible:

| Tu interés | Primer paso útil |
|---|---|
| Documentación y accesibilidad | Describe un paso confuso, su ubicación y una propuesta de corrección en una [issue del perfil](https://github.com/Traky12/Traky12/issues/new). |
| Python y verificación | Lee la [configuración actual de evaluación](https://github.com/Traky12/castuo-e3-001/blob/main/README.md#install) y elige una [issue acotada existente](https://github.com/Traky12/castuo-e3-001/labels/good%20first%20issue). |
| Revisión independiente | Lee los [requisitos de revisión y las puertas pendientes](https://github.com/Traky12/castuo-e3-001/blob/main/CONTRIBUTING.md#level-3--independent-e3-001-review-formal-process) antes de proponer una revisión. |

Usa datos sintéticos o públicos. Una primera contribución no requiere acceso a repositorios privados ni credenciales. Comprueba si la issue está pausada antes de empezar; el estado de revisión independiente solo cambia tras la aceptación formal de la evidencia.

- [Guía de contribución al perfil](CONTRIBUTING.md) · [Guía de e3bundle](https://github.com/Traky12/castuo-e3-001/blob/main/CONTRIBUTING.md)
- [Comunicar vulnerabilidades en privado](https://github.com/Traky12/castuo-e3-001/blob/main/SECURITY.md)
- [Mapa completo de repositorios](docs/CASTUO_ECOSYSTEM_PUBLIC_REPOSITORY_MAP.md) · [Límites de claims públicos](PUBLIC_CLAIM_BOUNDARY.es.md) · [Índice de evidencia](evidence-center/README.md)

## Contacto

Para colaboración técnica, revisión independiente o conversaciones sobre pilotos:

- LinkedIn: [CASTÚO-SYSTEM™](https://www.linkedin.com/in/cast%C3%BAo-system-00b8493b8/)
- GitHub: [@Traky12](https://github.com/Traky12)

<p align="center">
  <a href="https://orcid.org/0009-0007-3489-0565">ORCID</a> ·
  <a href="README.md">English version</a>
</p>

Última revisión: 28/12/2026.
