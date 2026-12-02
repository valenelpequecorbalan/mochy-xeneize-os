# Xeneize OS

**Versión 1.0.4 · primera versión pública (cuarto parche).**

Un módulo de apariencia para [Mochy Music](https://github.com/realidkroo/Mochy-Music): Liquid Glass azul y oro, con el mismo degradado azul en el mini player, las tarjetas, la barra de navegación y el panel de controles. La letra del mini va en amarillo.

> ¿Tenés una idea para mejorarlo? **Se aceptan sugerencias.** Abrí un *Issue* con lo que te gustaría cambiar, o un *Pull Request* si ya lo probaste. Esta es recién la primera versión.

## Instalar

1. Bajá `xeneize-os.mochyymodule.zip` de la [última Release](https://github.com/valenelpequecorbalan/mochy-xeneize-os/releases/latest).
2. Pasalo al celular.
3. En Mochy: **Ajustes → Módulos → Agregar desde un archivo** → elegí el zip → activá **Enable**.

También podés pegar el link de este repositorio en **Agregar desde un módulo**: Mochy toma el zip de la Release y te avisa cuando hay una versión nueva.

Para volver atrás, desactivá el módulo: Mochy restaura tus ajustes anteriores.

## Qué incluye

- **Liquid Glass real**: shader de lente en el borde, tomado del ejemplo oficial de la wiki de Mochy, con el borde iluminado en el color de acento.
- **Mini player**: degradado azul translúcido sobre el vidrio y letra amarilla. Tres ajustes propios: color azul, segundo tono y color de la letra.
- **Player**: cabecera con tapa, título completo y artista en su propia línea; letras estilo Mochy a todo el ancho; video de fondo (`liveCover`) con botón de pantalla completa y selector de video; panel de controles azul con barra gruesa.
- **Páginas**: Inicio, Biblioteca, Artista, Playlist/Álbum, Ajustes, Historial y un hub de atajos, con textos en español.
- **Vidrio en todo**: barra inferior, mini player, hojas nativas, menú burbuja y letras flotantes.
- **Tipografía**: Barlow Condensed (SIL OFL), una alternativa libre al estilo deportivo de la tipografía que usa Boca Juniors.
- **Icono**: emblema original azul y oro; no es el escudo oficial del club. Si querés usar el escudo real, poné un PNG en `assets/escudo.png` antes de compilar.

## Compilar desde el repo

Necesitás Python 3 con Pillow y PowerShell (o adaptar el script a tu sistema):

```powershell
python tools/make_assets.py   # baja las fuentes OFL y dibuja icono/banner
.\build.ps1                   # genera xeneize-os.mochyymodule.zip
```

`tools/verify.py` reabre el zip y chequea manifiesto, fuentes, imágenes y shader.

## Ajustes del módulo

Están en la página del módulo y en **Personalizar** del player:

- Mini player · color azul / segundo tono / color de la letra
- Color principal (oro o azul bandera)
- Vidrio: Liquid / Transparente / Frost de Mochy
- Reflejo iridiscente, portadas más redondas, línea dorada, latido con el bajo
- Pestaña inicial de biblioteca

## Compatibilidad

Mochy 8.5.x, Android 8+. El glass corre nativo en Android 13+ y se transpila a OpenGL ES 3.0 con dual-kawase en Android 10–12; en 7–9 usa el `fallback`. Si un shader no compila, Mochy deja el frost por defecto y lo indica en la ficha del módulo.

## Cambios en 1.0.4

- La tarjeta **Locales** abre `library/local/added`: una lista plana de canciones locales, no la vista por álbumes. Las canciones que Mochy haya importado del teléfono aparecen juntas.

Para que aparezcan tus archivos, primero importalos en Mochy desde **Ajustes → Almacenamiento / Importar música local** y dándole permiso de archivos de audio. El módulo solo pone el acceso; el escaneo lo hace la app.

## Cambios en 1.0.3

- Tarjetas parejas: 4 por fila, etiquetas cortas, texto blanco, `lines: 1`, un tamaño único (las filas se reparten en partes iguales).
- Mini player con margen lateral/inferior (padding 12) para que la portada/video no se corte en el borde.
- Canciones sin letra: en vez de dejar hueco, muestra un bloque “A continuación” con la cola (3 canciones) en vidrio.

Probado en emulador antes de publicar.

## Cambios en 1.0.1

- Las tarjetas de Liked / Descargadas / Top 50 / Caché ahora son tarjetas propias con el degradado azul (las tarjetas automáticas nativas no aceptaban el tinte del módulo y se veían grises).
- Nueva tarjeta **Canciones locales** que abre la biblioteca local de Mochy (`library/local/albums`), para escuchar tus archivos de alta fidelidad.
- El fondo de **Biblioteca** ahora es un degradado azul en vez del ámbar que aparecía sin portada.

## Créditos

El shader de Liquid Glass está basado en el ejemplo oficial de la [wiki de Mochy Music](https://mochy.fun/wiki/#modules-glass). Gracias a [realidkroo](https://github.com/realidkroo/Mochy-Music) por el reproductor y por la documentación que hace posible este módulo.

## Licencia

MIT. Las fuentes Barlow Condensed se distribuyen bajo SIL OFL (`module/fonts/OFL.txt`). El emblema es una creación original; el escudo oficial de Boca Juniors es marca registrada del club y no se incluye.

