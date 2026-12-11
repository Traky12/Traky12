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
  <strong>Arquitecto de sistemas · Ingeniero de evidencia · Gobernanza y aseguramiento de IA</strong><br />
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

Después de seguir la configuración de **evaluación acotada del código fuente** descrita en el [README actual de e3bundle](https://github.com/Traky12/castuo-e3-001/blob/main/README.md#install), ejecuta desde la raíz del repositorio:

```console
e3bundle verify examples/bundles/valid --min-signatures 2 --trusted-keys examples/bundles/trusted-keys.json --format text
# Esperado: VERIFIED · salida 0

e3bundle verify examples/bundles/tampered --min-signatures 2 --trusted-keys examples/bundles/trusted-keys.json --format text
# Esperado: FAILED · hash mismatch en data/readings.csv · salida 1
```

La CLI `v0.1.3` es una versión **alfa**. Este recorrido sirve para una evaluación acotada, no constituye una recomendación general de instalación para producción. La demo del navegador ejecuta localmente ejemplos sintéticos `v0.1.1`: permite probar la interacción, pero no valida la CLI `v0.1.3`. Una verificación correcta de integridad o firma no demuestra que el contenido sea verdadero.

## Estado público actual

La herramienta pública sigue siendo una **versión alfa**, no un lanzamiento autorizado para producción.

- Reproducción independiente de E3-001: `PENDIENTE` (`PENDING`).
- Las puertas de publicación y despliegue siguen abiertas.
- `CONSOLIDATION-1.0 = BLOCKED`.

`Traky12` es el read-model público, no la autoridad técnica. `Castuo-system` es la autoridad privada canónica para el estado técnico y la promoción. `castuo-evolution` es un espacio de trabajo no canónico.

Consulta la [evidencia fechada, los bloqueos y el historial de workflows](docs/PROFILE-STATUS-DETAIL.es.md). La capacidad actual no debe confundirse con la madurez: `DOCUMENTED ≠ IMPLEMENTED ≠ TESTED ≠ VALIDATED ≠ OPERATIONAL`.

## Sistemas gobernados · cómo se mueve la evidencia

**Elige cómo ver el diagrama:** [versión estática (sin movimiento)](assets/diagrams/castuo-governed-orchestration.es.motion-still.png) · [animación HD, bucle de 10 s](assets/diagrams/castuo-governed-orchestration.es.motion-hd.gif) · [SVG escalable original](assets/diagrams/castuo-governed-orchestration.es.svg). La selección de movimiento reducido depende del cliente de GitHub; pulsa la imagen para abrir la versión estática.

<p align="center">
  <a href="assets/diagrams/castuo-governed-orchestration.es.motion-still.png"><picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/diagrams/castuo-governed-orchestration.es.motion-still.png" />
    <img src="assets/diagrams/castuo-governed-orchestration.es.motion-hd.gif" alt="Flujo gobernado conceptual de siete etapas; las lecturas ascienden por los controles al cerebro central y las propuestas o abstenciones descienden hacia evidencia sintética. Abrir versión estática. Sin datos en vivo ni claim de producción." width="100%" />
  </picture></a>
</p>
<p align="center">
  <a href="https://github.com/Traky12">GitHub · @Traky12</a> ·
  <a href="https://www.linkedin.com/in/cast%C3%BAo-system-00b8493b8/">LinkedIn · CASTÚO-SYSTEM</a>
</p>


**Equivalente textual — secuencia conceptual:** 1. Captura seis entradas de campo sintéticas. 2. Evalúa identidad, procedencia, integridad, permisos y calidad. 3. Normaliza unidades y contexto. 4. Persiste y reconcilia registros sin conexión. 5. Aplica reglas o IA para proponer o abstenerse. 6. Registra una decisión humana separada cuando corresponda. 7. Ancla evidencia sintética enlazada con SHA-256. El diagrama no muestra procesamiento en vivo, controles realmente superados ni aprobación automática.

**Verifica los recursos del perfil sin conexión:** [guía de movimiento y controles locales](docs/VECTOR-MOTION.es.md). No sustituye CI ni revisión independiente.

**Explora el dato:** [explorador interactivo local](demos/governed-explorer/README.md): seis casos sintéticos, controles paso a paso, motivos de abstención y exportación JSON. Descarga el HTML y ábrelo en el navegador; GitHub muestra su código, no lo ejecuta.

<p align="center"><a href="assets/diagrams/castuo-governed-orchestration.es.motion-hd.gif">Animación HD · 10 s</a> · <a href="assets/diagrams/castuo-governed-orchestration.es.preview.mp4">Vídeo anterior (archivo)</a></p>

Es una **simulación conceptual**: las fuentes, los umbrales y la temporización de la cola son ilustrativos, no mediciones ni integraciones en vivo. No representa validación de campo, acción autónoma ni preparación para producción. Consulta el [alcance y las preguntas de evidencia](docs/GOVERNED-ORCHESTRATION.md).

Trabajo seleccionado: [castuo-evidence](https://github.com/Traky12/castuo-evidence) · [castuo-agro-edge](https://github.com/Traky12/castuo-agro-edge) (experimentos edge/IoT; no se declara validación de campo) · Cast-o (repositorio privado) (herramientas de assurance; el benchmarking no está demostrado y la licencia sigue bajo revisión de propiedad intelectual).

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

<p align="center">
  <sub><code>Traky12</code> es el read-model público. La autoridad técnica canónica y las decisiones de promoción permanecen en el repositorio privado <code>Castuo-system</code>.</sub>
</p>
