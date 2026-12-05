---
name: combo-mejorapaginas
description: "El combo de diseño de MejoraPaginas: la única puerta de entrada para diseñar, rehacer, animar, revisar o pulir cualquier página del proyecto (demos de negocios, páginas de mejorapaginas.com, webs de clientes y webs premium con scroll). Reparte cada fase a la skill que mejor la hace (hallmark, Emil, impeccable, scroll-craft, scroll-world y los datos por sector de ui-ux-pro-max) sin que se pisen."
---

# Combo MejoraPaginas

Una sola forma de trabajar el diseño en este proyecto. Cada fase tiene **una** dueña; las demás skills no se cargan enteras: se leen solo los archivos que dice cada fase. Las rutas son desde la raíz del repositorio (`S=.claude/skills`).

## 0. Qué estamos haciendo

| Tipo | Ejemplo | Reglas que mandan |
|---|---|---|
| **Demo** | la web de muestra de un negocio para enviarle | skill de la cuenta `demo-mejorapaginas`: un archivo, sin imágenes externas, ilustraciones SVG animadas, franja «Demo no oficial», sin datos inventados |
| **Página del sitio** | mejorapaginas.com/red/, /planes/, /nueva/ | identidad de mejorapaginas.com (`CLAUDE.md`): Inter, azul #2445d4; salvo que Nacho pida algo nuevo |
| **Web de cliente** | la web definitiva que se cobra (360 €) | los datos y el material reales del cliente; su logo y sus colores mandan |
| **Web premium** | una web que se anima al bajar o un «mundo 3D» por el que se vuela, para vender como extra | solo si Nacho lo pide: la fase 3 la hace scroll-craft o scroll-world |

Si dudas entre dos tipos, pregunta una vez. Orden cuando algo choca: lo que diga Nacho → reglas del tipo → este combo → lo que diga cualquier skill.

## 1. Datos y material (antes de diseñar)

- Haz el inventario en una línea: **real** (lo que nos han dado o hemos visto: nombre, pueblo, servicios, horario, teléfono, valoración, precios), **imágenes** (las suyas, capturas, o ninguna) y **falta** (lo que no tenemos: opiniones, cifras, logos).
- Nunca inventes una cifra, una opinión, un premio, un logo ni años de experiencia («más de N años» solo si lo dicen). Lo que falta se deja fuera o como hueco visible para rellenar (`$S/hallmark/references/craft.md` § 8).
- Textos: español de España, trato de vosotros, frases cortas con los sustantivos del propio negocio (`$S/hallmark/references/craft.md` § 6: titular de 7 palabras como mucho, nada de «soluciones», «experiencia única», «llevamos tu negocio al siguiente nivel»). Para correos y mensajes a negocios, la skill `voz-mejorapaginas`.

## 2. Colores y letras por sector (datos de ui-ux-pro-max)

Busca el sector en `$S/combo-mejorapaginas/sectores.md` y saca de `datos/` su paleta (`colors.csv`) y una pareja de letras (`typography.csv`). Es el punto de partida; mandan los colores reales del negocio si los tiene (logo, fachada, rótulo). En las páginas del sitio no se usa: manda la identidad de MejoraPaginas.

Pásalo todo a tokens en `:root` (colores en OKLCH, `--font-display`, `--font-body`). Ningún color ni fuente suelto fuera de los tokens.

## 3. Estructura: que no haya dos iguales (hallmark)

- **Página del sitio o web de cliente:** sigue `$S/hallmark/SKILL.md` pasos 2 a 6 (forma de la página, tema, «picks», portada primero). Usa `node $S/hallmark/scripts/theme.mjs draw ...` para que cada página tenga una estructura distinta, y apunta cada página en `.hallmark/log.json`.
- **Demo:** las secciones las fija la regla de demos (cabecera, portada, servicios, por qué elegirnos, contacto, pie). De hallmark solo tomas **cómo** se compone cada una: elige una forma de portada y de servicios de `$S/hallmark/references/layout.md` § 5 y § 6 distinta de las últimas demos (mira `.hallmark/log.json` si existe), para que un taller y una clínica no parezcan la misma plantilla.
- **Web premium:** hay dos, y solo si Nacho lo pide:
  - **Con scroll y capas** (fotos del cliente que se mueven al bajar): `$S/scroll-craft/SKILL.md` hace esta fase y la de animación.
  - **Mundo 3D** (al bajar, una cámara vuela por un mundo en miniatura del negocio, sin cortes): `$S/scroll-world/SKILL.md`. Necesita generar vídeos con IA de pago (Higgsfield o Monid), así que antes de generar nada di a Nacho cuántos clips harán falta y cuánto costarán, y espera su sí.
  - **Orden por coste (decidido por Nacho):** 1) scroll-craft con las fotos del propio cliente, 0 € y la opción por defecto; 2) scroll-craft con imágenes generadas en kie.ai solo si el cliente no tiene fotos y ha pagado la web premium (menos de 2 € por web; avisa del coste antes); 3) scroll-world solo para clientes grandes que paguen lo suficiente para cubrir Higgsfield.
  - En ninguna de las dos se genera nada de pago (kie.ai, Higgsfield, Monid) sin permiso de Nacho. Las fases 1, 4, 6, 7 y 9 del combo siguen valiendo.

