# Reporte de documentación de BIODOMO — insumo para redactar el README

> **Para quien redacte el README (Opus):** este reporte resume todo lo que contiene el repositorio, con rutas exactas, para que el README pueda enlazar y mostrar los recursos sin explorar las carpetas. Todo dato de aquí sale de un archivo del repo (se cita la ruta). Lo que es **inferencia** o **inconsistencia** está marcado como tal. No inventes cifras que no estén aquí; si falta un dato, déjalo fuera o márcalo como pendiente.
> Escribe siempre en **español**. El README actual (en la raíz) ya tiene cabecera, resumen, tabla de subsistemas, publicación, equipo y próximos pasos: **conserva su tono y su portada**, y amplíalo con las secciones de este reporte.

---

## 1. Ficha rápida (hechos verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | **BIODOMO** — prototipo **ALS-1** | README / paper IAC |
| Qué es | Sistema aeropónico hermético y automatizado para cultivar en condiciones extremas | README |
| Organización | **TECSpace**, comunidad estudiantil de investigación espacial del Tecnológico de Costa Rica (TEC) | README |
| Disciplinas | Biotecnología, Mecatrónica, Electrónica, Diseño Industrial (TEC) + Comunicación Colectiva (UCR) | README |
| Cultivo de estudio | Lechuga (*Lactuca sativa*); el arroz (*Oryza sativa*) aparece en investigación preliminar | `BIOLOGÍA/`, `INVESTIGACIÓN MODELO/` |
| Publicación | 73.º IAC, París, 18–22 sep 2022, sesión E2.3 GTS.4.2, paper `IAC-22,E2,3-GTS.4.2,x70333` | `docs/IAC-2022/` |
| Otra postulación | Moon Village (PromoMoon Initiative), categoría «Production technology of food for the astronauts on the Moon» | `COMPETENCIAS/` |
| Estado | Diseño, desarrollo y optimización (sin experimentos de cultivo aún, según el paper) | README |

**Qué lo hace distinto** (de `COMPETENCIAS/Moon Village - Respuestas enviadas.pdf`): ambiente totalmente aislado + aeroponía vertical (más densidad de plantas) + plántulas *in vitro* libres de patógenos con micorrizas; modelo de economía circular por recirculación de nutrientes.

---

## 2. Recursos visuales — **úsalos en el README**

Copias optimizadas para web en `assets/renders/` (los originales de SolidWorks siguen en `AUTOMATIZACIÓN/ESTRUCTURA/SOLIDWORKS_HEX/RENDERS/`). Ya existen además `assets/logo_biodomo.png` y `assets/als1_gabinete.jpg`, `als1_interior.jpg`, `als1_torre_aeroponica.jpg` (usadas en el README actual).

| Archivo (`assets/renders/…`) | Qué se ve (observado) | Dónde usarlo | Texto alternativo sugerido |
|---|---|---|---|
| `als1_capsula_exterior.jpg` | Cápsula hexagonal alta, paneles oscuros con marco gris y tapa superior hexagonal; ensamblaje completo cerrado | **Imagen principal de la sección «Diseño»** | «Render de la cápsula hexagonal hermética del ALS-1» |
| `als1_corte_frontal_torres.jpg` | Corte frontal: torre central blanca con canastas a ambos lados, dos torres negras laterales con canastas, reservorio en la base y plafón superior | «Arquitectura»: muestra **varias torres independientes** dentro de la cápsula | «Corte frontal del ALS-1 con la torre central y torres laterales» |
| `als1_corte_frontal_torre_central.jpg` | Corte frontal de la torre central con canastas alternadas (1–2 por nivel) sobre el reservorio | Junto a la anterior, galería de dos columnas | «Corte frontal de la torre aeropónica central y su reservorio» |
| `torre_aeroponica_exterior.jpg` | Torre blanca hexagonal con canastas negras en espiral sobre una base/reservorio hexagonal negro | «Torre aeropónica» | «Torre aeropónica hexagonal sobre su reservorio» |
| `torre_aeroponica_corte_detalle.jpg` | Detalle interno: distribuidor perforado con rosca superior (entrada de solución), repisa con canastas inclinadas | «Cómo se distribuye la solución nutritiva» | «Corte de un módulo: distribuidor de agua y canastas» |
| `reservorio_hexagonal.jpg` | Prisma hexagonal con tapa negra perforada: hueco hexagonal central y fila de orificios menores (puertos de tubería/sensores) | «Reservorio» | «Reservorio hexagonal con tapa perforada para tuberías y sensores» |

