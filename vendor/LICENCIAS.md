# Bibliotecas servidas desde el propio sitio

Copias exactas de los paquetes de npm, sin modificar (antes se cargaban desde un CDN externo):

- `chart-4.4.1.umd.js` — Chart.js 4.4.1 (`chart.js@4.4.1`, `dist/chart.umd.js`). Licencia MIT.
- `jspdf-2.5.1.umd.min.js` — jsPDF 2.5.1 (`jspdf@2.5.1`, `dist/jspdf.umd.min.js`). Licencia MIT.

La fuente Hanken Grotesk (`fuentes/`) viene de `@fontsource-variable/hanken-grotesk` 5.3.1,
subconjuntos latin y latin-ext. Licencia SIL Open Font License 1.1 (`fuentes/OFL.txt`).

Para actualizar una biblioteca: bajar la versión nueva con `npm pack`, copiarla con otro nombre
(la versión va en el nombre del archivo, así ningún navegador se queda con la vieja en caché) y
cambiar la ruta en `index.html` / `agua-vista.js`.