## 4. Suelo de calidad (no negociable)

El «Floor» de `$S/hallmark/SKILL.md` (16 reglas) más lo esencial de `$S/impeccable/reference/craft-floor.md`. Resumen:

- Tokens para todo color y fuente; dos familias de letra como mucho; cuerpo de 16 px o más.
- Nada de: degradado morado-azul, tarjeta dentro de tarjeta, emojis como iconos, etiquetas pequeñas en MAYÚSCULAS espaciadas encima de cada título, `transition: all`, una palabra en cursiva dentro de un título.
- `overflow-x: clip` en `html` y `body`; `:focus-visible` en todo lo que se pulsa; `prefers-reduced-motion` en toda animación; contenido visible sin JavaScript.
- Titular, frase y botón principal visibles sin bajar (1280 × 800 y 390 × 844). Unas 80 palabras por pantalla como mucho.

**Excepciones de las demos** (mandan sobre hallmark): se permiten y se piden ilustraciones SVG propias del servicio real (hallmark las prohíbe), la franja «Propuesta de rediseño preparada por MejoraPaginas · Demo no oficial» tal cual, y no hay fotos.

## 5. Animación (Emil)

Pocas y con sentido. Lee `$S/animate/SKILL.md` antes de animar y aplica sus decisiones en orden (¿hace falta animar?, ¿para qué?, qué propiedad, curva y duración).

- Solo `transform` y `opacity` (`$S/animation-performance/SKILL.md`).
- Duraciones: 120 ms al pulsar, 200-250 ms en hover y menús, 400 ms como mucho en entradas. Curva de salida rápida (`cubic-bezier(0.16, 1, 0.3, 1)`), nunca `ease` a secas, sin rebotes en botones.
- Una entrada por página como mucho; si entran varias cosas a la vez, `$S/choreograph/SKILL.md` (retrasos de 30-80 ms, no todo de golpe).
- Botones que responden al pulsar (`scale(0.97)` o 1 px), hover solo con ratón (`@media (hover: hover)`): detalles en `$S/emil-design-eng/SKILL.md`.
- Bucles (la ilustración de la demo): suaves, de 4 s o más, parados fuera de pantalla y con movimiento reducido.
- Repaso final de movimiento: `$S/review-animations/STANDARDS.md`. Si sobra, `$S/remove-animations/SKILL.md`.

## 6. Móvil primero (Emil)

Casi todos los negocios abren la demo en el móvil. Aplica `$S/mobile-native/SKILL.md`: inputs de 16 px (para que no haga zoom), sin `100vh` (usa `100dvh`), sin resaltado azul al tocar, botones de 44 px o más, teléfono como `tel:` y WhatsApp como `wa.me` a mano del pulgar.

## 7. Comprobar (siempre, antes de subir)

1. `node $S/hallmark/scripts/sloplint.mjs <archivo.html> <estilos.css>`: arregla todo FAIL; arregla o justifica cada REFLEX.
2. Capturas con Playwright a **390 × 844** y **1440 × 900** (sin scroll horizontal, sin errores en consola) y mira las capturas.
3. Peor caso (`$S/break-ui/CATALOG.md`): nombre de negocio muy largo, sin teléfono, sin horario, sin valoración. Que nada se rompa.
4. Que nada salte al cargar las fuentes (`$S/fix-layout-shift/SKILL.md`: `font-display: swap`, tamaños reservados).

## 8. Pulido final (impeccable)

Para webs de cliente y páginas del sitio antes de enseñarlas, o cuando Nacho diga «pule», «revisa» o «critica»: lee `$S/impeccable/reference/polish.md` (o `critique.md` / `audit.md`) y aplícalo a mano. El lanzador de impeccable no hace falta. Una pasada, no más.

## 9. Al terminar

- Páginas en pruebas: `noindex,nofollow`, sin enlazar ni en el sitemap hasta que Nacho las apruebe.
- Dile a Nacho en 3-5 líneas: qué has hecho, la dirección para verlo, qué datos faltan y una mejora posible. Sin tecnicismos.