**Otros visuales aprovechables** (no están en `assets/`; enlázalos por ruta):
- `DISEÑO - REDES/MARCA/` — logo (`LOGO.svg`) y variantes.
- `DISEÑO - REDES/RENDERS/` — renders de marca (`Untitled Project 11…15.png`) y `Renders.mp4` (GitHub no lo reproduce en el README; enlazar al archivo).
- `DISEÑO - REDES/OTROS/AFICHE.pdf` y `Presentacion.pdf` (42 MB) — afiche y presentación institucional.
- `DISEÑO - REDES/REDES/Página Oficial/{INSTA,FACEBOOK,TWITTER}/` — publicaciones reales (29/06–03/08/2022); útiles para «Comunidad y difusión».

> Maquetado sugerido: tabla HTML de 2–3 columnas (como la del README actual) para las vistas de la torre y galería de dos columnas para los cortes frontales.

---

## 3. Historia y evolución del proyecto

La carpeta de origen **no tenía historial real** (sin `.git`; todas las fechas de archivo eran del día de la copia). Se reconstruyó el orden lógico por nombres y contenido, y se reflejó en los commits de la rama `feat/add-project-archive` (un commit por versión de módulo). **Aclara en el README que las fechas de commit son de la subida, no de la creación original.**

1. **Fase inicial (S2-2021)** — `PRESENTACIONES VIEJAS/`
   - `Biodomo - Presentación S2-2021.pptx`: objetivo «sistema de cultivo aeropónico automatizado aislado del ambiente externo». Estructura modular en **PETG**, **14,5 cm × 135 cm**; piezas: tapa 78 g, distribuidor de agua 169 g, módulo 384 g, unión con reservorio 158 g (**789 g** por conjunto; 1 kg de PETG ≈ ₡24 500; 3 canastas ≈ ₡710). Propuesta a VIESA (Escuela de Biología): comparar productividad aeropónica vs. hidropónica, 3 tratamientos durante 16 semanas.
   - `Biodomo Presentación Jason.pptx` y `BIODOME.pdf`: planeamiento de fase inicial, metas corto/largo plazo.
   - `Identificación de necesidades de AUTOMATIZACIÓN.docx` (**versión vieja**: 4 bombas peristálticas —ácido, base, nutriente A y B—, relés para luces/extractor/humidificador, control PID del VPD).
2. **Investigación del modelo** — `INVESTIGACIÓN MODELO/Avances semana 2/` (decisiones, ver §5).
3. **Iteración de módulos** — `MÓDULOS/MODULOS_VERSIONES_VIEJAS/` **V0 → V8** (+ `MODULO_V6 - Copy`), luego `MÓDULOS/MODULO_V6.SLDPRT` vigente, variantes `MODULO_TOP_V1` / `MODULO_BOTTOM_V1` y `TAPA_TORRE`. *(No hay notas que expliquen qué cambió entre versiones; no lo inventes: basta decir «nueve iteraciones del módulo hexagonal».)*
4. **Ensamblajes** — torre aeropónica, 2 / 6 / 8 módulos, reservorio completo.
5. **Automatización y electrónica** — necesidades **actualizadas** (2 bombas peristálticas ácido/base, temporizadores, alertas por correo, medición de energía, interfaz web) + selección de sensores con *trade studies*.
6. **IAC 2022 (París)** — resumen aceptado, paper y presentación.
7. **Comunicación** — plan de redes y publicaciones jun–ago 2022 (agradecimientos a donantes, conversatorio, simposio).

---

## 4. Arquitectura del sistema

