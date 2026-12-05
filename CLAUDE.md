# MejoraPaginas · reglas para Claude

Web de MejoraPaginas (GitHub Pages, dominio mejorapaginas.com). Todo en español de España, trato de vosotros.

## Qué manda cuando hay choque

1. Lo que pida Nacho en el chat.
2. Las reglas de las demos (skill demo-mejorapaginas): un único archivo HTML, CSS y JS en línea, sin imágenes externas (ilustraciones SVG propias), sin datos inventados, franja «Demo no oficial», respeta prefers-reduced-motion.
3. La identidad de mejorapaginas.com: fuente Inter, azul #2445d4, fondo #f5f7fc, tarjetas blancas con borde #e1e6f2 y esquinas redondeadas. Las páginas nuevas del sitio (planes, oferta, red…) siguen este estilo; no se rediseña el sitio salvo que se pida.
4. Las skills de diseño, por debajo de todo lo anterior. Si una skill pide fotos reales, imágenes externas, varios archivos, frameworks o textos en inglés, se ignora esa parte.

## Diseño: el combo

Todo el diseño del proyecto (demos, páginas del sitio, webs de clientes, webs premium) pasa por **una sola skill: `combo-mejorapaginas`** (`.claude/skills/combo-mejorapaginas/SKILL.md`). Es la única que se activa sola. Reparte cada fase a la que mejor la hace:

| Fase | Quién la hace |
|---|---|
| Colores y letras por sector | datos de ui-ux-pro-max (`combo-mejorapaginas/datos`) |
| Estructura distinta en cada página | hallmark |
| Suelo de calidad | hallmark + impeccable |
| Animación y detalles al pulsar | Emil (animate, choreograph, emil-design-eng…) |
| Móvil | mobile-native (Emil) |
| Comprobar | sloplint de hallmark + Playwright + break-ui + fix-layout-shift |
| Pulido final | impeccable |
| Web premium con scroll y capas | scroll-craft, solo si Nacho lo pide |
| Web premium «mundo 3D» (vuelo de cámara al bajar) | scroll-world, solo si Nacho lo pide |

Nada que cueste dinero (kie.ai, Higgsfield, Monid) se usa sin decir antes a Nacho cuánto cuesta y esperar su sí.

Las demás skills de diseño están en modo «a petición»: no saltan solas. Nacho puede llamarlas por su nombre (`/hallmark`, `/impeccable polish`, `/scroll-craft`, `/scroll-world`…) y entonces mandan para esa tarea.

## Al publicar

- No subas encima archivos antiguos del proyecto.
- Las páginas en pruebas llevan `<meta name="robots" content="noindex,nofollow">` y no se enlazan ni van al sitemap hasta que Nacho las apruebe.
- Comprueba cada página a 390 px (móvil) y 1440 px antes de subirla.

## Playwright (navegador para comprobar páginas)

Ya viene instalado en el entorno de Claude: Playwright para Python y para Node, el servidor Playwright MCP y Chromium (en /opt/pw-browsers). No hace falta npm install.

- Capturas y pruebas: usa Playwright directamente (Python o Node) a 390 y 1440 px.
- scroll-craft busca `playwright-core` en el proyecto y un Chrome. En cada sesión nueva, antes de usarla:
  `mkdir -p node_modules && ln -sfn "$(npm root -g)/@playwright/mcp/node_modules/playwright-core" node_modules/playwright-core`
  `export SCROLLCRAFT_CHROME="$(ls -d /opt/pw-browsers/chromium-*/chrome-linux64/chrome | tail -1)"`
  (node_modules no se sube al repositorio).
- El modo con capturas del revisor de hallmark (`--render`) pide puppeteer, que no está: lanza el revisor sin `--render` y haz las capturas con Playwright.

## Tiendas de móviles

Las demos de tiendas de móviles (venta, reacondicionados o reparación) se hacen siempre con la plantilla `.claude/skills/combo-mejorapaginas/plantillas/tienda-moviles/` (ver `sectores.md`).
