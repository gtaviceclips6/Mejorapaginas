# Sectores: de nuestro negocio a la fila de los datos

Para sacar colores y letras de un sector, busca la fila con su nombre en inglés:

```bash
D=.claude/skills/combo-mejorapaginas/datos
grep -i ",Dental Practice," $D/colors.csv          # colores (primario, secundario, acento, fondo, texto, bordes…)
grep -i "dental\|medical" $D/typography.csv        # parejas de letras (título + texto) con su enlace de Google Fonts
grep -i ",Dental Practice," $D/products.csv        # estilo recomendado y qué cuidar en ese sector
```

| Negocio | Fila en los datos |
|---|---|
| Taller mecánico, chapa y pintura, neumáticos | Automotive/Car Dealership |
| Clínica dental | Dental Practice |
| Veterinario | Veterinary Clinic |
| Clínica médica, fisioterapia, podología, óptica | Medical Clinic |
| Farmacia, parafarmacia | Pharmacy/Drug Store |
| Peluquería, barbería, estética, uñas, spa | Beauty/Spa/Wellness Service |
| Restaurante, bar, asador | Restaurant/Food Service |
| Panadería, pastelería, cafetería, heladería | Bakery/Cafe |
| Bodega, cervecería | Brewery/Winery |
| Floristería, vivero | Florist/Plant Shop |
| Fontanero, electricista, cerrajero, limpiezas | Home Services (Plumber/Electrician) |
| Reformas, construcción, carpintería, cristalería | Construction/Architecture |
| Interiorismo, muebles, decoración | Architecture / Interior |
| Inmobiliaria | Real Estate/Property |
| Abogados | Legal Services |
| Gestoría, asesoría, seguros | B2B Service / Insurance Platform |
| Gimnasio, pilates, artes marciales, baile | Fitness/Gym App |
| Academia, autoescuela, clases | Educational App |
| Guardería | Childcare/Daycare |
| Residencia, ayuda a domicilio | Senior Care/Elderly |
| Hotel, hostal, casa rural | Hotel/Hospitality |
| Agencia de viajes | Travel/Tourism Agency |
| Fotógrafo | Photography Studio |
| Bodas y eventos | Wedding/Event Planning |
| Tienda (ropa, regalos, alimentación…) | E-commerce |
| Joyería, moda de lujo | Luxury/Premium Brand |

Si el sector no está, usa la fila más parecida y dilo en el resumen.

Cómo usar lo que sale:
- Los colores son un punto de partida: pásalos a tokens en `:root` (en OKLCH si puedes) y comprueba el contraste (texto 4,5:1). No copies la paleta entera si choca con los colores reales del negocio (su logo, su fachada): mandan los del negocio.
- Las letras: título + texto, dos familias como mucho, de Google Fonts.
- Lo que diga products.csv sobre estilos («glassmorphism», etc.) es orientativo; el suelo de calidad del combo manda.

## Tiendas de móviles (venta o reparación): plantilla fija

Toda demo de tienda de móviles, reacondicionados o reparación usa la plantilla `plantillas/tienda-moviles/` (estilo Apple, la de Tecno-Ventas):
- iPhone 3D que gira al bajar y, al tocarlo, se enciende con el nombre de la tienda.
- Tienda completa en un solo HTML: menús copiados de su web, catálogo con sus fotos y precios reales, ficha, carrito de prueba, buscador, páginas suyas y «Ideas para vender más».
- No lleva a su web: todo se queda en la demo.
- Cómo: copia `tiendas/phonetastic.py` (o preciosadictos / mundomovil si no hay precios), rellénalo con sus datos y lanza `python3 generar.py tiendas/<tienda>.py`.