| Subsistema | Descripción | Evidencia |
|---|---|---|
| **Cápsula hermética** | Prisma hexagonal con cierre hermético «como caja al vacío»; aislamiento térmico propuesto: lámina de aluminio con fibra | `Avance Automatización_.docx`, renders |
| **Torres aeropónicas modulares** | Tubo hexagonal de módulos apilables; canastas (net cups 2″) inclinadas; distribuidor perforado arriba con entrada roscada; ensamblajes de 2, 6 y 8 módulos | `ENSAMBLAJES/`, `Lista de compras IIS 2022.xlsx` |
| **Reservorio** | Prisma hexagonal **lado 240 mm × altura 200 mm = 29,99 L** (borrador de paper), tapa de vidrio perforada, oxigenación, válvulas solenoide de entrada/salida y filtro UV | `Reservorio - Paper.docx` |
| **Bomba y riego** | Bomba de fuente (≈ **1,5 m** de altura → limita la altura del módulo); micro-aspersores/nebulizadores evaluados; riego intermitente | `Avance Automatización_.docx`, `Distribución Nutrientes - Aspersores.docx` |
| **Iluminación** | Cintas LED RGB y rojo-azul (4:1); literatura: R:B ≈ 3:1 (80/20) | `Investigación Iluminación…docx`, `LISTA DE COMPONENTES Y COSTOS.xlsx` |
| **Control de clima** | Ventiladores + pantallas térmicas; calefacción infrarroja y de aire; enfriamiento con placas de aluminio + celdas Peltier; humidificación por nebulizadores | `Avance Automatización_.docx` |
| **Sensores** | Agua: pH, CE, temperatura (DS18B20), nivel, flujo (YF-S201). Aire: T/HR (DHT22), CO₂ (MG-811; alternativas SCD30 / MQ-135). Energía: SCT-013 + ADS1115 | `LISTA DE COMPONENTES Y COSTOS.xlsx` |
| **Cómputo** | Raspberry Pi 4 (4 GB); Arduino Mega 2560 y ESP32 como alternativas; LCD 20×4; módulo de 4 relés | ídem |
| **Dosificación de pH** | 2 bombas peristálticas digitales (ácido/base) | `Identificación de necesidades…docx` |
| **Interfaz y alertas** | Panel web accesible desde internet; alertas por correo (y prueba con bot de Telegram si HR > 60 %) | ídem, `DHT_Telegram.py` |

**Requerimientos de automatización vigentes** (`AUTOMATIZACIÓN/Identificación de necesidades de AUTOMATIZACIÓN.docx`): medir agua (pH, CE, temperatura, nivel, flujo) y aire (T, HR, VPD, CO₂); temporizadores de luz y bomba; dos bombas peristálticas para corregir pH; alertas por correo fuera de rango; medir consumo eléctrico para costos operativos; interfaz web con indicadores y gráficos.

---

## 5. Decisiones de diseño y datos técnicos útiles

- **Modularidad:** primer prototipo de un solo módulo; su altura = capacidad de la bomba − altura del reservorio. Altura máxima de arroz considerada: 90–120 cm.
- **Agua:** 1 kg de arroz ≈ 5 000 L; 1 planta ≈ 10,5 L → **24 plantas por módulo ≈ 252 L** (273 L con margen). Un borrador planteaba reservorio rectangular de **275 L**; el borrador de paper posterior habla de un reservorio hexagonal de ~30 L. ⚠️ **Inconsistencia entre documentos: no presentes ninguno como definitivo.**
- **Costos de estructura** (`MATERIALES Y COSTOS DE ESTRUCTURA (impresión 3D).xlsx`): 8 módulos ≈ **US$404,34 / ₡251 518** (impresión 3D 270,65 + acrílico 89,07 + otros 44,62); 3 módulos ≈ **US$199,03 / ₡123 807**.
- **Costos de electrónica** (`LISTA DE COMPONENTES Y COSTOS.xlsx`, ₡640,17 por dólar): total nuevo ≈ **US$715,68 / ₡458 158**; descontando lo ya disponible ≈ **US$284,71 / ₡182 262**.
- **Lista de compras IIS 2022** (`ESTRUCTURA/Lista de compras IIS 2022.xlsx`): ≈ ₡263 804 (US$408): tubo PVC 6″, canastas 2″, sensores, bomba peristáltica, LEDs y solución hidropónica.
- **Trade studies de sensores:**
  - *Nivel de agua:* matriz ponderada (precio, facilidad, tamaño, fiabilidad, precisión, consumo, corriente). Mejor puntuado: **DFRobot Gravity fotoeléctrico** (93,5 %); el ultrasónico HY-SRF05 se probó con código propio.
  - *CO₂:* **MG-811** (≈ US$48–60) vs **MQ-135** (más barato, menos específico) vs SCD30 (CO₂+T+HR, ≈ US$92–96). Calibración: cero a ~400 ppm tras precalentar, rango mapeado hasta ~10 000 ppm.
