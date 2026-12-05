# MejoraPaginas · reglas para Claude

Web de MejoraPaginas (GitHub Pages, dominio mejorapaginas.com). Todo en español de España, trato de vosotros.

## Qué manda cuando hay choque

1. Lo que pida Nacho en el chat.
2. Las reglas de las demos (skill demo-mejorapaginas y el prompt de la tarea «preparar demos»): un único archivo HTML, CSS y JS en línea, sin imágenes externas (ilustraciones SVG propias), sin datos inventados, franja «Demo no oficial», respeta prefers-reduced-motion.
3. La identidad de mejorapaginas.com: fuente Inter, azul #2445d4, fondo #f5f7fc, tarjetas blancas con borde #e1e6f2 y esquinas redondeadas. Las páginas nuevas del sitio (planes, oferta, red…) siguen este estilo; no se rediseña el sitio salvo que se pida.
4. Las skills de diseño, por debajo de todo lo anterior. Si una skill pide fotos reales, imágenes externas, varios archivos, frameworks o textos en inglés, se ignora esa parte.

## Qué skill usar para qué

| Tarea | Skill |
|---|---|
| Diseñar una página o demo nueva | **hallmark** (que cada negocio tenga una estructura distinta, no la misma plantilla) |
| Web que se anima al hacer scroll (portada con capas, «scrollytelling») | **scroll-craft**, solo cuando se pida: `/scroll-craft`. En las demos automáticas no se usa (llevan una sola página sin fotos ni vídeos externos). No usa kie.ai (generar fotos y vídeos de pago) sin permiso de Nacho |
| Revisar o pulir algo ya hecho | **impeccable**, solo cuando se pida: `/impeccable critique`, `audit` o `polish` |
| Crear o ajustar animaciones | **animate**; si se mueven varias cosas a la vez, **choreograph** |
| Revisar animaciones | **review-animations** (una pieza) o **improve-animations** (todo el sitio) |
| Quitar animación que sobra o va lenta | **remove-animations**, **animation-performance** |
| Proponer dónde animar | **find-animation-opportunities** |
| Detalles de botones, estados y transiciones | **emil-design-eng** |
| Que se vea y se use bien en el móvil | **mobile-native** |
| Probar con datos extremos (nombres largos, sin teléfono…) | **break-ui** |
| Contenido que salta al cargar | **fix-layout-shift** |

Usa una sola skill de diseño por tarea (hallmark, scroll-craft o impeccable, nunca dos a la vez). Las de animación se pueden sumar.

## Al publicar

- No subas encima archivos antiguos del proyecto.
- Las páginas en pruebas llevan `<meta name="robots" content="noindex,nofollow">` y no se enlazan ni van al sitemap hasta que Nacho las apruebe.
- Comprueba cada página a 390 px (móvil) y 1440 px antes de subirla.
