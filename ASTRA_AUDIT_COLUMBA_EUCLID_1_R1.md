VERDICT: ASTRA_NEEDS_FIX | Columba-Euclid-1: A · E1 · [OBJ] | Distancia extrema e hipótesis UFD: S · E1 · [OBJ] | Método de 10 375 teselas: A · E1 · [INFRA]

# Columba-Euclid-1. Dictamen científico independiente de la ronda R1

**20 de diciembre de 2026, UTC.** Arbitraje interno Astra para `nearby-ultrafaint-resolved-galaxies` y `milky-way-satellites`. Candidato en ICRS (85,512078°, −41,443763°), 05 h 42 m 02,90 s, −41° 26′ 37,55″. Tesela WIDE 102028223. Uso «Euclid J054202.9-412637» como identificador de trabajo del [expediente R1](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2/REPORT.md). Para las búsquedas de precedentes y las pruebas de sensibilidad ya conocía la posición. No había observaciones reservadas para una prueba prospectiva.

**Recomiendo conservar el candidato y retirar la afirmación de descubrimiento confirmado.** Encontré una concentración excepcional de fuentes compactas. Recuperé los ocho FITS del archivo byte a byte, el máximo circular de Plummer (TS 67,27655) y las cuatro contrapartidas DES. Muchas imágenes puntuales se parecen a las de los controles positivos. El cielo no está vacío. Hay objetos rojos resueltos, mezclas y al menos un pico puntual brillante sin entrada MER separada. Los datos pueden incluir un sistema estelar real superpuesto a galaxias. Todavía admiten estructuras compactas extragalácticas.

La inferencia más frágil es la distancia. Recupero el máximo de 22,25 mag al cambiar únicamente la calibración de apertura. Cambiar únicamente los errores de color lo lleva a 24,00. Cambiar únicamente el criterio de detección H lo lleva a 17,65. Los dos últimos cambios son pruebas de sensibilidad. **No adoptaría ninguna de las tres distancias para el censo de satélites.** La significación frente a un campo uniforme es muy alta incluso tras muchas pruebas ideales. La probabilidad de obtener en el barrido real al menos un falso positivo tan extremo queda sin calibrar.

## 1. Qué se puede acreditar

Aplico [DISCOVERY_CLASSIFICATION_SCALE.md v1.0, apartados 1 y 2](../../DISCOVERY_CLASSIFICATION_SCALE.md), cerrada el 14 de diciembre. Las etiquetas califican las proposiciones de la primera columna. E1 deja abierta su verificación. El impacto se evalúa bajo la condición de que la proposición resulte cierta. El alcance literal del «100 %» queda impugnado y se excluye de la proposición metodológica que sigue.