- **Condiciones objetivo de lechuga** (`BIOLOGÍA/LECHUGA/Datos conceptuales Fase 1 - Biología.pdf`): sistema 25 °C; aire 24 °C día / 19 °C noche; CE 0,8–1,5 inicial y 1,8 final; pH 7; O₂ disuelto ~7 mg/L; CO₂ ~1 500 ppm con luz; HR 50–70 %; SDT < 250 ppm; temp. radicular 13–30 °C. *(El original escribe la CE como «mS/cm³», probable error tipográfico: usa mS/cm con cautela.)*
- **Arroz** (`BIOLOGÍA/ARROZ/Variables Montaje de experimentos.xlsx`): T ambiente 25–30 °C, CE 0–2 dS/m, pH 5,5–6,5, HR > 80 %, luz 72 µmol m⁻² s⁻¹, CO₂ 500–550 µmol/mol.
- **Biotecnología:** protocolo de cultivo *in vitro* de lechuga (medio MS con carbón activado, explantes de cotiledón), pruebas con rizobacterias y con **hongos micorrícicos arbusculares** (*Rhizophagus irregularis*, *Funneliformis mosseae*) para resistencia y nutrición.

---

## 6. Código incluido (`AUTOMATIZACIÓN/ELECTRÓNICA/Códigos Sensores/`)

| Archivo | Plataforma | Qué hace |
|---|---|---|
| `DHT/DHT.py` | Raspberry Pi, Python | Lee DHT22 (GPIO17) cada 1 s e imprime T y HR. Autoría: Francini |
| `DHT/DHT_Telegram.py` | Raspberry Pi, Python | Registra T/HR en CSV y avisa por Telegram si HR > 60 %. **Token del bot retirado**; hay que configurar uno propio. El comentario dice DHT11 pero usa DHT22 |
| `DHT/DHT_pasos.txt` | — | Pasos de instalación (apt, pip, libgpiod2, adafruit-circuitpython-dht) |
| `Nivel - HY-SRF05/sensor_de_nivel.py` | Raspberry Pi | Nivel de agua por ultrasonido (TRIG=2, ECHO=3); alerta por pin si se desvía > 0,2 cm del nivel objetivo (3 cm; sensor a 10 cm) |
| `Nivel - HY-SRF05/srf05.py` | Raspberry Pi | Ejemplo base de distancia (**sintaxis Python 2**; `gpio.cleanup()` con typo) |
| `…/ultrasonico/`, `ultrasonico_nivel/`, `ultrasonico_nivel_final/` (`.ino`) | Arduino | Tres iteraciones del sensor de nivel; `_final` es la más avanzada |
| `CO2/Sensor C02/` | — | `INFO Sensor CO2.docx` (enlaces y calibración MG-811) y `Trade Study Sensor C02.xlsx` |

---

## 7. Comunicación y marca

- `COMUNICACIÓN/Estrategia de Redes de biodomo.docx` — diagnóstico al 28 jun 2022 (perfiles IG/FB/X/LinkedIn; faltan bio, contactos visibles y LinkedIn).
- `DISEÑO - REDES/REDES/Plan de Redes Tentativo.docx` — calendario de publicaciones (IAC, simposio, agradecimientos a donantes) y pendientes (permisos TEC/CONARE, mercado, costos de manufactura en serie).
- `COMUNICACIÓN/Template Minuta.docx`, `MACHOTE CONTACTOS FORMAL.docx`, `MACHOTE INFLUENCERS Y MEDIOS.docx` — plantillas reutilizables.
- Piezas publicadas: `DISEÑO - REDES/REDES/Página Oficial/`; afiche de evento en `Página de Eventos/`.

---

## 8. Índice del directorio

