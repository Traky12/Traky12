# CASTÚO-SYSTEM — Guía de movimiento vectorial

## Propósito

El proyecto usa un movimiento más claro y vivo como ayuda de lectura: señales breves recorren flujos documentados, los nodos conectados respiran y los destinos clave pulsan. El movimiento sigue siendo ilustrativo y nunca representa telemetría en directo, actividad de campo, una aprobación, un estado de producción ni una decisión.

## Reproducción y vista estática

- Los SVG son vectores autocontenidos; no requieren scripts, fuentes externas, hojas de estilo remotas ni dependencias en tiempo de ejecución.
- Los README del perfil incrustan un GIF animado de 1280×800 (10 s, 10 fps), sin depender del CSS del SVG. El SVG fuente permanece intacto. Se ofrece PNG estático mediante picture para movimiento reducido y un enlace explícito; la fuente picture se conservó en GitHub Preview; falta probar el cambio real de preferencia.
- Cada animación conserva una vista visual estable. El diagrama debe comunicar el flujo completo aunque la animación no esté disponible o esté desactivada.
- El CSS SVG y la fuente picture del README solicitan movimiento reducido en clientes compatibles; el enlace PNG explícito es la alternativa si el cliente no respeta esa preferencia. Las partículas y los trazos animados son solo señales visuales; no son mediciones.
- Los logotipos fuente y sus derivados aprobados quedan fuera de la animación y no se modifican.

## Recursos con movimiento

| Recurso | Señal prevista | Vista en navegador |
|---|---|---|
| Cabecera del perfil | Señales móviles de evidencia, pulsos más visibles en los nodos y halo respirando | [Abrir SVG](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/brand/profile-header.svg) |
| e3bundle | Señales que recorren los cinco pasos de verificación | [Abrir SVG](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/brand/e3bundle-flow.svg) |
| Concepto agro-edge | Dos señales móviles en la red, pulsos más visibles en los nodos y brillo central respirando | [Abrir SVG](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/brand/agro-edge-concept.svg) |
| Soberanía del flujo gobernado | Señales por etapas, nodos de origen pulsantes y un pulso más visible en el destino | [Abrir SVG](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/diagrams/governed-flow-sovereignty.svg) |
| Orquestación gobernada | GIF animado en README, PNG estático y SVG original | [Inglés](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/diagrams/castuo-governed-orchestration.svg) · [Español](https://raw.githubusercontent.com/Traky12/Traky12/main/assets/diagrams/castuo-governed-orchestration.es.svg) |

## Revisión de cambios

Al cambiar el movimiento, revisa el SVG como imagen fija y en un navegador con animación activa. Comprueba la legibilidad al tamaño del README, el contraste, el ajuste del texto y la preferencia de movimiento reducido. Mantén alineadas la estructura y la temporización de los diagramas en inglés y español. Actualiza esta guía si se añade o elimina un recurso visual o cambia su señal.

## Verificación offline (sin Actions)

Desde la raíz del repositorio, con Python 3 y Pillow disponibles, ejecuta:

```bash
python3 scripts/verify_profile_motion.py --self-test
python3 scripts/verify_profile_motion.py
```

El verificador comprueba el [manifiesto SHA-256 parcial](evidence/profile-motion-20261211-sha256.json), los contratos de incrustación de ambos README, los PNG estáticos y 100 fotogramas GIF distintos de 100 ms por idioma. Falla si faltan archivos, aparecen rutas inesperadas, duplicados, alteraciones o enlaces simbólicos. Es una comprobación local acotada, no CI, Gitleaks, revisión independiente, firma ni certificación WCAG. Para regenerar los gráficos, usa `python3 scripts/render_profile_motion.py --output <nuevo-directorio-local>` con Pillow, svgpathtools, Inkscape y FFmpeg instalados. Revisa los archivos nuevos y regenera el manifiesto antes de promover; las versiones de herramientas pueden cambiar los bytes renderizados.
