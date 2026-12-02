# Estilo (punto de partida y adaptación)

La primera vez, el estilo se decide con la persona que encarga el video. Pregunta si hay marca (colores, fuentes, logo, estética redondeada o esquinada, clara u oscura) y elige uno de estos caminos:

1. **Partir del estilo base del skill original** (oscuro, paleta suave, formas esquinadas, titulares de impacto, texto de lectura y cifras en mono). Ese documento vive en el repo de origen; no se redistribuye aquí. Instálalo con `npx skills add Jjat00/jjat-skills` y abre su `references/estilo-base.md`.
2. **Adaptarlo a una marca** (lo habitual): en el `frame.md` del proyecto se cambian colores, fuentes (con su archivo y su licencia), radio de las esquinas, nombre y firma. Se conserva la estructura: una idea por escena, un foco grande, interfaz tenue, datos en mono, cada revelación en la palabra que la nombra.
3. **Uno nuevo desde cero**: un `frame.md` con las mismas secciones (visión general, cuadro, color, tipografía, profundidad, formas, composición, cifras) y los dos cuadros de estilo aprobados antes de construir el resto.

Esta variación añade un camino que ya funcionó en reels de datos: **papel claro**, un solo acento tomado de la paleta oficial del tema, logos oficiales sin alterar, nada decorativo. Fondo oscuro o claro se decide en la puerta de estilo.

## Lo que no cambia con la marca

- Una idea por escena y un acento fuerte por escena.
- Nada esencial por debajo de y = 1440 (ahí viven los subtítulos) ni en la franja que recorta el feed (ver zona segura).
- Cifras solo si son reales; lo ilustrativo se marca en pantalla.
- Revelación sincronizada con la palabra.

## Subtítulos

El aspecto puede ir en un `subtitulos.json` en la raíz del proyecto (fuente, peso, tamaño, color de la palabra que viene / la que suena / la ya dicha / las cifras). Si no existe, se usa el del estilo acordado.

## Decisión que se recuerda

Una vez aprobado, el estilo se reutiliza en el siguiente episodio de la misma serie, salvo que se pida un cambio de marca.