```
BIODOMO/
├── README.md                          ← portada del proyecto
├── assets/                            ← imágenes para el README
│   ├── logo_biodomo.png, als1_*.jpg   (portada actual)
│   └── renders/ (6)                   ← renders web de la cápsula, torre y reservorio (§2)
├── docs/
│   ├── IAC-2022/                      ← paper (PDF) y presentación (PPTX) del IAC 2022
│   └── REPORTE_PARA_README.md         ← este reporte
├── AUTOMATIZACIÓN/
│   ├── Identificación de necesidades de AUTOMATIZACIÓN.docx   (requerimientos vigentes)
│   ├── ELECTRÓNICA/
│   │   ├── LISTA DE COMPONENTES Y COSTOS.xlsx
│   │   └── Códigos Sensores/
│   │       ├── CO2/Sensor C02/        (info MG-811 + trade study)
│   │       ├── DHT/                   (DHT.py, DHT_Telegram.py, pasos)
│   │       └── Nivel - HY-SRF05/      (Python + 3 sketches Arduino + trade study nivel/flujo)
│   └── ESTRUCTURA/
│       ├── Lista de compras IIS 2022.xlsx
│       ├── MATERIALES Y COSTOS DE ESTRUCTURA (impresión 3D).xlsx
│       └── SOLIDWORKS_HEX/
│           ├── MÓDULOS/               (MODULO_V6, TOP_V1, BOTTOM_V1, TAPA_TORRE + MODULOS_VERSIONES_VIEJAS V0–V8)
│           ├── ENSAMBLAJES/           (TORRE_AEROPÓNICA, DOS/SEIS/8_MÓDULOS, RESERVORIO_COMPLETO .SLDASM)
│           ├── COSMÉTICOS/            (Maceta, RESERVORIO, RESERVORIO_TAPA .SLDPRT)
│           ├── BASE GIRATORIA/        (plato giratorio DIANSA 245×245 mm: .SLDPRT + imagen)
│           └── RENDERS/               (6 renders originales)
├── BIOLOGÍA/
│   ├── LECHUGA/                       (Lactuca sativa, cultivo in vitro, micorrizas, datos conceptuales fase 1)
│   └── ARROZ/                         (variables de montaje de experimentos)
├── INVESTIGACIÓN MODELO/Avances semana 2/   (automatización, aspersores, iluminación, CO₂, reservorio)
├── COMPETENCIAS/                      (resumen IAC aceptado; respuestas Moon Village)
├── COMUNICACIÓN/                      (estrategia de redes, plantillas, minuta)
├── DISEÑO - REDES/
│   ├── MARCA/                         (logo)
│   ├── OTROS/                         (afiche, presentación institucional)
│   ├── RENDERS/                       (renders de marca + Renders.mp4)
│   └── REDES/                         (plan de redes; publicaciones: INSTA 34, FACEBOOK 15, TWITTER 17; eventos 7)
└── PRESENTACIONES VIEJAS/             (propuestas 2021 y versión previa de necesidades)
```

Total ≈ 200 archivos. **Formatos:** `.SLDPRT/.SLDASM` requieren SolidWorks y GitHub no los previsualiza (por eso están los renders); `.docx/.xlsx` se descargan.

---

## 9. Lo que NO se subió (y por qué) — menciónalo en una nota del README

| Excluido | Motivo |
|---|---|
| `COMUNICACIÓN/CONTACTOS *.xlsx/.docx`, `INFLUENCERS.docx`, `MEDIOS.docx` | Datos personales/contactos de terceros en repo público |
| `PAPER-PRESENTACIÓN IAC 2022/` completa (Referencias Bibliográficas, Referencias de papers y duplicados del paper) | Artículos y un libro de terceros con derechos de autor (se citan por DOI, no se redistribuyen); el paper y la presentación ya están en `docs/IAC-2022/` (© IAF) |
| `FOTOS IAC/` (4 JPG de 14–17 MB, nombres tipo Flickr) | Procedencia/licencia sin confirmar |
| `COMPETENCIAS/Moon Village - Retroalimentación.pdf` | Compila comentarios sobre otros postulantes |
| `COSMÉTICOS/LettuceBibb_v1_L2…` (OBJ/STL/MTL de lechuga) | Modelo 3D de terceros, licencia desconocida (~22 MB) |
| `SOLIDWORKS_HEX/REFERENCIAS/` (capturas de Aerospring) | Capturas de un producto comercial |
| `desktop.ini` | Basura del sistema |
| Token del bot de Telegram en `DHT_Telegram.py` | **Secreto**: se reemplazó por marcador. Recomendación: revocarlo en @BotFather si seguía activo |

---

## 10. Advertencias para el redactor

1. **No afirmes resultados experimentales**: no hay datos de cosecha ni de rendimiento en el repo; el proyecto está en diseño.
2. **Equipo:** los autores están en el paper y en `COMPETENCIAS/IAC - Abstact aceptado.pdf`. En el README basta con enlazar al paper, como hace el actual (evita copiar correos personales).
3. **Terminología:** «Biodomo» (marca) y «ALS-1» (prototipo; en un nombre de render aparece «ASL-1», es un typo).
4. **Estructura sugerida del README:** portada actual → *Visión* → *Galería de renders* (§2) → *Arquitectura y subsistemas* (§4) → *Datos técnicos* (§5) → *Cómo se organiza el repositorio* (§8 resumido) → *Electrónica y código* (§6) → *Línea de tiempo* (§3) → *Publicación* → *Equipo* → *Próximos pasos* → *Licencias y exclusiones* (§9). Usa enlaces relativos; las rutas tienen espacios y tildes (codifica con `%20` o usa `<...>`).
5. **Licencia:** el repo no define ninguna; el paper es © IAF. Pregunta a TECSpace qué licencia aplicar antes de declarar una.