| Proposición sometida a prueba | Calificación | Ancla, razón y condición de revisión |
|---|---|---|
| Columba sería una asociación estelar compacta individual, hasta ahora sin identificación como sistema, en la posición indicada. | **A · E1 · [OBJ]** | Su impacto sería comparable al de la medición Euclid–CTIO de la escala por la geometría reutilizable y la lista de blancos para seguimiento propio. La identificación común requiere resolver las mezclas, distinguir la asociación de un rival extragaláctico compacto con controles comparables y cerrar la prioridad. La falta de una población a distancia común o una identificación anterior del sistema invalidarían la frase. |
| A unos 282 kpc, con radio de unos 11 pc y luminosidad del orden de M_V = −1, sería una galaxia ultradébil del halo extremo. | **S · E1 · [OBJ]** | Mantengo S solo para esa conjunción física. Sería un caso de referencia para contrastar qué halos albergan poblaciones de luminosidad ínfima y dónde queda la frontera cúmulo/galaxia a mayor distancia que [Eridanus VI, 211 kpc](https://arxiv.org/abs/2612.10813). Es el tipo de caso extremo reutilizable del apartado 1.1. Una mera distancia grande o un cúmulo ordinario no satisfacen esa proposición. Una secuencia profunda incompatible o una distancia extragaláctica la derribarían. |
| El método de selección en 10 375 teselas archivadas sería transferible y recuperaría sistemas reales en campos difíciles con contaminación medible. | **A · E1 · [INFRA]** | Comparable con los lotes Euclid y las recuperaciones Rubin/Fink de la escala. El problema es la generalización de la selección. Se verifican el cálculo sobre caché y tres positivos. Faltan una muestra reservada, denominadores por objeto y área, falsos positivos y una comparación controlada de los cambios. La versión «136 sistemas distintos, ciego y 100 % de todo DR1» debe retirarse. |

El grado de cada conjunción sigue su componente imprescindible menos probado. La reproducción numérica local es sólida. La imagen DECam vuelve a detectar luz en posiciones concretas, pero no verifica por sí sola el cúmulo de 18, su distancia o la naturaleza galáctica. El autoclasificador del paquete y sus pruebas lógicas carecen de autoridad para sustituir estos criterios. No hay validación externa de Columba ni confirmación física. Tampoco hay razón para descartar el exceso como artefacto de cálculo.

## 2. Procedencia y autenticidad de las imágenes

Hice dos recorridos independientes. Regeneré R1 sin consultas de red en copias temporales. Por separado consulté el [TAP de ESA](https://eas.esac.esa.int/tap-server/tap) y el [servicio de recortes](https://eas.esac.esa.int/sas-cutout/cutout), leí los nuevos FITS con Astropy y medí sobre ellos. La consulta base para obtener los nombres de producto fue

```sql
SELECT tile_index, ra, dec, processing_mode, filter_name, file_path, file_name
FROM dr1.mosaic_product
WHERE category='SCIENCE' AND file_name LIKE 'EUC_MER_BGSUB-MOSAIC-%'
AND tile_index IN (102028223,102036729,102021940,102037979)
```

Seleccioné los productos MER WIDE DR1/R2 con la banda indicada, `INSTRUMENT=EUCLID`, `TAPCLIENT=ASTROQUERY`, `FILEPATH=file_path/file_name` y `POS=CIRCLE,RA,Dec,radio_en_grados` con seis decimales. Los centros y radios de petición fueron Columba (85,512049°, −41,443649°, 45″), Fornax 7 (38,824400°, −33,956700°, 35″), Eridanus V (28,862300°, −47,710500°, 35″) y Eridanus VI (65,102580°, −32,830950°, 32″), en el orden de las teselas de la consulta. La semilla de Columba está a 0,42″ del centro ajustado. El octavo archivo procede de [Legacy DR10, recorte griz exacto](https://www.legacysurvey.org/viewer/fits-cutout?ra=85.512049&dec=-41.443649&size=240&layer=ls-dr10&pixscale=0.262&bands=griz). DES DR2 en VizieR es el segundo catálogo fotométrico.

**8/8 coincidencias de SHA-256 completo, cabeceras y datos.** Los once planos de imagen son distintos. Son mosaicos de ciencia procesados con sustracción de fondo y una coadición óptica. Aquí «raw» designa la lectura directa de los píxeles de los mosaicos. No se verificaron exposiciones de detector ni su procesamiento previo. Los mosaicos NISP están remuestreados a la malla VIS. La escala de píxel no mide la resolución.

| Producto | Dimensiones en memoria | MAGZERO | CRVAL1 / 2 (°) | CRPIX1 / 2 | SHA-256, prefijo |
| --- | --- | --- | --- | --- | --- |
| Columba I | 901 × 902 | 24,5 | 85.4633381 / -41.5 | 1766.0 / -1577.0 | `c4aa7a612093330f` |
| Columba Y | 901 × 902 | 29,8 | 85.4633381 / -41.5 | 1766.0 / -1577.0 | `c3cc2baabadba5a9` |
| Columba J | 901 × 902 | 30,1 | 85.4633381 / -41.5 | 1766.0 / -1577.0 | `aebd8185961fd4fd` |
| Columba H | 901 × 902 | 30,0 | 85.4633381 / -41.5 | 1766.0 / -1577.0 | `b564ba845eb01ada` |
| Fornax 7 I | 702 × 702 | 24,5 | 38.9741607 / -34.0 | -4120.0 / -1204.0 | `66c4e0031dc4f5be` |
| Eridanus V I | 704 × 703 | 24,5 | 28.5924441 / -47.5 | 6889.0 / 7942.0 | `a640e238594fa7d2` |
| Eridanus VI I | 641 × 641 | 24,5 | 65.2128976 / -33.0 | -3016.0 / -5763.0 | `182f66aa40c9293d` |
| Legacy griz | 4 × 240 × 240 | ausente | 85.512049 / -41.443649 | 120.5 / 120.5 | `8d83e643d488be1e` |

Cabeceras TAN con términos cruzados nulos. En grados/píxel, las diagonales CD son (−2,777777777778 × 10⁻⁵, +2,777777777778 × 10⁻⁵) en los siete productos ESA y (−7,27777777777778 × 10⁻⁵, +7,27777777777778 × 10⁻⁵) en Legacy. Corresponden a 0,100 y 0,262″/píxel. CRPIX se expresa en convención FITS y puede estar fuera del recorte. VIS usa ADU/s y NISP electrones/s. El cubo carece de MAGZERO y BUNIT. Para él usé la convención [Legacy de nanomaggies](https://www.legacysurvey.org/dr10/description/) con cero AB 22,5. El cubo ampliado a 900 píxeles para estimar la PSF difiere en el centro del recorte pequeño en un máximo de 6,20 × 10⁻⁶ en unidades del mapa. La comparación byte a byte usa tamaños idénticos.

En `dr1.mer_catalogue_wide_survey` recuperé 4 771 registros de la tesela en 85,45° ≤ α ≤ 85,58°, −41,50° ≤ δ ≤ −41,39°, incluidos 344 con `spurious_flag=1`. Coinciden los 2 920 registros del CSV congelado, identificador y todas las columnas exportadas, dentro de la extracción mayor. Dentro de 12″ hay 34 entradas, incluidas 33 con indicador de espurio nulo. Conservo también la marcada, ID 33. Las tablas de los apéndices usan IDs propios, por radio creciente, y el `object_id` íntegro.

## 3. Precedencia y significado de «cielo vacío»

Busqué por posición a 60″ y hasta 180″ donde había cobertura, y por nombre, tesela, formas decimales y sexagesimales. Distingo las fuentes sueltas, los sistemas publicados y la posible identificación nueva de una asociación. **No identifiqué una publicación previa inequívoca del sistema en el material comprobado. La prioridad queda provisional.** El JSON de R1 no se usó como prueba de ausencia.

### 3.1 SkyDex

Consulté el [árbol público fijado por SHA](https://github.com/macrogrants/skydex/tree/cc01c0cae106944bd69d41fee9d3b1d4c1f6678b/findings), cotejé la raíz Git y enumeré [los PR abiertos](https://github.com/macrogrants/skydex/pulls?q=is%3Apr+is%3Aopen) por API, con lectura de sus cabeceras Git. Foto de las 05:11 UTC. El inventario completo de `main` contenía 28 925 rutas, 24 345 archivos, **1 866/1 866** `findings/*.md` directos, **14 808/14 808** archivos bajo `findings/code/`. Incluí los propios, con 82 fichas directas que mencionan a Belzedar94 en el texto completo. Verifiqué cada SHA de las 47 cabeceras de PR, sus árboles, títulos y cuerpos. Aportaron 399 contenidos distintos adicionales. Total después de deduplicar por Git, 23 710 blobs y 580 226 486 bytes.

Quedaron incluidos los PR 2176, 2304, 2376, 2401, 2407, 2482, 2510, todos del 2547 al 2585, y 2588. El examen por contenido incluyó texto de PDF extraíble, código y tablas. Busqué pares decimales en una ventana de ±180 bytes con preselección rectangular y distancia aproximada inferior a 181″, variantes 05 h 41–42 m y −41° 23–29′ y nombres. No apareció ninguna coincidencia identificativa.

**Actualización a las 05:53 UTC.** Volví a leer [la nueva raíz](https://github.com/macrogrants/skydex/tree/3fafd9e88a8a172279fd6bd216143b9cfa5194a8/findings) y **50/50 PR abiertos**. Salió 2588 y entraron 2589, 2592, 2593 y 2594. El árbol recursivo completo contiene 28 961 rutas, 24 375 archivos, 1 868 fichas directas (83 con mención de Belzedar94) y 14 820 archivos bajo código. Se cotejaron las 50 cabeceras, 453 contenidos distintos añadidos frente a la nueva raíz, 23 794 blobs únicos y 583 775 429 bytes en conjunto. Sin identificación del sistema en el segundo corte.

La exhaustividad se refiere al inventario y lectura de los contenidos disponibles. No cubre OCR de cada píxel, coordenadas calculadas solo al ejecutar programas, pares muy separados en prosa, comentarios de revisores o material privado.

### 3.2 Publicaciones y datos anexos

En la [API de arXiv](https://export.arxiv.org/api/query) combiné consultas de Euclid en título/resumen, `astro-ph.*`, 2025-01-01 a 2026-12-20, búsquedas temáticas de enanas, cúmulos, estrellas resueltas y bajo brillo, y nombres explícitos. El conjunto reunido contiene 686 identificadores con metadatos. Descargué **48 fuentes completas**, 43 de 2025/26 y cinco antecedentes DES/DELVE. Enumeré miembros de cada `/e-print/<id>` desde la raíz, también en subdirectorios. Busqué tablas y coordenadas en TeX. En estos 48 tar no apareció ningún miembro con extensión `.ecsv`, `.csv` o `.mrt`, incluida la raíz. Es una comprobación de esos paquetes, no una garantía de que todo artículo relevante se indexe bajo Euclid, ni de que todas las tablas publicadas estén en arXiv.

Entre las fuentes centrales están [Q1, censo de enanas](https://arxiv.org/abs/2503.15335), [Fornax 7](https://arxiv.org/e-print/2609.14535), [sistemas resueltos DR1](https://arxiv.org/e-print/2611.16025), [Eridanus VI](https://arxiv.org/e-print/2612.10813) y [campo de M81](https://arxiv.org/e-print/2612.17248). Para DES y DELVE revisé [Bechtol et al.](https://arxiv.org/abs/1503.02584), [Drlica-Wagner et al., año 2](https://arxiv.org/abs/1508.03622), [selección de satélites](https://arxiv.org/abs/1912.03302), [Cerny et al., seis compañeros](https://arxiv.org/abs/2209.12422) y [DELVE 6](https://arxiv.org/abs/2306.04690). Una petición con `J/ApJ/953/1` no devolvió un catálogo utilizable y no la cuento como cero astronómico.

Inventario de fuentes revisadas, con enlace a cada trabajo y acceso a los archivos mediante `https://arxiv.org/e-print/<id>`.

- DES y DELVE · [1503.02584](https://arxiv.org/abs/1503.02584), [1508.03622](https://arxiv.org/abs/1508.03622), [1912.03302](https://arxiv.org/abs/1912.03302), [2209.12422](https://arxiv.org/abs/2209.12422), [2306.04690](https://arxiv.org/abs/2306.04690).
- 2025 · [2501.08135](https://arxiv.org/abs/2501.08135), [2503.02919](https://arxiv.org/abs/2503.02919), [2503.15335](https://arxiv.org/abs/2503.15335), [2503.15635](https://arxiv.org/abs/2503.15635), [2503.16367](https://arxiv.org/abs/2503.16367), [2503.16637](https://arxiv.org/abs/2503.16637), [2503.22497](https://arxiv.org/abs/2503.22497), [2503.22559](https://arxiv.org/abs/2503.22559), [2506.15644](https://arxiv.org/abs/2506.15644), [2507.01942](https://arxiv.org/abs/2507.01942), [2509.10440](https://arxiv.org/abs/2509.10440), [2509.13163](https://arxiv.org/abs/2509.13163), [2510.00927](https://arxiv.org/abs/2510.00927), [2511.02988](https://arxiv.org/abs/2511.02988), [2512.15895](https://arxiv.org/abs/2512.15895), [2512.17494](https://arxiv.org/abs/2512.17494).
- 2026, enero a septiembre · [2601.11997](https://arxiv.org/abs/2601.11997), [2602.10202](https://arxiv.org/abs/2602.10202), [2604.22920](https://arxiv.org/abs/2604.22920), [2605.21342](https://arxiv.org/abs/2605.21342), [2606.02703](https://arxiv.org/abs/2606.02703), [2606.28504](https://arxiv.org/abs/2606.28504), [2607.16164](https://arxiv.org/abs/2607.16164), [2609.11328](https://arxiv.org/abs/2609.11328), [2609.14535](https://arxiv.org/abs/2609.14535).
- 2026, octubre a diciembre · [2610.07182](https://arxiv.org/abs/2610.07182), [2610.29682](https://arxiv.org/abs/2610.29682), [2610.29683](https://arxiv.org/abs/2610.29683), [2610.29686](https://arxiv.org/abs/2610.29686), [2611.10127](https://arxiv.org/abs/2611.10127), [2611.15987](https://arxiv.org/abs/2611.15987), [2611.16025](https://arxiv.org/abs/2611.16025), [2611.16510](https://arxiv.org/abs/2611.16510), [2611.16602](https://arxiv.org/abs/2611.16602), [2611.17040](https://arxiv.org/abs/2611.17040), [2611.17832](https://arxiv.org/abs/2611.17832), [2611.35120](https://arxiv.org/abs/2611.35120), [2612.04423](https://arxiv.org/abs/2612.04423), [2612.10813](https://arxiv.org/abs/2612.10813), [2612.11672](https://arxiv.org/abs/2612.11672), [2612.13301](https://arxiv.org/abs/2612.13301), [2612.13539](https://arxiv.org/abs/2612.13539), [2612.17248](https://arxiv.org/abs/2612.17248).

Entre 468 registros recopilados con seis búsquedas de [Zenodo](https://zenodo.org/search?q=Euclid%20DR1), examiné metadatos y abrí, con cotejo MD5 del depósito, los ZIP de [NGC 7793](https://zenodo.org/records/25240276) y [MAGE](https://zenodo.org/records/25252464), 86 y 79 miembros, y los comprimidos de [ESO 245-G005](https://zenodo.org/records/25301141) y [M81-dwS1](https://zenodo.org/records/25407105), 13 y 71 miembros. Incluí CSV, textos y FITS, también entradas gzip internas, con revisión de centros WCS y pares de columnas reconocibles. Revisé además los productos de [DELVE 2 y otros](https://zenodo.org/records/23045325) y el Parquet de [Gaia DR4 y DELVE DR3](https://zenodo.org/records/24979642), 2 242 filas de miembros sin coincidencia a 3′. Como comprobación adicional leí [la presentación sobre enanas y cúmulos](https://zenodo.org/records/16997243), el ZIP de [seis enanas ultrafrías](https://zenodo.org/records/25244354) y los 1 452 miembros del ZIP de [Euclid Oddities v1.2](https://zenodo.org/records/24531470) por listado y formatos legibles. En `track-m-moving-faint/movers.csv.gz` conté 44 602 filas y cuatro con la misma tesela. La fila más próxima del archivo está a unos 10,87′. Ninguna de las dos tablas internas de 9 407 filas tiene una posición a 3′. El muestreo de depósitos es explícito. No está certificado el 100 % mundial de artículos, anexos editoriales y depósitos bajo nombres distintos.

### 3.3 Catálogos en línea

| Consulta y radio máximo | Resultado que afecta al dictamen |
|---|---|
| [Pace LVDB](https://github.com/apace7/local_volume_database) y [versión Zenodo](https://zenodo.org/records/24739701), 3′ | En cada copia 16 CSV con columnas ra/dec, 2 864 filas con coordenadas y 1 600 claves distintas. Cero cercanas. No equiparo las 4 022 entradas citadas por R1 a objetos independientes. |
| [VizieR CfA](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv), 180″ | Sin entradas en los cortes consultados de Harris VII/202, Baumgardt J/MNRAS/478/1520, Hunt y Reffert J/A+A/673/A114, Bica J/AJ/157/12, Cantat-Gaudin J/A+A/640/A1, HyperLEDA VII/237, NGC VII/118, LVG J/AJ/145/101, ELVES J/ApJ/933/47, SMDG J/ApJS/267/27 y DES-LSB J/ApJS/252/18. El resultado depende de la versión y huella de cada catálogo. |
| [GALEX AIS](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=II/335/galex_ais), 180″ | Cuatro fuentes, la más próxima a 113,38″. La falta de una detección UV nuclear a esa profundidad no excluye formación estelar débil o a alto z. |
| [Gaia TAP](https://gea.esac.esa.int/tap-server/tap), `gaiadr4.gaia_source` y DR3, 180″ | 57 y 56 filas, respectivamente. La más cercana a unos 35,65″. No hay paralajes ni movimientos propios de los puntos centrales con los que probar pertenencia. |
| [DES DR2](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/371/des_dr2&-c=85.512078%20-41.443763&-c.rs=60) y [Legacy/NOIRLab](https://datalab.noirlab.edu/tap), `ls_dr10.tractor` | DES 127 filas a 1′ y 987 a 3′. Legacy 156 a 1′ y 1 167 a 3′, 12 dentro de 12″. Hay identificaciones fotométricas previas de componentes. |
| [NED TAP](https://ned.ipac.caltech.edu/tap), `objdir`, 180″ | 175 filas, sin z informado en la selección. WISEA J054203.84-412642.3 a unos 11,67″, cerca del ID 34. Rectificar la distancia mínima de 24,7″ del expediente. No identifica toda la asociación. |
| [SIMBAD CDS](https://simbad.cds.unistra.fr/simbad/sim-coo?Coord=85.512078%20-41.443763&Radius=3&Radius.unit=arcmin) y [SIMBAD CfA](https://simbad.cfa.harvard.edu/simbad/sim-coo?Coord=85.512078%20-41.443763&Radius=3&Radius.unit=arcmin) | **PENDING**. Probé ambos espejos, `sim-coo` en grados y sexagesimal, radios de 3′ y reintento de 1′ en CfA, y la vía TAP. Entre los fallos hubo 404 en CDS, 504 en CfA y expiraciones. No obtuve una tabla válida. Es un hueco de esta sesión, sin inferir caída general del servicio ni registrar un cero. |

## 4. Morfología VIS y fotometría independiente

### 4.1 Diseño de la medición

Usé un segundo recorte de 120″ de radio de la misma tesela. Proyecté los centroides MER con WCS, conservando el desplazamiento fraccional del píxel. Para la PSF local seleccioné ocho fuentes con `gaia_id`, 25″ < R < 109″, flujo VIS PSF de 8 a 110 μJy, probabilidad puntual > 0,95, vecino MER a ≥ 2″, calidad < 4 y sin marca de espurio. Su distancia al homólogo DR4 más próximo está entre 0,008 y 0,136″, sin propagar movimientos propios. Sus posiciones relativas (este, norte) en segundos de arco son (−28,19, −21,82), (−35,05, +71,95), (−76,64, +24,98), (+80,67, −12,55), (+2,94, −83,65), (+80,91, −41,20), (−92,86, −14,95) y (−31,86, +92,17).

Ajusté en cada fuente una gaussiana 2D con covarianza libre por mínimos cuadrados en 9 × 9 píxeles, cielo mediano a 5–8 píxeles y centro libre ±1,25 píxeles por eje. Sean σ_a y σ_b las dispersiones principales en píxeles. Informo FWHM geométrica = 0,235482 √(σ_a σ_b) en segundos de arco y e = 1 − σ_b/σ_a. Para medir residuos recentré estampas 21 × 21 por desplazamiento de Fourier, normalicé dentro de 3 píxeles y tomé la mediana. En cada fuente ajusté amplitud y posición de la plantilla con interpolación cúbica. A es la suma firmada de datos menos modelo entre 1,8 y 3,2 píxeles dividida por la amplitud. η es la norma del residuo dividida por la norma de la imagen a r ≤ 3,2 píxeles. η mezcla ruido, descentrado y estructura. Valores de e o A a baja señal o con centro en el límite son diagnósticos inestables.

| Muestra | N | FWHM ″ | e | A | η |
|---|---:|---:|---:|---:|---:|
| Referencias Gaia | 8 | 0,2034 | 0,072 | +0,0067 | 0,066 |
| PSF atenuadas sobre cielo real | 408 | 0,2029 | 0,125 | +0,0005 | 0,175 |
| Selección de R1 dentro de 10″ | 17 | 0,1990 | 0,160 | −0,0082 | 0,184 |
| Todos los MER a 12″ | 34 | 0,2154 | 0,181 | +0,0419 | 0,306 |
| Campo puntual, 18–44″ | 32 | 0,2214 | 0,125 | +0,0439 | 0,226 |
| Campo extendido, 18–44″ | 69 | 0,4250 | 0,378 | +0,5061 | 0,538 |
| Fornax 7 | 31 | 0,2050 | 0,111 | −0,0078 | 0,202 |
| Eridanus V | 37 | 0,1983 | 0,076 | −0,0165 | 0,168 |
| Eridanus VI | 15 | 0,1975 | 0,078 | −0,0207 | 0,192 |

Medianas. La comparación de campo exige flujo PSF VIS > 0,04 μJy, sin espurio y pico sobre ruido ≥ 4, con `mumax_minus_mag` (dμ) < −2,45 o > −2,00, respectivamente. Para los tres positivos usé R ≤ 12″, el mismo umbral de flujo, dμ < −2,45, pico ≥ 4 y la misma plantilla transferida para que A sea comparable. Con plantillas propias de solo 2, 2 y 1 referencias, A pasa a −0,0146, +0,0077 y +0,0119. Al retirar cada estrella Gaia de su propia plantilla, las medianas de A y η son +0,0086 y 0,0786. Se observa dependencia de plantilla, magnitud y selección.

**Confrontación con R1.** Su ajuste circular da 0,198165″ y A = −0,111675 para 17, frente a 102 extendidas con KS sobre A de 3,9441 × 10⁻¹⁴. El ajuste elíptico y el recentrado cambian el cero del residuo. Mi KS de A, 17 contra 69, da D = 0,971 y p = 8,59 × 10⁻¹⁶. Son muestras preseleccionadas por concentración, con distribuciones de brillo diferentes. El contraste «sin filtrar» de R1 (25 frente a 189, p = 1,19 × 10⁻⁷ en anchura) aún requiere flujo PSF utilizable y calidad de detección. Ninguno de estos valores estima la probabilidad de que un punto sea una estrella o de que todo el conjunto sea una galaxia irregular.

Para controlar el sesgo por brillo inserté 24 PSF reales atenuadas por cada uno de los 17 flujos, en posiciones a más de 1,5″ de MER y 18″ del centro, semilla 20261220. Los percentiles 16 y 84 de FWHM de las inyecciones son 0,1812 y 0,2183″. La mayoría del núcleo es compatible con objetos sin resolver. El ID 6 tiene FWHM 0,235″, e ≈ 0,43, η ≈ 0,61 y el centro se desplaza 1,77 píxeles. Ninguna de sus 24 inyecciones alcanza los valores observados de anchura, e o residuo. El ID 13 también llega al límite de centrado en un eje. Este control no simula toda la confusión local ni la selección inicial.

**Comprobación independiente de detecciones.** Tras suavizar VIS con σ = 0,85 píxeles, busqué máximos de 5 × 5 a ≥ 5 veces la dispersión robusta y ≥ 0,30″ de MER. Aparecen otros 20 máximos, inventariados en el apéndice C. Pueden incluir subestructura, lóbulos, fragmentos o ruido. El más significativo está en (+0,171″, −2,516″), a unos 0,51″ del ID 6, cerca también del 4. Su pico suavizado es 39,8, con FWHM 0,213″, e = 0,023, η = 0,071 y magnitudes aproximadas I/Y/J/H = 25,09/25,15/25,61/25,15. Esta región necesita ajuste simultáneo antes de contar miembros o combinar colores. No sumo esos 20 máximos al supuesto sistema.

### 4.2 Curva de crecimiento, extinción y ruido

Medí flujos en discos de radio 3 píxeles, con centros de píxel dentro del disco y cielo mediano de 8 a 13 píxeles. Usé m = MAGZERO − 2,5 log₁₀ F + Δm − R_b E(B−V), con E(B−V) ≈ 0,04516 y R_b = (2,00, 1,00, 0,72, 0,50) como en R1. Comparé Δm = m(7) − m(3) y la corrección hasta 13 píxeles con cielo a 16–21. Estas son aperturas finitas. No equivalen a una calibración absoluta a radio infinito.

| Banda | FWHM Gaia ″ | Δm R1, a 0,7″ | Δm Gaia, a 0,7″ ± dispersión robusta | Δm Gaia, a 1,3″ | F(0,3)/F(0,7) Gaia |
|---|---:|---:|---:|---:|---:|
| VIS | 0,2034 | −0,1132 | −0,1294 ± 0,0107 | −0,1699 | 0,888 |
| Y | 0,4880 | −0,4932 | −0,5040 ± 0,0400 | −0,5763 | 0,629 |
| J | 0,5119 | −0,6041 | −0,5834 ± 0,0284 | −0,6717 | 0,584 |
| H | 0,5542 | −0,6508 | −0,6788 ± 0,0165 | −0,7868 | 0,535 |

R1 sí aplica correcciones empíricas por banda. Reproduje VIS a 0,0005 mag de su CSV redondeado con sus seis calibradores a R ≤ 40″, dμ < −2,90, probabilidad puntual > 0,75 y flujo > 1 μJy. Incluyen al ID 10 del propio grupo. El vecino más próximo de uno de ellos está a solo 1,44″. Con los 16 colores publicados, la mediana I−H cambia de 0,1032 a 0,1149 con Gaia, y a 0,1824 con radio final 1,3″. **Descarto como explicación principal una corrección diferencial omitida de 0,3 a 0,5 mag.** Persisten contaminación fuente a fuente y la diferencia entre flujo de apertura y total.

El punto crítico es el error de apertura. R1 multiplica el ruido robusto de un píxel por √N. Comparé con 1 000 aperturas aleatorias a igual radio y cielo local, semilla 1168, en ±105″, R > 18″ y a > 1,5″ de MER. Eliminé ceros dentro de 0,3″ y regiones con 15 o más ceros dentro de 1,3″. Usé 1,4826 veces la desviación absoluta mediana de los flujos netos. El cociente con la mediana del error de píxeles independientes incluye correlaciones, confusión residual e inhomogeneidad del fondo.

| Banda | Aperturas válidas | σ del flujo en unidades del mapa | Cociente | Detecciones ≥ 2 / ≥ 3 / ≥ 5 σ entre 18 |
|---|---:|---:|---:|---:|
| VIS | 999 | 0,02101 | 1,59 | 18 / 18 / 18 |
| Y | 920 | 10,31291 | 3,84 | 13 / 7 / 4 |
| J | 889 | 12,00615 | 3,79 | 13 / 9 / 7 |
| H | 901 | 11,28509 | 3,90 | 12 / 9 / 5 |

Solo nueve de los 18 superan 2σ en las cuatro bandas. El color azul extremo del ID 18 depende de una medida H de 0,74σ. Encontré un píxel cero en Y del ID 16 y 29 en J del 27. Excluyo esas medidas. Una apertura vacía estima el fondo, sin resolver la covarianza entre bandas, la contribución de Poisson del objeto ni la pérdida por mezclas.

### 4.3 DECam, DES y prueba de las distribuciones espectrales

Crucé las posiciones celestes MER, sin redondearlas, contra `II/371/des_dr2` a menos de 0,85″. Las cuatro más brillantes **de la selección de 18** sí tienen contrapartida. Magnitudes DES tal como se catalogan, con incertidumbres de catálogo, y color corregido con 1,08 E(B−V). La última columna usa el ajuste Tractor [Legacy DR10](https://www.legacysurvey.org/dr10/catalogs/) y su separación respecto a MER.

| ID | DES J | Δ ″ | g | r | i | z | (g−r)₀ | S/Gi | Tractor, ″ |
|---|---|---:|---|---|---|---|---|---:|---|
| 10 | 054202.63-412635.0 | 0,0432 | 23,857±0,107 | 23,347±0,085 | 23,120±0,115 | 23,039±0,228 | 0,461±0,137 | 0,966 | PSF 0,054 |
| 4 | 054202.82-412639.3 | 0,0365 | 24,381±0,159 | 23,763±0,113 | 23,654±0,170 | 23,575±0,343 | 0,569±0,195 | 0,682 | REX 0,094 |
| 22 | 054203.57-412638.4 | 0,1447 | 25,303±0,366 | 24,716±0,267 | 24,519±0,371 | 23,997±0,497 | 0,538±0,453 | 0,535 | PSF 0,079 |
| 24 | 054203.58-412634.4 | 0,2173 | 26,084±0,760 | 24,178±0,165 | 23,970±0,226 | 23,670±0,372 | 1,857±0,778 | 0,607 | REX 0,042 |

El cuarto color en cuestión corresponde al ID 24. Su g equivale aproximadamente a 1,4σ con la conversión lineal de errores, ya poco fiable en este régimen. El ID 22 alcanza apenas 3σ en g. Solo el 10 es claramente estelar por S/Gi. REX es un perfil exponencial redondo y puede absorber una mezcla. Una densidad media DES de 127/(π 60²) por segundo de arco cuadrado daría 0,0017 contrapartidas fortuitas por posición a 0,22″ si fuera homogénea. La elevada coincidencia posicional es convincente para la luz detectada. El campo central no es homogéneo y los vecinos influyen en las cuatro mediciones.

Medí también griz en el FITS con PSF empírica por banda obtenida de las ocho estrellas Gaia del mosaico ampliado. Ajusté simultáneamente todas las posiciones MER a R < 14″, el máximo adicional próximo a 6 y una constante en 120 × 120 píxeles centrales. Calibré el ruido con posiciones libres de fuentes, propagando la covarianza geométrica del diseño lineal entre vecinos. Para la extinción adopté (3,24, 2,16, 1,56, 1,20). Para el 24 obtengo (g−r)₀ ≈ 0,79, con señal/ruido 2,99 y 7,15. Forzar perfiles puntuales en objetos extendidos sesga los flujos. DES y Legacy pueden compartir exposiciones DECam y los trato como alternativas.

Como control de forma espectral comparé la suma de residuos cuadráticos normalizados mínima con PARSEC a DM 22,25 y [M/H] −1,80 contra un continuo libre Fν ∝ λ^β, −4 ≤ β ≤ 4, con amplitud libre. Usé longitudes efectivas aproximadas de 0,72/1,08/1,37/1,77/0,48/0,64/0,78/0,92 μm y los suelos de error del apartado 6. Con DES, los pares de sumas (estrella, continuo) dan para 10 (1,37, 4,32), 4 (30,06, 30,38), 22 (1,85, 3,55) y 24 (10,43, 14,85). Con mis griz dan (1,04, 6,47), (14,46, 19,89), (1,53, 4,14) y (7,01, 6,45). El 4 ajusta mal ambos modelos y el 24 cambia de preferencia. Con griz forzado, 3 y 11 dan (502, 11) y (185, 18). El continuo sirve como contraste de pendiente. No incluye líneas de emisión, rupturas, transferencia por filtros ni perfiles de galaxias, por lo que estos números no son razones de probabilidad de clasificación.

## 5. Rivales físicos y luz difusa

**Fuentes anaranjadas de la figura 1.** Los IDs 3 y 11, al sur, están en (−1,57″, −0,91″) y (+1,17″, −4,02″). Sus FWHM son 0,417″ y 0,340″ y sus colores I−H aproximados son 3,27 y 1,32. El 11 tiene S/Gi = 0,030 en la fuente DES próxima a 0,51″ y modelo DEV (perfil de Sérsic con n = 4) en Legacy. Hacia el este, los IDs 23 y 34 tienen FWHM 0,377″ y 0,335″, I−H = 2,31 y 2,36. El 27 también es extendido y tiene J inutilizable. Son candidatos claros a contaminación de fondo. No los contaría como gigantes rojas del sistema.

En `dr1.phz_classification_wide` y `dr1.phz_photo_z_wide` de ESA, las medianas de z fotométrico y los límites `phz_70_int` para los IDs 3, 11, 23, 27 y 34 son respectivamente 1,71 [1,43, 2,01], 0,93 [0,83, 1,04], 0,64 [0,57, 0,72], 0,65 [0,64, 0,65] y 0,93 [0,84, 0,96]. La precisión formal del 27 exige cautela especial. Existen parejas plausibles en proyección, sin una secuencia común de todos los rojos. Son soluciones de plantillas de galaxia con fotometría parcialmente compartida. No asigno esas distancias a los nudos puntuales.

Encontré una discrepancia entre las descripciones TAP y la [documentación PHZ de ESA](https://euclid.esac.esa.int/dr/dr1/dpdd/phzdpd/dpcards/phz_phzpfoutputcatalog.html) con respecto a los códigos 1 y 2. El TAP describe 1 como galaxia y 2 como estrella. El manual y la comprobación empírica favorecen 1 para estrellas y 2 para galaxias. De 57 referencias brillantes MER/Gaia de alta probabilidad puntual, 51 reciben 1, con mediana de probabilidad estelar próxima a 0,990. Los 34 objetos centrales reciben 2 y los 18 tienen mediana de probabilidad estelar 0,157. Pero también reciben 2, con selección puntual análoga a 10,5″, 29/30, 29/29 y 12/12 en Fornax 7, Eridanus V y VI. No uso el código como veto a magnitudes débiles.

**Perfil de cuentas.** Con flujo PSF > 0,04 μJy, sin espurios ni bits de valor 4, 8, 16, tomé el anillo 35–110″ como referencia. Las cuentas acumuladas puntuales (dμ < −2,45) a 5, 10, 12 y 14″ son 9, 17, 18, 18 frente a 0,32, 1,29, 1,85, 2,52 esperadas. Las extendidas (dμ ≥ −2,30) dan 4, 9, 13, 19 frente a 1,46, 5,85, 8,42, 11,46. Para las extendidas a 14″, p de Poisson nominal 0,025 antes de elegir radio e ignorando agrupamiento. Hay indicio de estructura de fondo. Domina el exceso de compactas.

**Luz superficial.** Rehice el promedio dentro de 10″ menos el cielo entre 22 y 40″. La máscara dilata píxeles por encima de 2,5 desviaciones robustas con conectividad en cruz. El rótulo 0,8″ describe ocho iteraciones sobre isofotas. Su geometría difiere de una máscara circular de radio fijo por objeto. Los 20 controles originales de radio 10″ a 28″ del centro tienen separación adyacente de 8,76″ y comparten cielo y píxeles. Desplacé el experimento a una cuadrícula de paso 21″ entre 42 y 96,6″ del centro en el mosaico ampliado, misma máscara y fondo, ≥ 1 000 píxeles útiles por disco. Para la nueva puntuación resté también la media de controles y dividí por su desviación muestral.

| Dilatación | Píxeles útiles centrales | μ_VIS R1, mag/arcsec² | z R1 | Controles nuevos ≥ objetivo | z centrado nuevo |
|---|---:|---:|---:|---:|---:|
| 4 | 19 699 | 28,738 | 2,84 | 12/60 | 0,48 |
| 8 | 8 297 | 28,701 | 3,02 | 6/59 | 1,30 |
| 12 | 2 747 | 29,080 | 1,76 | 6/54 | 1,24 |

Con ocho iteraciones, el exceso medio en anillos 0–4, 4–8, 8–10, 10–15, 15–22″ es 3,797, 2,710, 0,970, 0,569, 0,339 en 10⁻⁴ ADU/s/píxel. El gradiente es plausible. Con discos de 0,8″ alrededor de MER y los máximos adicionales queda μ ≈ 29,58 y z centrado −0,17 (27/60 iguales o mayores). Al inyectar perfiles lisos de radio 7,97″ y repetir la máscara de ocho iteraciones, se recupera solo el 64–66 % de la luz adicional a μ media 28 y el 49–52 % a 27 para Plummer y exponencial. Influyen alas, sustracción de cielo y píxeles censurados. **No sostengo una detección difusa independiente a 3σ ni una exclusión de anfitriona tenue.**

Una comprobación de orden de magnitud con la IMF integrada, normalizando a 18 detecciones entre I₀ 22,5 y 26,45, da μ_VIS esperada solo de estrellas con I₀ > 26,8 dentro de 10,5″ de 29,63, 28,24, 27,44, 27,54 y 27,47 para DM 18,75, 22,25, 24,05, 25 y 28,01. Supone la misma población vieja, extinción VIS 0,09 y completitud del apartado 6. Las soluciones lejanas exigen más luz no resuelta. Esta tensión merece una simulación conjunta, dado que la máscara pierde luz y el número de miembros es incierto. μ_VIS residual y μ_V media de toda la población son cantidades distintas.

| Rival | Balance físico y prueba discriminante |
|---|---|
| Estrellas de un cúmulo o galaxia cercana | Es la explicación de trabajo más atractiva de los perfiles estrechos y de parte de los colores. Una rama o un giro de secuencia principal a distancia común, en datos más profundos y tras separar vecinos, probaría la asociación. En tamaño y luminosidad un cúmulo sigue siendo viable. |
| Galaxia irregular con nudos H II o complejos compactos, incluso a z mayor | Para ΛCDM plana, H₀ = 70 km/s/Mpc y Ω_m = 0,3, a z = 0,05, 0,10, 0,30 y 0,50 hay 0,98, 1,84, 4,45 y 6,10 kpc/″. Una PSF de 0,20″ mezcla escalas de 195 a 1 221 pc. I = 23,3 a 26,4 corresponde, sin corrección K, a M ≈ −13,4 a −10,3 en el extremo cercano y −19,0 a −15,9 en el lejano. El radio de 8″ se traduciría en 7,8 a 49 kpc. En el extremo de z alto un único anfitrión tendría que ser muy grande y albergar nudos muy luminosos. Las anchuras y la ausencia de UV fuerte no lo excluyen. Buscar líneas nebulares a z común en los puntos, no solo en los rojos. |
| Grupo compacto o cúmulo de galaxias proyectado | Los rojos son extendidos y hay pares de foto-z parecidos. Sus distancias fotométricas dispares y la abundancia de PSF estrechas debilitan un único grupo que explique todo. Pueden coexistir grupos o galaxias de fondo con estrellas de primer plano. Se necesitan desplazamientos al rojo y controles sobre grupos procesados con los mismos cortes. |
| Enana de marea, restos o subestructura no ligada | No se acredita puente, progenitor cinemático, gas asociado ni población coetánea. La elongación es débil. Requiere mapa profundo de mayor campo, velocidad y química comunes, y contraste con corrientes. El aislamiento de catálogo no descarta mareas. |

## 6. Distancia y luminosidad. Repetición y pruebas de estabilidad

### 6.1 Qué estima realmente el ajuste

Verifiqué las cabeceras [CMD 3.7 / PARSEC v1.2S](http://stev.oapd.inaf.it/cmd) de los tres ficheros, 799 filas por fichero, coincidencia de las cinco primeras columnas y log₁₀ edad = 10,097. Euclid y DECam están en AB. V procede de la tabla UBV. Usé índices de columna desde cero 28/29/31/33 para I/Y/J/H, 29–32 en DECam para griz y 30 para V. Las fases seleccionadas son etiquetas 1 a 3. El contraste usa las isocronas congeladas y verifica su uso. No constituye una verificación independiente de los modelos de evolución ni de la historia de formación.

**La verosimilitud de R1 usa I e I−H.** Y, J y griz no entran en su ajuste de distancia. Rehice la suma sobre la isocrona en pasos de 0,05 mag, DM 16 a 28, seleccionando I teórica entre 22 y 26,8 y pesos proporcionales a la ley de masa inicial por intervalo de masa, multiplicados por C(I) = [1 + exp((I−26,35)/0,30)]⁻¹ y renormalizados en cada DM. R1 usa potencias −1,3 y −2,3 a ambos lados de 0,5 M☉, sin factor de continuidad, un suelo en el gradiente de masa, σ_I fija 0,22 y σ_color truncada a [0,14, 0,45]. Cuando falta H usa una probabilidad logística de no detección con centro H = 26 y anchura 0,35. Mezcla 82 % de la secuencia con 18 % uniforme (anchos 4,5 y 2,4 mag). I figura dos veces, sin término de covarianza. Fijar población, pertenencia, extinción y completitud restringe artificialmente la interpretación del intervalo.

La reimplementación con mis aperturas, correcciones de R1 y señal/ruido redondeada de su tabla recupera los máximos. A −1,80, ln L máximo = −40,176 frente a −40,192 del JSON. Uso Δ = ln L máximo menos ln L del régimen indicado, positivo cuando empeora. Las dos primeras penalizaciones por fila proceden del JSON reproducido y la última de la reimplementación en el límite físico de 1 Mpc.

| [M/H] | Mejor DM de R1 | DM con Δ ≤ 0,5 | Mejor DM cercano y Δ | Δ mínimo a partir de 25,50 en R1 | Δ a DM 25,00 |
|---|---:|---|---|---:|---:|
| −2,19 | 22,40 | 22,15–22,45 | 17,85 / 1,225 | 5,143 | 3,95 |
| −1,80 | 22,25 | 22,05–22,40 | 18,75 / 2,449 | 6,351 | 4,70 |
| −1,40 | 22,00 | 21,85–22,15 | 18,70 / 2,108 | 9,281 | 6,87 |

A −1,80 el mejor punto del intervalo siguiente, DM 22,50, pierde solo 0,803. El borde 25,50 de R1 equivale a 1,259 Mpc y omite parte del intervalo solicitado. 1–4 Mpc corresponde a DM 25,000–28,0103. También probé la cuarta metalicidad disponible, −1,00, fuera de las tres elegidas en R1. Con la misma receta da 21,75 y ln L ≈ −39,27, algo mejor sin que la diferencia baste para medir la composición química. La opción −1,80 no resulta de una determinación de metalicidad.

### 6.2 Cuánto cambia la solución al cambiar una sola decisión

Repetí el esquema de dos bandas a [M/H] = −1,80. Para los errores empíricos propagué 1,0857/SNR de las dos aperturas, mínimo 0,14, sin techo 0,45 y con denominador H de al menos uno para estabilizar la prueba. Para cambiar el indicador de detección usé H ≥ 2σ de aperturas vacías. Los ensayos de una sola modificación aíslan dependencias y no son modelos finales autoconsistentes.

| Cambio respecto a la reconstrucción R1 | DM del máximo | Intervalo de malla con Δ ≤ 0,5, extremos |
|---|---:|---|
| Ninguno | 22,25 | 22,05–22,40 |
| Solo correcciones de las 8 Gaia hasta 0,7″ | 22,25 | 22,05–22,40 |
| Solo error de color empírico, mismas 16 detecciones H | 24,00 | 23,60–24,25 |
| Solo reclasificación de detección H | 17,65 | 17,60–18,75 |
| Corrección, errores y detección nuevos | 24,00 | 23,60–24,25 |

Los extremos de malla pueden abarcar soluciones disjuntas. Las alturas absolutas entre experimentos de distinta censura no son comparables. Pasar de 22,25 a 24,00 por el modelo de error es mucho mayor que el intervalo formal de R1. Con los mismos cambios el máximo para −2,19 es 24,05 y para −1,40 es 23,70.

### 6.3 Prueba alternativa en flujo y con datos ópticos

Integré los segmentos de isocrona por incrementos de `int_IMF`, interpolando en pasos de I de hasta 0,025 mag. Usé F en μJy = 10^(0,4(23,9−m)), conservando los flujos débiles y negativos. El error diagonal de cielo se combina en cuadratura con 0,10, 0,13 o 0,20 veces el flujo VIS observado para VIS, NISP u óptico, respectivamente. Son suelos exploratorios, no precisiones instrumentales calibradas. Para las cuatro DES usé sus errores de catálogo convertidos a flujo. Excluí Y del 16. Para el campo adopté I uniforme en 4,8 mag con jacobiano de flujo, razones flujo/banda VIS normales de media 1 y dispersión 0,75, y convolución por el error. Conservé C(I) y mezcla 0,82. En cada posición calculé la suma de densidades gaussianas sobre la isocrona y luego el logaritmo de la mezcla. Evalúo DES y Legacy por separado.

| Bandas a [M/H] −1,80 | Mejor DM | Δ a 17,85 | Δ a 18,75 | Δ a 22,25 | Δ a 25,00 | Δ a 26,50 | Δ a 28,00 |
|---|---:|---:|---:|---:|---:|---:|---:|
| I Y J H | 24,05 | 14,95 | 13,54 | 4,16 | 2,05 | 9,18 | 23,96 |
| I Y J H + DES de cuatro | 24,05 | 14,22 | 12,60 | 2,12 | 3,80 | 14,18 | 30,47 |
| I Y J H + griz forzado | 24,05 | 17,05 | 19,83 | 5,48 | 2,03 | 12,41 | 32,19 |

El mejor ajuste IYJH entre 1 y 4 Mpc está en DM 25,10, Δ = 1,75. A 28,00 se está en 3,981 Mpc. El paso siguiente de 28,05 ya rebasa 4 Mpc. Con correcciones hasta 1,3″ la penalización mínima del intervalo cae a 0,29. En las cuatro bandas, a −2,19, −1,40 y −1,00 los máximos son 24,30, 23,75 y 23,40. Quitando una fuente cada vez, 17 de 18 ajustes IYJH mantienen 24,05 y uno salta a 25,10. Con DES solo 13 de 18 mantienen 24,05. Quitando 4 y 6 a la vez, la penalización del mejor punto del halo de R1 baja de 3,45 a 1,82 en IYJH y de 1,64 a 1,05 con DES.

**Alcance.** Estos contrastes favorecen distancias intermedias bajo otra familia de supuestos. Un módulo de 24,05 equivaldría a 646 kpc. No propongo esa cifra como nueva medición. Pueden introducir sesgos el modelo simplificado de campo, la binariedad, la dispersión de metalicidad, los límites de la malla, el polvo, la covarianza y la preselección por color. No hay un modelo explícito de probabilidad de entrar en MER y en la muestra para cada tipo de fuente. Las penalizaciones son valores de perfil, sin convertirlas en probabilidades posteriores ni en sigmas.

Como prueba de transferencia extraje también las bandas de los tres controles con la selección del núcleo, la misma edad y [M/H] −1,80. Para Fornax 7 (30), Eridanus V (29) y Eridanus VI (12) obtuve, respectivamente, DM de dos bandas / flujo de cuatro bandas de 20,80/20,70, 20,65/20,60 y 20,90/21,60. Valores de comparación publicados de [20,86 ± 0,37](https://arxiv.org/abs/2609.14535), [21,1 ± 0,3](https://arxiv.org/abs/2611.16025) y [21,63](https://arxiv.org/abs/2612.10813). Los controles difieren en riqueza, brillo, metalicidad y entorno. El desvío de hasta 0,73 mag previene contra interpretar unas décimas internas como error total.

### 6.4 Geometría, luminosidad y plano polar

Usé D(kpc) = 10^((DM−10)/5), r_h(pc) = D × 7,9697 / 206,2648 y (l,b) = (247,180899°, −30,048061°). En ejes galácticos con x hacia el centro sumé (−8,122, 0, 0,0208) kpc al vector heliocéntrico. Para el ángulo tomé arcsen del valor absoluto de la proyección sobre la normal (169,3°, −2,8°) dividido por R_GC. Esta convención de la VPOS ya aparece en [Riley y Strigari](https://arxiv.org/abs/2001.11564). El valor es geométrico y depende de la normal y el origen adoptados.

| DM | D☉ kpc | R_GC kpc | r_h circular pc | Ángulo al plano | Distancia al plano, kpc |
|---:|---:|---:|---:|---:|---:|
| 17,85 | 37,15 | 40,60 | 1,44 | 22,63° | 15,62 |
| 18,75 | 56,23 | 59,45 | 2,17 | 19,20° | 19,55 |
| 22,00 | 251,19 | 254,02 | 9,70 | 13,60° | 59,71 |
| 22,05 | 257,04 | 259,87 | 9,93 | 13,56° | 60,91 |
| 22,25 | 281,84 | 284,66 | 10,89 | 13,41° | 66,02 |
| 22,40 | 302,00 | 304,81 | 11,67 | 13,31° | 70,17 |
| 25,00 | 1 000 | 1 002,75 | 38,64 | 12,32° | 213,94 |
| 28,0103 | 4 000 | 4 002,72 | 154,55 | 12,00° | 831,86 |

**Corrección aritmética.** [22,05, 22,40] implica **257–302 kpc**. Los 251 kpc resultan de 22,00, máximo de otra metalicidad. El semieje mayor de R1 a 22,25 da 14,86 pc. El ángulo 13,41° sale correctamente y representa 66 kpc perpendiculares. Para una dirección isótropa el cinturón de ±13,41° ocupa aproximadamente el 23 % del cielo completo. Haría falta la máscara real para inferencia poblacional. El ángulo no mide polo orbital, pertenencia, ligadura gravitatoria o distancia.

Para M_V reproduje las 1 000 realizaciones de semilla 42, normalización Gamma(18,1) dividida por la fracción 0,018702 en I de 22,5 a 26,4 y sorteos de masa de R1. Mediana −0,8933, percentiles 16 y 84 de −1,5155 y −0,4117, masa **inicial** mediana 300 M☉, μ_V,e = 27,86 mag/arcsec². La suma usa `Mini`. No equivale a masa estelar actual y mucho menos a masa dinámica. Repetí con gradiente de `int_IMF` y completitud, 3 000 sorteos, semilla 457. La fracción baja a 0,008431, M_V = −1,19 [−1,85, −0,73] y masa inicial mediana 576 M☉. A DM 18,75 el ensayo alternativo da +2,23 y 36 M☉.

Ambas estimaciones suponen 18 miembros, aunque la apertura de 10,5″ contendría aproximadamente el 63 % de un Plummer de 7,97″ y las muestras fotométrica y espacial son distintas. Tampoco todos los 18 entran en la ventana 22,5–26,4. Hace falta marginalizar la pertenencia, función de luminosidad, estrellas brillantes ausentes, pérdidas y cobertura radial conjuntamente. El final de la fase 1 en la isocrona fiducial está cerca de M_I = 3,54, es decir I₀ ≈ 25,79 a DM 22,25. Los candidatos más débiles apenas rebasan ese giro supuesto. Detectar la continuación de la secuencia a I₀ ≈ 28–29 discriminaría mejor los modos.

## 7. Estructura espacial y búsqueda múltiple

### 7.1 Máxima verosimilitud sin agrupar

Partí de las coordenadas del TAP fresco y repetí sobre el NPZ. El corte MW exige `(det_quality_flag & 28) == 0`, dμ < −2,55, I₀ entre 22,50 y 26,45 y color finito I₀−H₀ entre −0,50 y 0,95, con H de `templfit` en esta etapa. Quedan 3 614 entradas de tesela y 62 a R ≤ 120″ de la semilla. Con R = 120″, s = r_h, f ≥ 0, y r_i medido desde el centro libre, el contraste condicional de la receta circular es

```text
TS = 2 max Σ_i ln[1 − f + f (R²+s²) s² / (s²+r_i²)²].
```

El modelo de campo es uniforme en el disco. Usé L-BFGS-B con derivadas en el ajuste circular, radios iniciales 3, 8 y 16″, inicios adicionales en fuentes centrales, centro limitado a ±22″ por eje, s entre 2 y 50″. Obtuve **TS = 67,27654685**, centro a (+0,07906″, −0,41161″) de la semilla, s = 7,96970″, f = 0,285497 y 17,7008 de 62 como población efectiva. Perfilando los demás parámetros a ΔTS = 1, s = 6,06–10,50″ y N = 13,58–22,23. Son intervalos locales condicionales a la selección y al modelo. El corte dμ < −2,75 deja 47 entradas, TS = 58,0486, s = 8,23″ y N = 14,92. El perfil exponencial del expediente da TS = 66,07 y s = 8,14″. No hay preferencia decisiva de ley radial.

**La estimación de 17,7 miembros describe una mezcla estadística.** Solo 12 de las 18 fuentes de la tabla fotométrica intervienen en el MLE, los IDs 4, 7, 8, 10, 12, 16, 17, 18, 19, 22, 24 y 25. Si retiro las cuatro DES el TS circular cae a 42,00 y s sube a 9,38″. Si retiro 4, 6 y 13, solo el 4 interviene en la selección espacial y queda TS 59,37. Son comprobaciones posteriores a la selección.

El ajuste elíptico de R1 usa el factor circular de truncamiento multiplicado por q. Su TS = 71,073, a = 10,876″, q = 0,483 y ángulo 10,23°. Con varios inicios recupero 71,087, a = 10,923″ y q = 0,482. Integré de nuevo el perfil sobre el disco realmente observado con el centro desplazado, 384 direcciones y primitiva radial de Plummer. Resultan TS = 70,978, a = 10,776″, q = 0,4875, a√q = 7,524″ y N = 17,49. El ángulo de 10,42° gira **del este al norte** en el código. En convención astronómica desde el norte hacia el este equivale a PA ≈ 79,58° módulo 180°. La ganancia de 3,70 para dos parámetros extra no establece elongación ni una cola de marea.

### 7.2 Qué cubren los controles

La semilla 2026 genera posiciones entre los percentiles 6 y 94 de ambas coordenadas, fuera de 180″ del centro, con al menos diez objetos. Para las mismas 200 aperturas, R1 da mediana 1,107, P95 8,614, P99 12,116 y máximo 13,730. Mi búsqueda con más inicios da 6,744, 11,574, 14,248 y **18,837**. En ambas hay cero por encima del objetivo. Importa buscar los máximos secundarios también en controles. Conté 1 272 parejas de discos que se solapan y diez pares de centros a menos de 20″. Incluso si fuesen independientes, 0/200 da límite superior unilateral del 95 % de 1 − 0,05^(1/200) = 1,49 %. El rango más extremo con corrección de un conteo es 1/201. Ninguno mide la cola a 8σ.

Las 100 inyecciones de R1 (34, 34, 32 con 12, 16, 20 puntos, semilla 4026) añaden posiciones ya seleccionadas a catálogo y entregan su centro al ajustador. A 12 puntos, 32/34 superan TS 25 y 14/34 alcanzan 45. Esto ensaya sensibilidad local del estimador. No simula la detección en píxeles, fotometría, mezcla, filtrado, localización, veto o promoción de un sistema desconocido.

### 7.3 Cuánto sobrevive al efecto de buscar en toda la huella

Área nominal solicitada 1 975 × 3 600² = 25 596 000 000 arcsec². Dividir por π 8² da **127 304 060 discos equivalentes**, por encima de 10⁶–10⁷. Cambiar al área efectiva de un filtro o al espaciado de la malla da otros números. No hay un número de ensayos independientes determinado por r_h. El barrido seleccionó máximos en mapas de 2″, más de un radio, más de un canal y diversas versiones de cortes. Además, bajo f = 0, centro y escala dejan de estar identificados. Véase [Gross y Vitells sobre búsquedas múltiples](https://arxiv.org/abs/1005.1891).

| Supuesto de referencia a TS 67,27655 | Cola en una prueba | Producto por 127 304 060 |
|---|---:|---:|
| Conversión unilateral √TS = 8,2022 | 1,18 × 10⁻¹⁶ | 1,50 × 10⁻⁸ |
| Centro y s fijos, amplitud perfilada, simulación condicional | (8,862 ± 0,063) × 10⁻¹⁷ | 1,13 × 10⁻⁸ |
| Cola χ² con 4 grados de libertad, mera sensibilidad | 8,52 × 10⁻¹⁴ | 1,09 × 10⁻⁵ |

Mi simulación de importancia usó 400 000 muestras de 62 puntos, semilla 61220, 100 bloques de 4 000. Para t = r²/R² y k = (7,97/120)², el nulo es t uniforme y la componente de señal se genera con t = ku/(1+k−u), u uniforme. Con probabilidad 0,2855 elegí la señal. Perfilé f con 17 bisecciones de la derivada y ponderé cada exceso por el inverso de la razón de verosimilitudes de la mezcla propuesta a f = 0,2855. El error es el de la media por bloques. Con 6 399 millones de nodos de 2″ y escala fija el producto sería 5,67 × 10⁻⁷. Es un cálculo de referencia para una familia fija de tests. La cola χ² tampoco resuelve la frontera ni la selección.

**Respuesta global.** Bajo el supuesto ideal de fuentes puntuales uniformes es difícil atribuir el exceso al número de posiciones. Para el sondeo real **no está demostrado p_global ≪ 0,01**. El contaminante decisivo es una estructura de fondo que el algoritmo convierte en varias detecciones compactas. Ni el modelo uniforme ni los discos aleatorios de una tesela representan su frecuencia. Al recalcular el TS con la selección MW alrededor de todos los picos del CSV, 29 de los 36 de canal MW sin coincidencia automática superan 67,28. Muchos caen en entornos de galaxias o estructuras reales, por lo que tampoco son 29 falsos positivos. Es imprescindible simular o remuestrear el máximo de la cadena completa, incluyendo entornos difíciles, áreas enmascaradas, escalas, cortes ajustados tras inspección y la decisión de aislamiento. Reservar campos antes de fijar esa regla.

## 8. Qué censo se reprodujo realmente

El [programa autónomo de R1](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2/reproduce_all.py) lee el CSV de teselas, el de picos y el JSON de precedencia, en particular en la sección 7, a partir de la línea 1046. En el JSON generado, la superficie de 1 975,0, los tres nombres y sus Z, el 7,8 de Columba y el número de supervivientes aislados (1) son valores escritos directamente en el código. Dentro de R1 hay un NPZ de la tesela de Columba. La regeneración estándar no vuelve a buscar en todo DR1. Para contrastar la cadena previa hice una prueba adicional con una copia temporal del [paso 17b del proyecto](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/step17b_deep_all_dr1_mw_and_lv_plp_sweep.py), redirigiendo las salidas y registrando omisiones y errores. Leí como entradas la caché `mer_tile_stars_v2`, la lista maestra de exclusión y la máscara de objetos brillantes de la campaña, externas a R1.

- **Caché.** Inventario 10 375 NPZ, 9 547 WIDE y 828 DEEP. 393 devuelven lista vacía al tener menos de 200 filas, incluidos 210 sin filas. Cero errores de lectura en esta ejecución. Se generaron 285 picos antes de la deduplicación global y 232 tras ella. Obtuve el mismo CSV de picos byte a byte, SHA-256 `8d6eda95d7bdbaa797f0c2bb6a9fa1ebcf17fc3e23fa51fc8f98d549b9f89b4c`. La prueba requiere insumos que no viajan en el paquete.
- **Consulta ESA independiente.** En `dr1.mosaic_product` con categoría SCIENCE y patrón `EUC_MER_BGSUB-MOSAIC-VIS_%`, hay 14 064 productos VIS (12 574 WIDE y 1 490 DEEP), con revisiones que deben deduplicarse. Hay 10 990 índices diferentes, 9 547 WIDE y 1 443 DEEP. Los 10 375 de R1 están presentes con su modo correspondiente. Los 615 índices adicionales son DEEP. Algunos productos pertenecen a distintas revisiones R1/R2. La etiqueta R1 de este arbitraje no es una versión del archivo ESA.
- **Comprobación de las omisiones.** Consulté los 615 índices en `dr1.mer_catalogue_deep_survey`. Con `spurious_flag=0`, `flux_vis_psf BETWEEN 0.065 AND 3.65` y `mumax_minus_mag < -2.45`, 512 índices tienen filas y 490 llegan a 200. Descargué las 1 193 763 filas, cotejé los recuentos por tesela y pasé las 490 por los dos canales del paso 17b. Cero picos adicionales con esas reglas. De esos 490 centros, 194 están en franjas con veto geográfico. Como sensibilidad, bajando solo el umbral de flujo inicial a 0,025 μJy aparecen 491 índices con al menos 200 filas, frente a los 490 de la prueba de detección. Esta extensión refuerza la estabilidad del listado bajo esos cortes y demuestra que la caché declarada no agotaba las entradas disponibles. La comparación de índices no estima un porcentaje de cielo perdido.
- **Área.** [Descripción de DR1](https://arxiv.org/abs/2611.16510) tabula 1 975,4 deg² para EWS y 77,0 deg² para campos profundos. La definición de área efectiva varía con la aplicación, como ilustra [la máscara de cobertura de VMPZ](https://arxiv.org/abs/2611.16602). No sumo áreas potencialmente solapadas ni sustituyo una máscara de detección por el área nominal. El código veta centros con α < 25° y δ < −66°, α > 68° y δ < −58°, o 264,5° ≤ α ≤ 274° y 64,2° ≤ δ ≤ 68,5°. En el inventario original caen allí 355 centros, sin implicar exclusión completa de cada tesela. Hay además cortes por densidad, bordes y dimensión de mapa. Queda sin medir la superficie efectiva en función de magnitud y tamaño.

### 8.1 Cotejo directo con MER y selección

Para las cuatro teselas WIDE pedí a `dr1.mer_catalogue_wide_survey` las columnas `right_ascension, declination, flux_vis_psf, flux_h_templfit, mumax_minus_mag, point_like_prob, gal_ebv, det_quality_flag` con los mismos cortes de descarga del párrafo anterior. Transformé a magnitudes con cero 23,9 en μJy, ordené por coordenadas, igualé los tipos de la caché y comparé las ocho columnas con tolerancia absoluta 10⁻⁷ y nulos comunes. No hubo discrepancias en las cuatro. Este cotejo no se extiende automáticamente al resto de la caché WIDE y DEEP.

| Campo | Tesela | Filas frescas / caché | N en apertura / esperado | Z de Li y Ma |
|---|---:|---:|---:|---:|
| Columba | 102028223 | 10 641 / 10 641 | 12 / 0,32 | 7,82 |
| Fornax 7 | 102036729 | 13 435 / 13 435 | 14 / 0,41 | 8,30 |
| Eridanus V | 102021940 | 9 343 / 9 343 | 37 / 1,28 | 12,68 |
| Eridanus VI | 102037979 | 8 850 / 8 850 | 18 / 1,56 | 7,21 |

El filtro MW del apartado 7.1 y el LV (I₀ entre 23,85 y 26,65, dμ < −2,45, I−H entre 0,15 y 1,70 o ausente) emplean suavizados de 4 y 8″, aperturas de 10 y 18″, referencia de 45 a 135″, umbrales de Z 6,0 y 6,3, mínimos de 10 y 12 detecciones y mediana de probabilidad puntual ≥ 0,14 y 0,12, respectivamente. Existen filtros de forma, estrellas brillantes y consistencia. El máximo de Columba en la búsqueda está en (85,511817°, −41,443638°), con Z = 7,82 y mediana 0,35. No es el centro definitivo del MLE. Las tres recuperaciones son reales. El encabezado del paso 17b explica que los criterios se establecieron después de examinar Columba y controles. No quedaron reservados para probar generalización.

El [manual de fotometría MER](https://euclid.esac.esa.int/dr/dr1/dpdd/merdpd/merphotometrycookbook.html) documenta el valor 512 para una detección en el área de un objeto extendido. El corte por máscara de bits acepta tanto 512 como otras combinaciones. No se debe identificar «contiene 512» con «es igual a 512». Por ejemplo, en una ventana MW de Phoenix hay 1 978/1 978 con el bit y 1 425 exactamente iguales a 512. Hay una ventaja posible en galaxias grandes. Entre las 62 de Columba, 61 tienen valor 0 y una 256. Vetar además 512 deja TS 67,28 y exigir valor 0 da TS 67,78. Tampoco se requiere rescatar ese bit para los tres positivos en las ventanas MW ensayadas. El bit 512 no explica el hallazgo de Columba. La fotometría por píxel evita algunos fallos de `templfit` en el análisis posterior, mientras que la búsqueda y el MLE todavía seleccionan con H de `templfit`. Falta comparar ambas recetas en la detección sobre el mismo conjunto reservado.

### 8.2 Qué significa 136

La deduplicación de picos usa 40″ dentro de tesela y 55″ globales. Luego `is_known` significa distancia al vecino de la lista maestra < 180″. Conté **136 picos asociados, 87 cadenas distintas** de `nearest_known` antes de reconciliar alias. Phoenix, IKN, KDG61 y DDO190 aportan cuatro cada uno. Hay variantes como HS 117 y HS117. Un pico en un objeto extenso, una asociación casual y una recuperación de un sistema completo no son unidades intercambiables.

Los nombres de SkyDex recuperados incluyen Euclid-M81-UFD1, Euclid-M81-UFD2 y ESO245-G005-UDG1. La posición (147,726293°, 65,471301°) de [M81-Euclid-dwS1](https://zenodo.org/records/25407105) está en la lista de exclusión, pero no tiene pico del CSV a 3′. Forzar allí el ajuste MW en 102158788 da TS ≈ 49,98. Es distinto de una recuperación por el barrido. Tampoco hay coincidencia a 3′ con [Ursa Minor II](https://arxiv.org/abs/2611.16025), (196,1542°, 75,5724°), presente en la lista maestra. Su radio de unos 2,25′ y distancia de 20 kpc explican por qué sirve como control de alcance distinto del trío compacto exterior. No invalida sus tres recuperaciones.

De 96 filas sin coincidencia automática, el corte adicional de distancia a NGC y máscaras de anfitriones deja **cuatro** candidatas de aislamiento. La comparación homogénea aplicando el MLE MW a las cuatro da

| Tesela | Canal de entrada | Z | TS MW | r_h MW ″ |
|---|---|---:|---:|---:|
| 102038001 | LV | 8,0 | 71,73 | 41,68 |
| 102028223 | MW | 7,82 | 67,28 | 7,97 |
| 102028200 | MW | 6,9 | 50,26 | 21,39 |
| 102009182 | LV | 6,3 | 115,57 | 50,00, límite |

Columba es la más compacta de estas cuatro. El contraste MW sobre candidatas LV es exploratorio. Para sostener «único superviviente» se necesita una regla explícita que acepte o rechace a las cuatro y se pueda aplicar a un cielo simulado bajo la hipótesis nula. Las principales correcciones metodológicas afectan a la selección final, al recuento por sistema y a la declaración de cobertura total.

## 9. Reproducción en frío y figuras

Dos copias nuevas en `%TEMP%`, sin escribir dentro del original. Eliminé las seis salidas solo de cada copia, usé directorios de configuración Matplotlib separados y lancé desde cada raíz las dos órdenes siguientes con Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0 y Matplotlib 3.10.8. Las comprobaciones externas de FITS usaron Astropy 8.0.3 en otro proceso. El aviso de ajuste WCS al abrir inicialmente el cubo con eje de bandas se limitó a esa inspección externa. Usé los dos ejes celestes para las posiciones. El código de reproducción no necesitó llamadas a la red.

```text
python -B -W error::RuntimeWarning reproduce_all.py
python -B verify_bundle.py --verify-sums
```

| Entorno de entrada | rc de regeneración / verificador | Entradas exactas del manifiesto | Aserciones / contrafactuales / figuras | Advertencias / bytes stderr |
|---|---|---|---|---|
| Heredado, configuración gráfica temporal | 0 / 0 | 31/31 | 58/58, 5/5, 4/4 | 0 / 0 + 0 |
| OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1, PYTHONUTF8=1 | 0 / 0 | 31/31 | 58/58, 5/5, 4/4 | 0 / 0 + 0 |

Los dos ficheros de sumas son idénticos entre sí, SHA-256 `3cb1d7c2167eec4ff2f60a498956f6caf57a6588c529a560d41c61aabba526e5`. Las 31 entradas incluyen insumos. Solo se regeneran las cuatro imágenes y las dos salidas tabulares/JSON. En los textos de las copias, cero U+2013 y cero U+2014. La prueba negativa solicitada consistió en añadir un espacio al final del README de la segunda copia. El verificador rechazó esa discrepancia con rc = 2 y 46 bytes de stderr identificando README.md. Tras restaurarlo se revalidaron las 31 entradas. Ese stderr corresponde únicamente al control negativo.

**Invariancia acotada.** Ambos programas fijan internamente a 1 OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS y NUMEXPR_NUM_THREADS antes de importar las bibliotecas numéricas. El regenerador fija además VECLIB_MAXIMUM_THREADS a 1. La paridad cubre dos entornos de entrada que terminan con el mismo límite de hilos. Queda sin ensayar ejecución numérica genuinamente multihilo y portabilidad entre versiones. El verificador imprime el número de comprobaciones pasadas como numerador y denominador. Sus 58 comprobaciones y cuatro controles gráficos programáticos no validan por sí mismos las interpretaciones científicas.

Inspeccioné los cuatro [PNG regenerados](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2/figures/) a resolución nativa y los contrasté con el [JSON](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2/outputs/summary_results.json) y el [CSV del núcleo](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2/outputs/columba_euclid_1_core_stars.csv). Los cuatro llevan 299,9994 ppp por redondeo del formato PNG.

| Figura y dimensiones | Hallazgo de revisión visual y corrección concreta |
|---|---|
| 1, 3960 × 2640 | Los seis recortes de 28″ y el núcleo concuerdan con los FITS. En VIS+H destacan vecinos rojos al sur y al este. Los círculos de coincidencia usan posiciones Euclid. DECam mezcla 4, 6 y el pico adicional. Identificar fuentes por ID, mostrar centroides DES reales y añadir imagen residual con la misma orientación. |
| 2, 3660 × 2880 | El CMD muestra 16 H y dos flechas situadas en x = −0,35 por diseño. Mostrar límites individuales. El error azul del 18 rebasa el eje. En el panel b quedan fuera de marco tres valores amarillos de plantilla, IDs 17, 20 y 29, con g−r ≈ −0,73, −0,68 y −0,73. Faltan errores DES, en especial para 24. En c las curvas se normalizan cada una a su máximo y ocultan las diferencias absolutas entre metalicidades. En d la comparación se construye con valores prefijados y la barra vertical solo refleja el cambio de metalicidad escogido. |
| 3, 3660 × 2820 | La acumulada naranja visible acaba en 0,88 porque tres de 25 fuentes superan el borde de 0,72″. Aclarar los cortes de «sin filtrar». Los 100 ensayos del título incluyen N = 12. El panel d solo representa las series de 16 y 20, en total 66. Mostrar la tercera serie, los máximos de controles con búsqueda comparable y los tamaños efectivos. Sustituir «flat» por los recuentos de extendidas y sus errores. |
| 4, 3960 × 1740 | Los símbolos indican centros de teselas. No muestran su cobertura útil. La cifra 136 cuenta picos, los símbolos de Fornax se superponen casi por completo y la anotación roza la elipse del mapa. Reemplazar «NEW, 8.2σ» por «candidato, √TS local», y rotular R_GC y VPOS como condicionales a la distancia. El rango 254–305 kpc corresponde a modelos de distintas metalicidades. |

## 10. Condiciones para otra ronda

1. **Responsable del catálogo.** Congelar por producto la versión ESA, máscaras, omisiones, área efectiva y todos los pasos hasta la decisión final. Publicar internamente la correspondencia pico ↔ sistema, deduplicar alias, estimar asociaciones accidentales desplazando el catálogo y explicar las cuatro selecciones finales. Repetir con y sin los bits y con ambos métodos fotométricos en un conjunto reservado. Reabrir SIMBAD y actualizar el corte de prioridad.
2. **Responsable de fotometría.** Ajuste simultáneo por exposición o mosaico con PSF espacial, modelo extendido, fondo y vecinos, especialmente 3, 4, 6, 11 y el máximo adicional. Inyectar tanto estrellas de una isocrona como anfitrionas con nudos y grupos en campos comparables. Medir covarianzas, completitud y supervivencia hasta el máximo final. Conservar distribuciones de flujo de las no detecciones.
3. **Responsable de inferencia.** Ajustar conjuntamente posición, tamaño, membresía, población débil, binariedad, campo empírico y flujo multibanda. Contrastar las familias cercana, exterior, intermedia y 1–4 Mpc con la misma función de selección. Calibrar el máximo global en huellas reales o simuladas independientes y publicar la incertidumbre de esa calibración. La estabilidad frente al modelo de error es condición para sostener una distancia precisa.
4. **Prueba observacional decisiva.** Priorizar imagen profunda de alta resolución que separe los nudos y mida la secuencia por debajo del giro. Espectros de 10, 4, 22 y 24 y de los rojos 3 y 11 pueden separar absorción estelar a velocidad común de líneas nebulares extragalácticas. La distinción cúmulo/UFD requiere además química, dispersión intrínseca con control de binarias o evidencia dinámica equivalente, y validación externa. Nada de ello se presupone realizado.

La redacción sostenible hoy es «sobredensidad compacta candidata de fuentes mayoritariamente no resueltas en Euclid, con cuatro contrapartidas DES y distancia abierta». La candidatura merece seguimiento. No la incorporaría aún al inventario confirmado de satélites de la Vía Láctea ni al de galaxias resueltas del Volumen Local. Los apéndices conservan las mediciones de esta revisión sin depender de la carpeta de trabajo temporal.

## Apéndice A. Las 34 entradas MER dentro de 12″

Origen (85,512078°, −41,443763°). E positivo al este, N positivo al norte, en segundos de arco. F identifica la fotometría de R1 a 10,5″ y FM identifica además las que entran en su MLE. El signo ! indica la marca de espurio. A y η se definen en el apartado 4.1. Δc es el desplazamiento del centro gaussiano en píxeles. S es pico local sobre dispersión robusta del anillo, distinto del SNR de apertura. Los ajustes de muy baja señal o limitados por las cotas se conservan para mostrar las incertidumbres de identificación.

| ID | object_id MER | Uso | E ″ | N ″ | R ″ | FWHM ″ | e | A | η | Δc | S |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `-855116269414436332` | · | −1,22 | 0,47 | 1,30 | 0,421 | 0,794 | −1,091 | 0,908 | 0,93 | 1,8 |
| 2 | `-855119593414433122` | · | −0,32 | 1,62 | 1,65 | 0,369 | 0,167 | 0,478 | 0,433 | 0,05 | 11,6 |
| 3 | `-855114977414440162` | · | −1,57 | −0,91 | 1,81 | 0,417 | 0,241 | 0,395 | 0,569 | 0,07 | 4,3 |
| 4 | `-855117894414442567` | FM | −0,78 | −1,78 | 1,94 | 0,199 | 0,093 | 0,002 | 0,107 | 0,35 | 68,0 |
| 5 | `-855129453414437364` | · | 2,34 | 0,10 | 2,34 | 0,614 | 0,771 | 0,933 | 0,884 | 1,22 | 4,4 |
| 6 | `-855120249414445756` | F | −0,14 | −2,93 | 2,93 | 0,235 | 0,427 | −0,033 | 0,613 | 1,77 | 16,6 |
| 7 | `-855123993414428909` | FM | 0,87 | 3,14 | 3,26 | 0,202 | 0,166 | −0,008 | 0,128 | 0,12 | 35,1 |
| 8 | `-855118810414427677` | FM | −0,53 | 3,58 | 3,62 | 0,183 | 0,127 | −0,022 | 0,149 | 0,11 | 30,9 |
| 9 | `-855114078414447158` | · | −1,81 | −3,43 | 3,88 | 0,169 | 0,105 | −0,149 | 0,424 | 0,98 | 6,9 |
| 10 | `-855109614414430688` | FM | −3,01 | 2,50 | 3,91 | 0,202 | 0,113 | 0,004 | 0,061 | 0,05 | 198,5 |
| 11 | `-855125119414448787` | · | 1,17 | −4,02 | 4,18 | 0,340 | 0,201 | 0,405 | 0,376 | 0,19 | 57,2 |
| 12 | `-855113852414427097` | FM | −1,87 | 3,79 | 4,23 | 0,198 | 0,025 | −0,067 | 0,124 | 0,05 | 33,6 |
| 13 | `-855131704414446954` | F | 2,95 | −3,36 | 4,47 | 0,211 | 0,160 | 0,003 | 0,179 | 1,25 | 16,1 |
| 14 | `-855109867414447908` | F | −2,94 | −3,70 | 4,73 | 0,197 | 0,181 | 0,093 | 0,255 | 0,18 | 13,4 |
| 15 | `-855116915414450804` | F | −1,04 | −4,74 | 4,86 | 0,217 | 0,046 | −0,008 | 0,194 | 0,12 | 12,4 |
| 16 | `-855139763414436870` | FM | 5,12 | 0,27 | 5,13 | 0,199 | 0,261 | −0,069 | 0,354 | 0,15 | 17,1 |
| 17 | `-855101077414442218` | FM | −5,32 | −1,65 | 5,57 | 0,213 | 0,208 | 0,130 | 0,235 | 0,08 | 12,3 |
| 18 | `-855125867414452952` | FM | 1,37 | −5,52 | 5,68 | 0,195 | 0,207 | 0,002 | 0,325 | 0,05 | 9,5 |
| 19 | `-855097751414446001` | FM | −6,21 | −3,01 | 6,91 | 0,197 | 0,175 | −0,065 | 0,227 | 0,07 | 25,4 |
| 20 | `-855111142414419618` | F | −2,60 | 6,48 | 6,99 | 0,187 | 0,167 | 0,106 | 0,230 | 0,07 | 19,1 |
| 21 | `-855092999414434518` | · | −7,50 | 1,12 | 7,58 | 0,258 | 0,197 | 0,117 | 0,287 | 0,18 | 11,1 |
| 22 | `-855149556414440360` | FM | 7,77 | −0,98 | 7,83 | 0,198 | 0,094 | −0,018 | 0,102 | 0,09 | 65,2 |
| 23 | `-855151735414434517` | · | 8,35 | 1,12 | 8,43 | 0,377 | 0,330 | 0,394 | 0,410 | 0,15 | 43,2 |
| 24 | `-855150054414428614` | FM | 7,90 | 3,25 | 8,54 | 0,209 | 0,046 | −0,011 | 0,098 | 0,04 | 58,3 |
| 25 | `-855100279414456538` | FM | −5,53 | −6,81 | 8,77 | 0,195 | 0,075 | 0,018 | 0,184 | 0,15 | 30,7 |
| 26 | `-855150545414424502` | · | 8,03 | 4,73 | 9,32 | 0,410 | 0,302 | 0,613 | 0,629 | 0,04 | 5,9 |
| 27 | `-855149354414452197` | · | 7,71 | −5,24 | 9,33 | 0,702 | 0,213 | 0,980 | 0,666 | 0,12 | 10,8 |
| 28 | `-855084790414436378` | · | −9,71 | 0,45 | 9,72 | 0,675 | 0,564 | 1,379 | 0,787 | 1,17 | 7,4 |
| 29 | `-855136800414463259` | F | 4,32 | −9,23 | 10,19 | 0,209 | 0,214 | 0,063 | 0,231 | 0,28 | 14,9 |
| 30 | `-855159493414437026` | · | 10,45 | 0,22 | 10,45 | 0,221 | 0,181 | 0,021 | 0,239 | 0,15 | 7,6 |
| 31 | `-855111484414466342` | · | −2,51 | −10,34 | 10,64 | 0,285 | 0,208 | 0,173 | 0,350 | 0,16 | 15,1 |
| 32 | `-855158999414423092` | · | 10,31 | 5,23 | 11,57 | 0,420 | 0,179 | 0,499 | 0,486 | 0,22 | 12,6 |
| 33 | `-855161670414448658` | ! | 11,03 | −3,97 | 11,73 | 0,354 | 0,821 | 0,472 | 0,812 | 1,25 | 1,4 |
| 34 | `-855160886414451068` | · | 10,82 | −4,84 | 11,86 | 0,335 | 0,041 | 0,373 | 0,334 | 0,05 | 34,4 |

## Apéndice B. Fotometría independiente de los mismos objetos

Magnitudes AB corregidas de extinción, I/Y/J/H en aperturas 0,3″ corregidas a 0,7″ con Gaia, griz del ajuste simultáneo al cubo Legacy. El símbolo · indica flujo por debajo de 2σ y M advierte de píxeles nulos. S_H recoge la señal/ruido H empírica incluso en las no detecciones. La cifra de centésimas solo facilita cotejo. El error de fondo aproximado para señal alta es 1,086/SNR en magnitudes. Para objetos extendidos las aperturas y el ajuste puntual miden solo parte de la luz.

| ID | I₀ | Y₀ | J₀ | H₀ | g₀ | r₀ | i₀ | z₀ | S_H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | · | 25,22 | · | · | · | · | · | · | 0,0 |
| 2 | 25,87 | · | · | · | · | · | · | · | 0,9 |
| 3 | 26,67 | 25,11 | 23,98 | 23,40 | · | · | · | · | 20,3 |
| 4 | 24,42 | 24,19 | 23,77 | 24,34 | 25,03 | 24,39 | 23,67 | 24,18 | 8,5 |
| 5 | 26,69 | · | 25,28 | 25,91 | · | · | · | · | 2,0 |
| 6 | 24,83 | 25,44 | 24,60 | 24,65 | 24,56 | 24,18 | 23,79 | 24,21 | 6,4 |
| 7 | 25,04 | 25,42 | 24,86 | 25,19 | · | 25,80 | 24,59 | · | 3,9 |
| 8 | 25,69 | 25,63 | 25,52 | · | 25,56 | 25,68 | · | · | 1,5 |
| 9 | 27,60 | · | 25,99 | 25,88 | 25,63 | · | · | · | 2,1 |
| 10 | 23,28 | 23,04 | 23,10 | 23,14 | 23,95 | 23,49 | 23,09 | 23,04 | 25,7 |
| 11 | 23,73 | 22,90 | 22,58 | 22,41 | 24,39 | 23,77 | 23,16 | 22,86 | 50,5 |
| 12 | 25,48 | 25,40 | 25,77 | · | · | 25,36 | · | · | 1,9 |
| 13 | 25,85 | 25,53 | 25,78 | 25,47 | · | · | · | · | 3,0 |
| 14 | 26,25 | · | · | · | · | 25,60 | · | · | 0,0 |
| 15 | 26,03 | 25,62 | · | 25,58 | · | · | · | · | 2,7 |
| 16 | 26,32 | M | · | 25,71 | · | · | · | · | 2,4 |
| 17 | 26,41 | · | · | · | · | · | · | · | 1,4 |
| 18 | 26,41 | · | · | · | · | · | · | · | 0,7 |
| 19 | 25,83 | 25,64 | 25,64 | 25,15 | · | · | · | · | 4,0 |
| 20 | 25,97 | 25,66 | 25,35 | 24,97 | · | · | · | · | 4,8 |
| 21 | 26,04 | · | · | · | 25,51 | · | · | · | 0,2 |
| 22 | 24,76 | 24,64 | 24,51 | 24,76 | 25,68 | 25,00 | 24,81 | · | 5,8 |
| 23 | 23,98 | 22,61 | 22,12 | 21,67 | · | 24,15 | 23,05 | 22,83 | 99,7 |
| 24 | 24,46 | 24,01 | 24,11 | 24,14 | 25,33 | 24,54 | 24,67 | 24,42 | 10,2 |
| 25 | 25,42 | · | 24,97 | 25,64 | · | · | · | · | 2,6 |
| 26 | 26,07 | 24,76 | 24,92 | 25,29 | · | · | · | · | 3,6 |
| 27 | 23,59 | 22,88 | M | 22,59 | 23,79 | 22,82 | 22,53 | 22,48 | 42,9 |
| 28 | 25,36 | 23,95 | 23,85 | 23,71 | 24,24 | 24,36 | · | 24,38 | 15,2 |
| 29 | 25,81 | 25,79 | 25,80 | · | 25,76 | · | · | · | 0,4 |
| 30 | 26,30 | · | · | · | · | · | · | · | 0,3 |
| 31 | 25,25 | 24,67 | 24,88 | 24,64 | 25,35 | 25,84 | · | · | 6,5 |
| 32 | 25,59 | 24,30 | 24,68 | 24,88 | · | · | · | · | 5,2 |
| 33 | 27,21 | · | · | 25,73 | · | · | · | · | 2,4 |
| 34 | 24,25 | 22,58 | 22,26 | 21,89 | · | 24,82 | 23,61 | 22,87 | 81,5 |

## Apéndice C. Máximos VIS adicionales

Orden por altura suavizada S_s sobre la dispersión robusta del recorte de búsqueda. Parámetros medidos en los píxeles sin suavizar, como en A. El identificador P es local. Los máximos se detectan en una malla discreta y no tienen automáticamente la condición de fuente astronómica separada.

| Pico | E ″ | N ″ | S_s | FWHM ″ | e | A | η | Δc px |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | 0,171 | −2,516 | 39,8 | 0,213 | 0,023 | −0,014 | 0,071 | 0,44 |
| P02 | −10,029 | 0,584 | 15,8 | 0,491 | 0,414 | 0,638 | 0,572 | 1,50 |
| P03 | 5,271 | 1,184 | 10,1 | 0,211 | 0,164 | −0,158 | 0,306 | 0,21 |
| P04 | −2,929 | −4,616 | 9,2 | 0,179 | 0,345 | −0,185 | 0,418 | 0,50 |
| P05 | 6,571 | 8,284 | 8,5 | 0,247 | 0,237 | 0,095 | 0,419 | 0,24 |
| P06 | 6,171 | −1,016 | 8,0 | 0,163 | 0,054 | −0,223 | 0,470 | 0,30 |
| P07 | 2,071 | −0,116 | 7,8 | 0,166 | 0,194 | −0,028 | 0,351 | 0,48 |
| P08 | 2,171 | 11,284 | 7,7 | 0,298 | 0,149 | 0,162 | 0,417 | 0,21 |
| P09 | −8,129 | −5,016 | 7,6 | 0,242 | 0,386 | 0,030 | 0,478 | 0,26 |
| P10 | −2,629 | 1,384 | 7,4 | 0,205 | 0,037 | −0,366 | 0,450 | 0,23 |
| P11 | −5,129 | −4,616 | 7,2 | 0,169 | 0,385 | −0,009 | 0,525 | 0,05 |
| P12 | 0,671 | −3,416 | 7,2 | 0,531 | 0,698 | 2,645 | 0,943 | 1,77 |
| P13 | 2,971 | −3,016 | 6,7 | 0,451 | 0,773 | 0,393 | 0,548 | 1,25 |
| P14 | −4,729 | 5,184 | 6,1 | 0,202 | 0,184 | −0,006 | 0,453 | 0,43 |
| P15 | 0,571 | −0,616 | 5,8 | 0,222 | 0,310 | 0,007 | 0,516 | 0,54 |
| P16 | −9,729 | 1,184 | 5,7 | 0,499 | 0,646 | 1,651 | 0,865 | 1,65 |
| P17 | −1,729 | 2,884 | 5,6 | 0,182 | 0,228 | −0,243 | 0,539 | 0,44 |
| P18 | −0,329 | −11,716 | 5,6 | 0,230 | 0,135 | −0,158 | 0,340 | 0,43 |
| P19 | 2,471 | 2,384 | 5,2 | 0,248 | 0,013 | 0,084 | 0,441 | 0,32 |
| P20 | −0,529 | −7,116 | 5,1 | 0,139 | 0,725 | −0,601 | 0,817 | 0,26 |

## Apéndice D. Huellas de los FITS recuperados de los archivos

Comparación íntegra con las entradas del manifiesto del expediente. Los nombres indican cómo se asociaron los productos en el directorio de datos.

```text
c4aa7a612093330f202693ddf148384a51141c069836f264045461d6c387cf90  columba_euclid_VIS.fits
c3cc2baabadba5a9acdc2993bf6ab7eca1f31304db0b4cc9d3f7fba56caddf90  columba_euclid_NIR_Y.fits
aebd8185961fd4fdc4219046859e571d1ee3757f76bf7dcb64a96c13321751c6  columba_euclid_NIR_J.fits
b564ba845eb01adaa863fb4bab70d33e3fcde45ea2ea2416088bd2d047df6e95  columba_euclid_NIR_H.fits
66c4e0031dc4f5be87fd4a95d9d6c1725477419d973b68862689820cc7ef2c00  fornax_7_euclid_VIS.fits
a640e238594fa7d22536141fb3a27a3594217126284d0fe7627b50e91e5dde68  eridanus_v_euclid_VIS.fits
182f66aa40c9293d828f02911da90d11da6417d4f392bf01a188a2feb1e3dccb  eridanus_vi_euclid_VIS.fits
8d83e643d488be1ed8ab8e259a1021d7dc71b4bbc233d0a54022f1690fadeaf0  columba_decam_lsdr10_griz.fits
```

## Apéndice E. Instantánea de SkyDex y productos ESA

Cabeceras públicas de los 50 PR abiertos en la consulta del 20 de diciembre de 2026 a las 05:53:01 UTC. Cada enlace incorpora los 40 caracteres de la huella Git. El segundo inventario de la rama principal se fijó en el mismo minuto y la API confirmó que no estaba truncado. La verificación se hizo sobre esos contenidos, que pueden diferir de los actuales.

| PR y commit | PR y commit | PR y commit | PR y commit | PR y commit |
|---|---|---|---|---|
| [#2176 · 39254fc4d45f](https://github.com/macrogrants/skydex/pull/2176/commits/39254fc4d45f96347bc86b0f9059b5cdee2586b6) | [#2550 · 6fac446eeb20](https://github.com/macrogrants/skydex/pull/2550/commits/6fac446eeb20440d2c99ba363c88b8fee3f29ac6) | [#2560 · bcb9e5e990b2](https://github.com/macrogrants/skydex/pull/2560/commits/bcb9e5e990b27490c118b46537180a56b83e595d) | [#2570 · c8c2c6a5f8c6](https://github.com/macrogrants/skydex/pull/2570/commits/c8c2c6a5f8c6ff9d66b5713d2f33906c55188d05) | [#2580 · 354ee6fa7d15](https://github.com/macrogrants/skydex/pull/2580/commits/354ee6fa7d159ef44de3d603a1b55838ca224679) |
| [#2304 · 185bd1f1fb1c](https://github.com/macrogrants/skydex/pull/2304/commits/185bd1f1fb1c21af6fb2c4feecdfbeb848c532ae) | [#2551 · ee250f217cd2](https://github.com/macrogrants/skydex/pull/2551/commits/ee250f217cd243e3d11b9993157198005ccf2ee4) | [#2561 · 33d4f0c28dd2](https://github.com/macrogrants/skydex/pull/2561/commits/33d4f0c28dd29799e3b28ab7ee5567b70a4ac3f0) | [#2571 · dfb1abcf4bc0](https://github.com/macrogrants/skydex/pull/2571/commits/dfb1abcf4bc0acb9de3daf795576f359d8ec2ed2) | [#2581 · 40b55edaf88e](https://github.com/macrogrants/skydex/pull/2581/commits/40b55edaf88ed62d9988e889236e7cca8c9c2830) |
| [#2376 · 197d38978be7](https://github.com/macrogrants/skydex/pull/2376/commits/197d38978be776c4df5f78bf8927347f7ef7b8c9) | [#2552 · 66f6ba6c71ac](https://github.com/macrogrants/skydex/pull/2552/commits/66f6ba6c71acb20e0408cbbce57d9fd206341e05) | [#2562 · 351279be1f20](https://github.com/macrogrants/skydex/pull/2562/commits/351279be1f2008e6ea5455abbd746af0f6112871) | [#2572 · c852c1b7286d](https://github.com/macrogrants/skydex/pull/2572/commits/c852c1b7286d7b099e091a7a1675e6fdd0bc0d21) | [#2582 · 1d2607c688ab](https://github.com/macrogrants/skydex/pull/2582/commits/1d2607c688abcb987797330e0dde034f11ac791e) |
| [#2401 · 98cdda21a977](https://github.com/macrogrants/skydex/pull/2401/commits/98cdda21a977fd625479b1290383cf7fdc0c28d2) | [#2553 · fe4819059507](https://github.com/macrogrants/skydex/pull/2553/commits/fe4819059507740f7a571cc93ea58bbaec315a1f) | [#2563 · a107b74ed9c9](https://github.com/macrogrants/skydex/pull/2563/commits/a107b74ed9c980d7f6e101a1ea6cd211bf54dc4a) | [#2573 · 1fc2977e51ba](https://github.com/macrogrants/skydex/pull/2573/commits/1fc2977e51ba3dc3f60ce9e3c446e4756fdd05e9) | [#2583 · bd231c03a810](https://github.com/macrogrants/skydex/pull/2583/commits/bd231c03a8101aeaf04f94e320b9070dc4f26f4b) |
| [#2407 · 4b4625222ff6](https://github.com/macrogrants/skydex/pull/2407/commits/4b4625222ff6301aa7a66eafe6cc9699b4c655f8) | [#2554 · 38d9ca92d0e6](https://github.com/macrogrants/skydex/pull/2554/commits/38d9ca92d0e6d7dcff4af611bcdadad0654d9db7) | [#2564 · e16e540bd69e](https://github.com/macrogrants/skydex/pull/2564/commits/e16e540bd69e6fbe6e3a5b373b6d126ca98ec8ba) | [#2574 · 9516340fae3b](https://github.com/macrogrants/skydex/pull/2574/commits/9516340fae3b256ca4dd7351f437a50c14354809) | [#2584 · 37a59955944d](https://github.com/macrogrants/skydex/pull/2584/commits/37a59955944dc86edacb8635ba9f80a23a1d0fbd) |
| [#2482 · 40da1f5a9bd8](https://github.com/macrogrants/skydex/pull/2482/commits/40da1f5a9bd811b7b63c6762dd2ae1c2f330d800) | [#2555 · 202c6e5e3eb5](https://github.com/macrogrants/skydex/pull/2555/commits/202c6e5e3eb5b64e21bf9e2795209624bb5c51b4) | [#2565 · 592022c82386](https://github.com/macrogrants/skydex/pull/2565/commits/592022c82386d561843b0e198ac76c70f9b66186) | [#2575 · b61fb5dd7434](https://github.com/macrogrants/skydex/pull/2575/commits/b61fb5dd7434dc4c68067cb80b4ab68c1f24e340) | [#2585 · 1c1e87e51507](https://github.com/macrogrants/skydex/pull/2585/commits/1c1e87e515078fec03cd8a9446b57488b5809fda) |
| [#2510 · a5ddd25afbbc](https://github.com/macrogrants/skydex/pull/2510/commits/a5ddd25afbbc00f71cf26b131ba1389fc9b82b2d) | [#2556 · ddf664a6f407](https://github.com/macrogrants/skydex/pull/2556/commits/ddf664a6f4071a8179753d84155871e656b0e362) | [#2566 · bc8709f966b6](https://github.com/macrogrants/skydex/pull/2566/commits/bc8709f966b6a02fc2c7636336190e560d98c857) | [#2576 · 8703f6fd5b49](https://github.com/macrogrants/skydex/pull/2576/commits/8703f6fd5b4968a7d3e27b350685423c201f8b4d) | [#2589 · 91e142ab000e](https://github.com/macrogrants/skydex/pull/2589/commits/91e142ab000ebf36f7cbc0c29a73d39cec3bedc5) |
| [#2547 · c6e39b322f0e](https://github.com/macrogrants/skydex/pull/2547/commits/c6e39b322f0ec9da484ab028fee429dad33646dc) | [#2557 · 157f0942afff](https://github.com/macrogrants/skydex/pull/2557/commits/157f0942afffae8198e6217fe9233511642633b3) | [#2567 · 8de995ec53d0](https://github.com/macrogrants/skydex/pull/2567/commits/8de995ec53d075e96d574f5818c6174aba68afd5) | [#2577 · c6926a9d3efe](https://github.com/macrogrants/skydex/pull/2577/commits/c6926a9d3efe621d5de36004db7a2c190e7a4e8f) | [#2592 · 47255c214f09](https://github.com/macrogrants/skydex/pull/2592/commits/47255c214f092ca7cc1fc1df92aa054390418b42) |
| [#2548 · b83416886419](https://github.com/macrogrants/skydex/pull/2548/commits/b83416886419570d94b70599bd5788656cdd712b) | [#2558 · bceafbf753a1](https://github.com/macrogrants/skydex/pull/2558/commits/bceafbf753a1c0ff8b82d11f19a4300d904ba365) | [#2568 · f11fef5fcf49](https://github.com/macrogrants/skydex/pull/2568/commits/f11fef5fcf4927ef38a15d1534571bc8a3afa10d) | [#2578 · 6fbdef48d3c0](https://github.com/macrogrants/skydex/pull/2578/commits/6fbdef48d3c01a0679555a8c8fe68928127b70ed) | [#2593 · 67a366022dd1](https://github.com/macrogrants/skydex/pull/2593/commits/67a366022dd1346fbe6d16a5c5d101e7dc2905ac) |
| [#2549 · 75a94eed348c](https://github.com/macrogrants/skydex/pull/2549/commits/75a94eed348c07fc2337ee878b30fad161e39062) | [#2559 · 190107d108a4](https://github.com/macrogrants/skydex/pull/2559/commits/190107d108a447708f629dfe968c09146470519c) | [#2569 · 6085d71e711e](https://github.com/macrogrants/skydex/pull/2569/commits/6085d71e711e2dc607da6c4be6cc3c448f28548d) | [#2579 · 468ee11b43ab](https://github.com/macrogrants/skydex/pull/2579/commits/468ee11b43abf763547bc7994af78c08ac7ff800) | [#2594 · 0ed12201f198](https://github.com/macrogrants/skydex/pull/2594/commits/0ed12201f19880f94c7beae18cd5d6a482088e87) |

Para recuperar los siete recortes espaciales, estos son los nombres de producto que devolvió ESA. La ruta absoluta se obtiene de la consulta del apartado 2.

- `EUC_MER_BGSUB-MOSAIC-VIS_TILE102021940-192A4C_20250729T203920.689210Z_00.00.fits`
- `EUC_MER_BGSUB-MOSAIC-NIR-H_TILE102028223-226135_20250725T041006.616751Z_00.00.fits`
- `EUC_MER_BGSUB-MOSAIC-NIR-J_TILE102028223-6C237E_20250725T040603.109217Z_00.00.fits`
- `EUC_MER_BGSUB-MOSAIC-NIR-Y_TILE102028223-2F002C_20250725T040902.881982Z_00.00.fits`
- `EUC_MER_BGSUB-MOSAIC-VIS_TILE102028223-911E8_20250725T102855.033866Z_00.00.fits`
- `EUC_MER_BGSUB-MOSAIC-VIS_TILE102036729-EBB6FB_20250731T153915.413611Z_00.00.fits`
- `EUC_MER_BGSUB-MOSAIC-VIS_TILE102037979-D7257F_20250816T071238.276462Z_00.00.fits`
