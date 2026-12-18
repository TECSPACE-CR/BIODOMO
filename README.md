<div align="center">

<img src="assets/logo_biodomo.png" alt="BIODOMO" width="420">

### Sistema aeropónico hermético y automatizado para cultivar en condiciones extremas

**Prototipo ALS-1 · Proyecto de TECSpace · Instituto Tecnológico de Costa Rica**

![IAC 2022](https://img.shields.io/badge/IAC%202022-Par%C3%ADs-1f4e79)
![Sesión](https://img.shields.io/badge/E2.3-Global%20Technical%20Session-2e7d32)
![Estado](https://img.shields.io/badge/estado-dise%C3%B1o%20y%20desarrollo-orange)

</div>

---

## Tabla de contenido

[El proyecto](#el-proyecto) · [Galería de renders](#galería-de-renders) · [Arquitectura](#arquitectura-del-sistema) · [Datos técnicos](#datos-técnicos) · [Electrónica y código](#electrónica-y-código) · [Estructura del repositorio](#estructura-del-repositorio) · [Línea de tiempo](#línea-de-tiempo) · [Publicación](#publicación) · [Equipo](#equipo) · [Próximos pasos](#próximos-pasos-según-el-paper) · [Notas sobre el contenido](#notas-sobre-el-contenido)

## El proyecto

La disponibilidad de alimento nutritivo es una de las grandes limitaciones para sobrevivir en ambientes
extremos, y la exploración espacial no es la excepción. En la Tierra, el cambio climático pone en riesgo
la seguridad alimentaria al reducir la fertilidad de los suelos y alterar el clima.

**Biodomo** responde a ambas necesidades con **ALS-1**, un sistema de cultivo **completamente aislado del
ambiente exterior**. Busca cubrir las necesidades calóricas y nutricionales de una persona con la menor
cantidad de recursos y con la mínima intervención humana.

**Qué lo hace distinto:** combina un ambiente totalmente aislado, **aeroponía vertical** (más plantas por
espacio) y plántulas ***in vitro* libres de patógenos con micorrizas**, dentro de un modelo de economía
circular donde la solución nutritiva se recircula.

<table>
<tr>
<td width="40%" align="center"><img src="assets/als1_gabinete.jpg" alt="Cápsula hermética hexagonal del ALS-1"><br><sub>Cápsula de confinamiento hermética</sub></td>
<td width="22%" align="center"><img src="assets/als1_interior.jpg" alt="Corte interior con la torre de cultivo"><br><sub>Interior: torre de cultivo</sub></td>
<td width="38%" align="center"><img src="assets/als1_torre_aeroponica.jpg" alt="Torre aeropónica"><br><sub>Torre aeropónica independiente</sub></td>
</tr>
</table>

**Cultivo de estudio:** lechuga (*Lactuca sativa*); el arroz (*Oryza sativa*) aparece en la investigación preliminar.
**Palabras clave:** microclima, biotecnología, automatización, inocuidad alimentaria, biología espacial.

## Galería de renders

Renders del diseño en SolidWorks (los originales están en [`SOLIDWORKS_HEX/RENDERS`](AUTOMATIZACIÓN/ESTRUCTURA/SOLIDWORKS_HEX/RENDERS)).

<table>
<tr>
<td width="33%" align="center"><img src="assets/renders/als1_capsula_exterior.jpg" alt="Render de la cápsula hexagonal hermética del ALS-1"><br><sub><b>Cápsula hexagonal hermética</b></sub></td>
<td width="33%" align="center"><img src="assets/renders/als1_corte_frontal_torres.jpg" alt="Corte frontal del ALS-1 con la torre central y torres laterales"><br><sub><b>Corte frontal:</b> torre central y torres laterales independientes</sub></td>
<td width="33%" align="center"><img src="assets/renders/als1_corte_frontal_torre_central.jpg" alt="Corte frontal de la torre aeropónica central y su reservorio"><br><sub><b>Torre central</b> con canastas alternadas sobre el reservorio</sub></td>
</tr>
<tr>
<td align="center"><img src="assets/renders/torre_aeroponica_exterior.jpg" alt="Torre aeropónica hexagonal sobre su reservorio"><br><sub><b>Torre aeropónica</b> sobre su base hexagonal</sub></td>
<td align="center"><img src="assets/renders/torre_aeroponica_corte_detalle.jpg" alt="Corte de un módulo: distribuidor de agua y canastas"><br><sub><b>Detalle de un módulo:</b> distribuidor de solución y canastas inclinadas</sub></td>
<td align="center"><img src="assets/renders/reservorio_hexagonal.jpg" alt="Reservorio hexagonal con tapa perforada para tuberías y sensores"><br><sub><b>Reservorio</b> con tapa perforada para tuberías y sensores</sub></td>
</tr>
</table>

## Arquitectura del sistema

| Subsistema | Descripción |
|---|---|
| **Cápsula hermética** | Prisma hexagonal con cierre hermético; para el aislamiento térmico se propuso lámina de aluminio con fibra |
| **Torres aeropónicas modulares** | Tubo hexagonal de módulos apilables con canastas (net cups de 2″) inclinadas y un distribuidor perforado arriba; hay ensamblajes de 2, 6 y 8 módulos |
| **Reservorio** | Prisma hexagonal con tapa perforada, oxigenación, válvulas solenoide de entrada y salida y filtro UV |
| **Bomba y riego** | Recirculación de la solución nutritiva; la bomba (≈ 1,5 m de altura) limita la altura del módulo. Se evaluaron micro-aspersores y nebulizadores |
| **Iluminación** | Cintas LED RGB y rojo-azul; la literatura consultada sugiere una relación rojo:azul de ≈ 3:1 |
| **Control de clima** | Ventiladores y pantallas térmicas, calefacción infrarroja y de aire, enfriamiento con placas de aluminio y celdas Peltier, humidificación por nebulizadores |
| **Sensores en tiempo real** | Solución nutritiva: temperatura, pH, conductividad eléctrica, nivel y flujo. Aire interior: temperatura, humedad y CO₂. Energía: sensor de corriente |
| **Cómputo y control** | Raspberry Pi 4 (alternativas: Arduino Mega 2560, ESP32), módulo de relés y pantalla LCD; dosificación de pH con 2 bombas peristálticas (ácido/base) |
| **Interfaz y alertas** | Panel web accesible por internet, con indicadores y gráficos, y alertas por correo cuando una medición sale de rango |

Los requerimientos completos de automatización están en
[`Identificación de necesidades de AUTOMATIZACIÓN.docx`](AUTOMATIZACIÓN/Identificación%20de%20necesidades%20de%20AUTOMATIZACIÓN.docx).

## Datos técnicos

**Agua y reservorio**
- Una planta consume ≈ 10,5 L, así que 24 plantas por módulo ≈ **252 L** (273 L con margen).
- El borrador de paper describe un reservorio hexagonal de **240 mm de lado × 200 mm de altura (≈ 30 L)**. Una nota anterior planteaba uno rectangular de 275 L: es un punto aún por definir.

**Condiciones objetivo de la lechuga** ([`Datos conceptuales Fase 1`](BIOLOGÍA/LECHUGA/Datos%20conceptuales%20Fase%201%20-%20Biología.pdf))

| Variable | Valor |
|---|---|
| Temperatura del sistema / ambiente | 25 °C / 24 °C día y 19 °C noche |
| pH | 7 |
| Conductividad eléctrica | 0,8–1,5 al inicio, 1,8 al final |
| Oxígeno disuelto | ≈ 7 mg/L |
| CO₂ | ≈ 1 500 ppm con luz |
| Humedad relativa | 50–70 % |
| Sólidos totales en agua | < 250 ppm |
| Temperatura radicular | 13–30 °C |

**Costos estimados**

| Concepto | Estimación | Archivo |
|---|---|---|
| Estructura, 8 módulos (impresión 3D, acrílico, otros) | US$ 404,34 · ₡ 251 518 | [`MATERIALES Y COSTOS DE ESTRUCTURA`](AUTOMATIZACIÓN/ESTRUCTURA/MATERIALES%20Y%20COSTOS%20DE%20ESTRUCTURA%20%28impresión%203D%29.xlsx) |
| Estructura, 3 módulos | US$ 199,03 · ₡ 123 807 | ídem |
| Electrónica, total nuevo | US$ 715,68 · ₡ 458 158 | [`LISTA DE COMPONENTES Y COSTOS`](AUTOMATIZACIÓN/ELECTRÓNICA/LISTA%20DE%20COMPONENTES%20Y%20COSTOS.xlsx) |
| Electrónica, descontando lo ya disponible | US$ 284,71 · ₡ 182 262 | ídem |

**Selección de sensores (trade studies):** para el nivel de agua resultó mejor puntuado el sensor fotoeléctrico
DFRobot Gravity (93,5 %); para CO₂ se comparó el MG-811 contra el MQ-135 y el SCD30.

**Biotecnología:** protocolo de cultivo *in vitro* de lechuga y pruebas con hongos micorrícicos arbusculares
(*Rhizophagus irregularis*, *Funneliformis mosseae*) para mejorar resistencia y nutrición.
Ver [`BIOLOGÍA/`](BIOLOGÍA).

## Electrónica y código

Código de prueba de sensores en [`Códigos Sensores`](AUTOMATIZACIÓN/ELECTRÓNICA/Códigos%20Sensores):

| Carpeta / archivo | Plataforma | Qué hace |
|---|---|---|
| `DHT/DHT.py` | Raspberry Pi, Python | Lee un DHT22 (temperatura y humedad) cada segundo |
| `DHT/DHT_Telegram.py` | Raspberry Pi, Python | Registra datos en CSV y avisa por Telegram si la humedad supera 60 %. Requiere tu propio token de bot (el original se retiró) |
| `Nivel - HY-SRF05/` | Raspberry Pi y Arduino | Nivel de agua por ultrasonido: scripts de Python y tres iteraciones de sketch (`ultrasonico_nivel_final` es la más avanzada) |
| `CO2/Sensor C02/` | — | Información de calibración del MG-811 y estudio comparativo |

## Estructura del repositorio

```
BIODOMO/
├── assets/                    imágenes del README y renders web
├── docs/
│   ├── IAC-2022/              paper y presentación del IAC 2022
│   └── REPORTE_PARA_README.md reporte de documentación
├── AUTOMATIZACIÓN/
│   ├── ELECTRÓNICA/           lista de componentes y costos, código de sensores
│   └── ESTRUCTURA/            costos, lista de compras y SOLIDWORKS_HEX
│       └── SOLIDWORKS_HEX/    MÓDULOS (V0–V8), ENSAMBLAJES, COSMÉTICOS, BASE GIRATORIA, RENDERS
├── BIOLOGÍA/                  LECHUGA (in vitro, micorrizas, datos) y ARROZ
├── INVESTIGACIÓN MODELO/      avances de la semana 2
├── COMPETENCIAS/              resumen IAC aceptado, respuestas Moon Village
├── COMUNICACIÓN/              estrategia de redes, plantillas, minuta
├── DISEÑO - REDES/            marca, afiche, renders y publicaciones en redes
└── PRESENTACIONES VIEJAS/     propuestas de 2021
```

Los archivos `.SLDPRT` y `.SLDASM` requieren **SolidWorks**; GitHub no los previsualiza, por eso se incluyen renders.
El detalle de cada carpeta está en [`docs/REPORTE_PARA_README.md`](docs/REPORTE_PARA_README.md).

## Línea de tiempo

| Etapa | Qué pasó | Dónde verlo |
|---|---|---|
| **2021 · fase inicial** | Primera propuesta: estructura modular en PETG (14,5 × 135 cm) y propuesta de experimento aeropónico vs. hidropónico con la Escuela de Biología | [`PRESENTACIONES VIEJAS`](PRESENTACIONES%20VIEJAS) |
| **Investigación del modelo** | Decisiones sobre módulos, reservorio, aspersores, iluminación, CO₂ y control de clima | [`INVESTIGACIÓN MODELO`](INVESTIGACIÓN%20MODELO) |
| **Iteración del módulo** | Nueve versiones del módulo hexagonal (V0 a V8) y variantes superior e inferior | [`MÓDULOS`](AUTOMATIZACIÓN/ESTRUCTURA/SOLIDWORKS_HEX/MÓDULOS) |
| **Ensamblajes** | Torre aeropónica, conjuntos de 2, 6 y 8 módulos y reservorio completo | [`ENSAMBLAJES`](AUTOMATIZACIÓN/ESTRUCTURA/SOLIDWORKS_HEX/ENSAMBLAJES) |
| **Automatización** | Requerimientos actualizados (de 4 a 2 bombas peristálticas) y selección de sensores | [`AUTOMATIZACIÓN`](AUTOMATIZACIÓN) |
| **2022 · IAC París** | Resumen aceptado, paper y presentación | [`docs/IAC-2022`](docs/IAC-2022) |
| **2022 · difusión** | Plan de redes y publicaciones de junio a agosto | [`DISEÑO - REDES`](DISEÑO%20-%20REDES) |

> El historial de commits sigue este orden lógico, pero las fechas de git son las de la subida al repositorio, no las de creación original.

## Publicación

> **Biodomo Project: An automated aeroponic hermetically contained system to grow crops under harsh
> environmental conditions.**
> 73rd International Astronautical Congress (IAC), París, Francia, 18–22 de septiembre de 2022.
> Paper IAC-22,E2,3-GTS.4,2,x70333.

| Documento | Archivo |
|---|---|
| Paper (13 páginas) | [`docs/IAC-2022/IAC-22_E2.3-GTS.4.2_x70333_paper.pdf`](docs/IAC-2022/IAC-22_E2.3-GTS.4.2_x70333_paper.pdf) |
| Presentación | [`docs/IAC-2022/IAC-22_E2.3-GTS.4.2_x70333_presentacion.pptx`](docs/IAC-2022/IAC-22_E2.3-GTS.4.2_x70333_presentacion.pptx) |
| Resumen aceptado | [`COMPETENCIAS/IAC - Abstact aceptado.pdf`](COMPETENCIAS/IAC%20-%20Abstact%20aceptado.pdf) |

El paper es © 2022 International Astronautical Federation (IAF), todos los derechos reservados.

El proyecto también se postuló a **Moon Village** (PromoMoon Initiative), categoría «Production technology of
food for the astronauts on the Moon»; ver [`COMPETENCIAS`](COMPETENCIAS).

## Equipo

Proyecto multidisciplinario de estudiantes de **Ingeniería en Biotecnología, Ingeniería Mecatrónica,
Ingeniería Electrónica e Ingeniería en Diseño Industrial** del Tecnológico de Costa Rica, con
**Ciencias de la Comunicación Colectiva** de la Universidad de Costa Rica, como parte de
**TECSpace**, la comunidad de investigación espacial dirigida por estudiantes del TEC. La lista
completa de autores y afiliaciones está en el paper.

## Próximos pasos (según el paper)

ALS-1 está en etapa de diseño, desarrollo y optimización: todavía no hay datos de cosecha ni de rendimiento.
Antes de los primeros experimentos falta:

- [ ] Definir los requerimientos de energía y diseñar los circuitos de potencia
- [ ] Una PCB que integre todos los componentes electrónicos
- [ ] Simulaciones CAE de transferencia de calor y resistencia mecánica de las estructuras
- [ ] Plan detallado de fabricación y ensamble de la cápsula de confinamiento
- [ ] Investigación de la microbiota de *Lactuca sativa* y pruebas de optimización de variables de producción
- [ ] Pruebas in vitro del medio ideal de cultivo y pruebas de cultivo de hongos micorrícicos (AMF)

## Notas sobre el contenido

Para publicar este repositorio se dejaron fuera, a propósito: listas de contactos (datos personales),
artículos y libros de terceros usados como referencia (se citan en el paper), fotografías y un modelo 3D
cuya licencia no está confirmada, y comentarios de evaluación sobre otros postulantes. El token de un bot
de Telegram que estaba en el código de prueba fue retirado.

Este repositorio aún no declara una **licencia**; hasta que TECSpace defina una, consulta antes de reutilizar el material.

---

<div align="center"><sub>TECSpace · Instituto Tecnológico de Costa Rica</sub></div>
