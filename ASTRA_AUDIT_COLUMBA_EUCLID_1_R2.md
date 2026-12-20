VERDICT: ASTRA_NEEDS_FIX | Columba-Euclid-1: A · E1 · [OBJ] | Distancia extrema e hipótesis UFD: S · E1 · [OBJ] | Método Euclid DR1: A · E1 · [INFRA]
# Columba-Euclid-1 · Dictamen científico independiente de la ronda R2

**20 de diciembre de 2026 · Wave 8, frente 40 · Euclid J054202.9-412637**  
Centro ICRS (85,512078°, −41,443763°), tesela 102028223. Revisión de [R2](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/REPORT.md), cotejada con [R1](ASTRA_AUDIT_COLUMBA_EUCLID_1_R1.md) y la [escala v1.0](../../DISCOVERY_CLASSIFICATION_SCALE.md). En las referencias numéricas, L designa una línea del programa sellado de R2 salvo que se indique otro fichero. La posición ya era conocida durante el arbitraje. [Programa](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/reproduce_all.py) · [Resultados](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/outputs/summary_results.json) · [Verificador](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/verify_bundle.py).

**Recomiendo conservar la candidatura y corregir el expediente antes de certificarlo.** El máximo local es real en el catálogo, las imágenes muestran un exceso de fuentes estrechas y DES recupera los cuatro componentes más brillantes de la selección fotométrica. El paquete se regenera íntegramente. Persisten errores materiales que cambian la lectura física y la evaluación del método.

| Decisión que afecta al dictamen | Comprobación reproducible | Acción mínima |
|---|---|---|
| Luminosidad y masa totales | Los tres pares publicados salen al usar fracción radial 1. El texto afirma que se usó 0,6345. A DM 22,25 la diferencia ilustrativa es de 0,57 mag y unos 333 M☉. | Corregir el modelo de recuento o limitar las cifras a la normalización de apertura. Regenerar las dependencias de §6. |
| Recuperación de Fornax 7 | El 15,55 procede de un pico sin asociación a 55,27′ de Fornax 7. El pico correcto tiene 8,30. | Vincular cada control por identidad y posición, revisar el desplazamiento del catálogo y los anfitriones de §8. |
| Interpretación de población y controles | El código no ha ajustado nudos H II, grupos o lentes. Las tres transferencias tampoco justifican un suelo irreducible de error. | Separar las pruebas hechas de las hipótesis abiertas y corregir el giro de la secuencia principal. |
| Magnitudes y ángulos de las figuras | Para Eridanus VI se dibujan 15 pc en lugar de los 37 pc publicados. El ángulo respecto al plano polar lleva el rótulo de la normal. | Corregir datos de referencia, ejes y recortes descritos en §9. |
| Trazabilidad | Hay resultados prefijados, leyendas y razones de calificación que pueden contradecir los datos. | Unificar la procedencia de las cifras y validar cada proposición, según §§1, 5 y 10. |

## 1. Alcance, retiradas y clasificación

**Formulación que avalo.** En Euclid DR1 hay una sobredensidad compacta candidata de fuentes mayoritariamente no resueltas en la selección VIS, con cuatro contrapartidas brillantes en DES DR2. No he identificado un antecedente inequívoco de la agrupación en el material examinado. Siguen abiertas la prioridad absoluta, la asociación física, la distancia y la naturaleza del sistema.

Revisé [REPORT](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/REPORT.md) L15 a 24, [README](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/README.md), las ramas de clasificación y resultados del JSON, los títulos, rótulos y leyendas de los cuatro PNG y la [hoja de cierre](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/CAPA6_FORENSIC_AUDIT.md). Las citas históricas aparecen como retiradas. No encontré que se volviera a afirmar en positivo ninguno de los seis enunciados literales objetados. Hay reservas sobre los sustitutos.

| Objeción de R1 | Resultado en R2 |
|---|---|
| Descubrimiento confirmado, satélite confirmado | Ambos retirados. La distancia queda abierta. «Unpublished» y «rigorously established» siguen excediendo el alcance de la búsqueda de precedencia, incluida la portada. |
| Luz difusa independiente a 3σ | Retirada, sin exclusión válida de una anfitriona débil. Faltan las correcciones de método de §5. |
| Cobertura del 100 % de DR1 | Retirada. Se distinguen índices de tesela de área útil. Hay que separar productos, filas, centros vetados y búsquedas efectivamente ejecutadas. |
| 136 sistemas distintos | Retirada. Son picos. Las 69 claves incluyen los tres controles. Las frases que suman estos a los 69 o afirman recuperación ciega requieren corrección. |
| Único superviviente y significación global de 8σ | Retirados. Se muestran cuatro, se reserva √TS al contraste local y se declara sin calibrar el máximo de la encuesta real. |

### 1.1. Tres proposiciones independientes

| Proposición y grado | Justificación y condición de revisión |
|---|---|
| **A · E1 · [OBJ]** · concentración compacta | Señal singular, medible y útil para dirigir seguimiento. Los cuatro emparejamientos DES confirman componentes. Falta repetir con datos complementarios la concentración de una población y discriminar mezclas, galaxias compactas y fluctuaciones seleccionadas. Una reducción que la disuelva en vecinos o identifique su antecedente cambia la afirmación. |
| **S · E1 · [OBJ]** · hipótesis extrema | Solo para una galaxia ultradébil del halo de la Vía Láctea a unos 282 kpc, r_h de unos 11 pc y luminosidad del orden de M_V = −1, con evidencia de dominio de materia oscura. Sería un caso de referencia para la frontera cúmulo/galaxia más lejos que Eridanus VI. S mide impacto potencial. No adjudico un récord de distancia, membresía, materia oscura o probabilidad alta. Un cúmulo o una distancia de 646 kpc invalidarían esa conjunción. |
| **A · E1 · [INFRA]** · barrido | La búsqueda produce una lista reproducible y recupera tres referencias útiles. Falta medir generalización, pureza, completitud y área efectiva con selección congelada. Una caída de rendimiento fuera de los campos de desarrollo obligaría a revisar el impacto. |

E1 admite señal y medición aún expuestas a explicaciones rivales. Para E2 la escala exige que el contraste y los controles cubran la afirmación concreta. Otra reducción de las mismas exposiciones y la paridad de archivos no proporcionan validación externa. E3 requiere recuperación externa o aceptación verificable del resultado. E4 exige seguimiento decisivo, confirmación externa y exclusión cuantitativa de alternativas físicas plausibles. Los dominios de las tres proposiciones son válidos. La salida de R2 imprime puntos ASCII en lugar del separador «·» de la escala. El verificador admite además E0, ajeno a v1.0, aunque ninguna calificación emitida lo usa.

### 1.2. Qué decide realmente `classify_scale_v1()`

**Cierre parcial.** Ejecuté la función de la copia sin alterar los programas. L790 a 885 ramifican las etiquetas y L1894 a 1908 construyen sus entradas. Obtuve A/E1, S/E1 y A/E1 con los datos del paquete. Los cinco escenarios de [verify_bundle.py](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/verify_bundle.py) L337 a 365 cubren antecedente, fallo de controles, fallo de TS y morfología, ascenso a E2 y espectroscopia. Solo se llega a seis contando también el caso de referencia. El mensaje de salida y el README deben indicar cinco contrafactuales.

| Cambio de entradas en memoria | Resultado observado |
|---|---|
| 3 DES, 125 controles, fracción 0,008, equivalente a 1/125 | A · E1 para el objeto, con la justificación aún fijada en 4 DES y 0/200. |
| Cero DES | B · E1 para el objeto y para la hipótesis. |
| Cero claves de referencia | C · E1 para el método. |
| Espectroscopia y SIMBAD resueltos, sin estabilidad ni calibración reservada | A · E4 para el objeto. |
| Lo anterior más estabilidad | También S · E4 para la hipótesis, sin entradas sobre dinámica, química, validación externa o rivales. |

Los cuatro indicadores de SIMBAD, estabilidad, calibración reservada y espectroscopia son `False` literales. Hoy son conservadores. La segunda rama hereda S de la primera y de la ausencia de antecedentes sin leer distancia, tamaño o luminosidad. La tercera depende del TS de Columba y del número de claves, sin comprobar el trío. Las razones contienen cifras y estados fijos incluso cuando cambia la etiqueta. Una coincidencia previa tampoco acredita automáticamente E2. Las condiciones numéricas locales son decisiones de los autores, no umbrales universales de la escala.

Exigir que los resultados calculables provengan de las tablas y que las decisiones de impacto y la evidencia externa se declaren con referencia y fecha. Separar parámetros de modelo de resultados. Entre los ejemplos del segundo tipo están el texto del bit 512 (L1948), las identificaciones por tesela (L1872 a 1876), SIMBAD y NED (L2061 a 2062) y varias anotaciones de las figuras. La mediana E(B−V) de 0,045162 (L1131) coincide al medirla. Las correcciones históricas −0,113193 y −0,650840 (L1619) se introducen como constantes. Etiquetarlas como referencia congelada o volver a derivarlas. Probar también el contenido de cada justificación y las condiciones negativas para E4.

## 2. Procedencia y autenticidad de las imágenes

**Cerrado para los mosaicos utilizados.** Descargué de nuevo los productos públicos y contrasté sus bytes con los ficheros firmados. Resultado de **43/43 SHA-256 idénticos**, incluidos los ocho de la comparación original. Una respuesta vacía de J de Eridanus VI se descartó y la nueva descarga completa de 786 240 bytes coincidió. Contrasté estructura, dimensiones, filtros, cabeceras, WCS y escala fotométrica. Son recortes de mosaicos procesados, con fondo sustraído en Euclid. No se ha repetido una reducción desde exposiciones de detector.

| Procedencia | Insumos verificados |
|---|---|
| [Archivo ESA Euclid](https://eas.esac.esa.int/tap-server/tap) y [recortes SAS](https://eas.esac.esa.int/sas-cutout/cutout) | 4 I/Y/J/H de 45″ de radio y VIS de 120″ en (85,512049°, −41,443649°). 3 VIS en positivos, 9 Y/J/H de 22″ en esos controles y 24 Y/J/H de 3,5″ en las ocho referencias. Píxel remuestreado de 0,1″. MAGZERO 24,5 / 29,8 / 30,1 / 30,0. |
| [Legacy Surveys DR10](https://www.legacysurvey.org/viewer/fits-cutout?ra=85.512049&dec=-41.443649&size=900&layer=ls-dr10&pixscale=0.262&bands=griz) | 2 cubos griz, lados 240 y 900 píxeles, 0,262″ por píxel. Punto cero AB 22,5 para nanomaggies. |
| [Catálogos ESA](https://eas.esac.esa.int/tap-server/tap) | Consulta de `dr1.mer_catalogue_wide_survey` en 85,45° a 85,58° y −41,50° a −41,39° para la tesela. 4 771 filas. Las 34 dentro de 12″ coinciden en identidad y orden radial. La siguiente está a 12,086″. Cotejé los identificadores con ambas tablas PHZ. |

El regenerador trabaja con WCS local y lectura FITS propia. Mi contraste paralelo utilizó Astropy/WCS, distancias esféricas y ajustes numéricos independientes. La fidelidad al producto de archivo deja abiertos variación espacial de PSF, píxeles correlacionados y mezclas entre fuentes.

## 3. Precedencia y significado del campo

### 3.1. Delta de SkyDex desde las 05:53 UTC

**Corte actualizado a las 07:02:18 UTC.** En la [API de PR de SkyDex](https://api.github.com/repos/macrogrants/skydex/pulls?state=all&sort=updated&direction=desc&per_page=100) comprobé todos los abiertos y los 100 más recientemente actualizados, que retrocedían hasta las 23:36:55 UTC del día 19. Las 50 cabeceras de R1 continúan abiertas y conservan sus identificadores de revisión. Ahora hay 51 abiertas. Filtré por apertura o fusión a partir de las 05:53:00 UTC, incluyendo el mismo minuto inicial.

| PR y revisión examinada | Apertura UTC | Fusión UTC | Blanco y distancia mínima al centro de Columba |
|---|---|---|---|
| [#2595 · 68b96de45de4](https://github.com/macrogrants/skydex/pull/2595/commits/68b96de45de45cc6a9bb34348108ae964561051f) | 05:53:44 | 05:55:30 | TOI-6257 b, 142,63° |
| [#2596 · 807c1b10f4cd](https://github.com/macrogrants/skydex/pull/2596/commits/807c1b10f4cd22e05e9df54a84a506533c1c20ef) | 06:12:04 | abierto | Estrella de Tabby, 153,66° |
| [#2597 · 0a7831fc1046](https://github.com/macrogrants/skydex/pull/2597/commits/0a7831fc10464a9a355a78092414f90616a11e08) | 06:28:50 | 06:30:33 | DTN0017 y DTN0018, 18 y 10 posiciones, mínimos de 85,06° y 84,74° |
| [#2598 · 417e33e62a11](https://github.com/macrogrants/skydex/pull/2598/commits/417e33e62a11a5a88a70bfea23efe9ba97e7310b) | 06:42:16 | 06:44:16 | DECam J2321+2055, NVSC182, 6 posiciones, 107,33° |

La [comparación de la rama principal](https://github.com/macrogrants/skydex/compare/3fafd9e88a8a172279fd6bd216143b9cfa5194a8...98b79f4e52ea633fb169c524c3773e5668e563ce) abarca ocho commits. La lista comparativa de GitHub se cortaba en 300 ficheros. Cotejé los dos árboles recursivos completos, de 28 961 y 27 428 rutas. Hay 1 350 archivos retirados y 31 incorporados o cambiados, los 30 de los tres PR fusionados y el registro de fechas. Verifiqué los contenidos por identificador Git de los 36 archivos de los cuatro PR, revisé títulos, descripciones, texto, nombres, número de tesela y posiciones tabuladas en decimal y sexagesimal. Las distancias son esféricas. Los 15 gráficos binarios se contabilizaron sin OCR. **Ninguna nueva identificación a 180″** en esta actualización. El resultado se limita al repositorio y al corte citados.

### 3.2. Bibliografía y anexos

El [expediente de precedencia](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/data/gate_v0_exclusion_audit.json) está fechado a las 06:06 UTC y resume el trabajo previo. Distingo la base documental de R1, con 686 identificadores, 48 fuentes completas de arXiv, metadatos de 468 depósitos de Zenodo y muestras de sus anexos, de la actualización efectuada aquí. No se puede equiparar ese alcance con una búsqueda bibliográfica exhaustiva ni con haber leído 468 conjuntos de datos. Conservé R1 como referencia para las búsquedas de LVDB, VizieR, GALEX, HIPASS, literatura y depósitos allí descritas. En esta ronda contrasté de nuevo los trabajos y tablas decisivos de [Fornax 7](https://arxiv.org/abs/2609.14535), [Gatto et al.](https://arxiv.org/abs/2611.16025) y [Eridanus VI](https://arxiv.org/abs/2612.10813). Ninguno identifica este sistema en el centro auditado.

### 3.3. Comprobaciones en línea del 20 de diciembre

- **SIMBAD pendiente.** Consulté [SIMBAD del CDS](https://simbad.cds.unistra.fr/simbad/sim-coo?Coord=85.512078%20-41.443763&Radius=3&Radius.unit=arcmin) y [CfA](https://simbad.cfa.harvard.edu/simbad/sim-coo?Coord=85.512078%20-41.443763&Radius=3&Radius.unit=arcmin) por posición y sus vías TAP [SIMBAD del CDS](https://simbad.cds.unistra.fr/simbad/sim-tap) y [CfA](https://simbad.cfa.harvard.edu/simbad/sim-tap). Entre las 06:29 y las 06:46 UTC probé coordenadas decimales y sexagesimales, 3′ y reintento de 1′, GET y POST. Hubo respuestas 404 en CDS, 503 y esperas agotadas a 45 s en CfA. El alias de Estrasburgo tampoco dio tabla. No obtuve una respuesta científica válida. El valor defendible es nulo en el sentido de dato ausente, nunca cero coincidencias. `PENDING_SERVICE_OUTAGE` describe un fallo observado desde aquí, sin acreditar una caída general. Para repetir, recuperar identificador, tipo y posición y revisar asociación por objeto.
- **[NED TAP](https://ned.ipac.caltech.edu/tap/).** Repetí el cono de 180″ en `objdir`. Hay 175 entradas, sin z informado en las filas del cono. La más cercana es [WISEA J054203.84-412642.3](https://ned.ipac.caltech.edu/byname?objname=WISEA%20J054203.84-412642.3) en (85,5160227°, −41,4450938°), a 11,6734″ del centro y 0,184″ del ID 34. Es compatible con ese objeto rojo. No identifica la agrupación.
- **[Gaia Archive](https://gea.esac.esa.int/archive/).** 57 fuentes DR4 en 3′, la primera a 35,65″. Ninguna proporciona movimiento propio o paralaje del núcleo. Los cuatro emparejamientos de componentes con DES se verifican en §4.3. La presencia de fuentes en un catálogo no decide por sí misma la precedencia de la asociación.

Consulta geométrica reproducible para SIMBAD, cambiando `basic` y los campos por `objdir` y `prefname, ra, dec, z` en NED.

```sql
SELECT TOP 1000 main_id, ra, dec, otype
FROM basic
WHERE 1 = CONTAINS(POINT('ICRS',ra,dec),
                   CIRCLE('ICRS',85.512078,-41.443763,0.05))
```

## 4. Morfología, mezclas y fotometría

### 4.1. Muestras, referencias Gaia y PSF

Cotejé los 34 `object_id` de [MER y PHZ](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/data/columba_core34_mer_phz.csv) con [la salida del núcleo](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/outputs/columba_core34_morphology_and_photometry.csv). El apéndice A permite comprobarlos uno por uno. Se conservan 12 FM (fotometría y selección espacial), 6 F (solo fotometría), 15 OTHER y 1 SPUR. El 33, a 11,727″, tiene `spurious_flag=1`. La selección de 18 exige R ≤ 10,5″, flujo VIS PSF > 0,04 μJy, dμ = `mumax_minus_mag` < −2,45, ausencia de los bits 4, 8 y 16 y ausencia de marca espuria. Los 17 dentro de 10″ excluyen al 29. Las 62 entradas del ajuste a 120″ y sus 17,70 miembros efectivos son magnitudes diferentes.

**Referencias.** Reobtuve las ocho posiciones de [Gaia8](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/data/columba_gaia8_psf_calibrators.csv) con 25″ < R < 109″, flujo VIS de 8 a 110 μJy, probabilidad puntual > 0,95, calidad < 4, sin espurios y vecino a ≥ 2″. Ocupan 35,648″ a 97,521″, vecino mínimo 2,024″. El 10 queda fuera. Las ocho encuentran fuente DR4 a 0,008″ a 0,136″ sin propagación de época. Dos precisiones de catálogo importan.

1. Los ocho identificadores MER aparecen en DR3, siete idénticos en DR4. G7 pasa de `4804660204706799616` a `4804660209004472192` en la asociación posicional a 0,0326″. Congelar ambas versiones, épocas y separaciones.
2. G1, `4804659483152293120`, figura en `gaiadr3.qso_candidates` con `redshift_qsoc=2,04225` y probabilidad DSC combinada de cuásar 0,739. Euclid PHZ da probabilidad estelar 0,00413. Ninguna de estas dos clasificaciones constituye espectroscopia confirmatoria. Llamarlas ocho **referencias puntuales con Gaia**. Al repetir sin G1, la mediana VIS cambia de 0,2034″ a 0,2073″, las cuatro correcciones a 0,7″ cambian como máximo 0,0017 mag, el KS de anillo permanece en 0,970 y el máximo IYJH sigue en 24,05. La objeción de identidad no deshace la calibración.

La plantilla VIS es la mediana de recortes 21 × 21, cielo de 7 a 10,5 píxeles, desplazamiento cúbico y normalización a 3 píxeles. La descripción «Fourier» de L360 es inexacta. Dejando fuera cada referencia por turno obtengo medianas A_anillo = −0,0051 y η = 0,0765. Repetí además el muestreo de posiciones con semilla 20261220, separación > 18″ del centro y > 1,5″ del catálogo, usando el estimador de forma suministrado.

| Grupo | N | FWHM mediana (″) | e mediana | A_anillo | η |
|---|---:|---:|---:|---:|---:|
| Plantilla atenuada a las amplitudes de 17 fuentes | 408 | 0,2128 | 0,084 | −0,0059 | 0,165 |
| Núcleo seleccionado | 17 | 0,1986 | 0,155 | −0,0296 | 0,204 |
| Fornax 7 | 31 | 0,2055 | 0,110 | −0,0072 | 0,212 |
| Eridanus V | 37 | 0,1983 | 0,055 | −0,0262 | 0,174 |
| Eridanus VI | 15 | 0,1973 | 0,068 | −0,0372 | 0,209 |

Las 408 realizaciones son 24 emplazamientos para cada amplitud con **la misma plantilla** sobre cielo real. P16 y P84 de FWHM son 0,2056″ y 0,2251″. Prueban el comportamiento del estimador ante ruido de fondo. No muestrean por completo variación de PSF, separación de componentes en el centro, ruido de fuente ni selección del máximo. La mediana del núcleo es incluso menor que P16 de estas inyecciones. Evitar convertir ese acuerdo cualitativo en equivalencia exacta de poblaciones.

Frente a 67 extendidas a 18″ a 44″ con dμ > −2,0, FWHM 0,4241″ y A = 0,5903, el KS de A es D = 0,97015, p = 1,339 × 10⁻¹⁵. Sin corte de forma, manteniendo flujo > 0,04 y pico ≥ 4, la comparación de anchos de 25 frente a 134 da D = 0,55045 y p = 1,81 × 10⁻⁶. El primer contraste selecciona deliberadamente extremos de concentración. Ambos son descriptivos, condicionados al descubrimiento. No dan la probabilidad de que sean estrellas ni excluyen nudos compactos.

**Centro.** Recuperé 18 máximos VIS sin entrada separada a ≥ 0,3″ de las 34, usando suavizado de σ = 0,85 píxeles, ventana de 271 × 271, máximos de 5 × 5 y umbral robusto de 5. R1 enumeraba 20 con su propia medición. La cuenta depende de la ventana y el fondo. Son máximos a investigar. P01 cae en (1199, 1172) desde cero, (Este, Norte) = (+0,171″, −2,515″), a 0,517″ del 6 y 1,203″ del 4. Pico suavizado 39,81, FWHM 0,2127″, e = 0,022, I/Y/J/H = 25,09 / 25,16 / 25,61 / 25,17 con la transformación de R2. Usar WCS inversa exacta cambia J en 0,009 mag por discretización. No se añade como miembro independiente a las 18.

El ID 6 da FWHM 0,2348″, e = 0,428, η = 0,437 y desplazamiento 1,77 píxeles. Ninguna de sus 24 inyecciones supera esos tres indicadores por separado. El 13 da 0,2119″, η = 0,334 y desplazamiento **1,25 píxeles**, superior a un píxel pese a REPORT L77. Para η también hay 0/24 en 10 y 22, además de 6 y 13. La lista de anomalías se activa por FWHM o desplazamiento (L1395), no por η sola. No interpreto 0/24 como imposibilidad física.

R2 sí ajusta simultáneamente 34 PSF más P01 y una constante en 280 × 280 píxeles VIS. Rehice el ajuste lineal. Para 3, 4, 6, 11 y P01, en ese orden, las amplitudes en unidades de la plantilla VIS son 0,078 / 0,878 / 0,180 / 1,197 / 0,467. El programa conserva el residual para la figura y descarta las amplitudes VIS (L1178 a 1180). Las posiciones son fijas, 3 y 11 son extendidas y NISP sigue en aperturas individuales. Se ha visualizado la mezcla. Falta trasladar un modelo con vecinos extendidos y PSF espacial a los flujos y covarianzas del ajuste de población.

### 4.2. Curva de crecimiento, ruido y máscaras

Con WCS independiente repetí fotometría de radio 0,3″ y fondo mediano a 0,8″ a 1,3″. Para 1,3″ el fondo es de 1,6″ a 2,1″. E(B−V) mediano = 0,045162, coeficientes adoptados 2,00 / 1,00 / 0,72 / 0,50. Las cifras de 0,7″ y 1,3″ son correcciones de la misma medición a dos radios de referencia, sin garantía de flujo total. En VIS usé el campo de 120″ para el ruido y en NISP los mosaicos de 90″ de lado. Repetí las 1 000 aperturas aceptadas por banda con semilla 1168, centros enteros, exclusión central de 18″, distancia a MER > 1,5″ y veto de ceros. El cociente usa 1,4826 MAD de flujos netos dividido por la mediana del error de píxeles independientes.

| Banda | Δm a 0,7″ ± dispersión robusta | Δm a 1,3″ | σ empírica en mapa | Factor | Detecciones ≥2 / ≥3 / ≥5 sobre 18 |
|---|---:|---:|---:|---:|---:|
| VIS | −0,1294 ± 0,0107 | −0,1699 | 0,019701 | 1,4766 | 18 / 18 / 18 |
| Y | −0,5040 ± 0,0400 | −0,5763 | 10,9420 | 3,7717 | 13 / 7 / 4 |
| J | −0,5834 ± 0,0284 | −0,6717 | 12,4584 | 3,7918 | 13 / 9 / 7 |
| H | −0,6788 ± 0,0165 | −0,7868 | 12,1183 | 3,9352 | 12 / 8 / 5 |

Las S/R difieren del CSV en menos de 0,005 por redondeo. **9/18 en las cuatro bandas** son 4, 6, 7, 10, 13, 19, 20, 22 y 24. Los seis límites en H son 8, 12, 14, 17, 18 y 29, no necesariamente los seis más débiles en VIS. Hay un píxel cero en Y del 16 y 29 en J del 27. Ambos quedan en `MASKED_ZERO`. Solo el primero afecta a la muestra de distancia. La dispersión incorpora también fondo residual, confusión y el estimador de cielo. Las aperturas pueden solaparse y los factores no constituyen una matriz de covarianza entre bandas o fuentes.

### 4.3. DES, Legacy y la clasificación PHZ

Volví a obtener las 127 filas de [DES DR2 en VizieR](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/371/des_dr2&-c=85.512078-41.443763&-c.rs=60&-out.add=_r,_RAJ2000,_DEJ2000&-out=DES,gmag,e_gmag,rmag,e_rmag,imag,e_imag,zmag,e_zmag,S/Gg,S/Gr,S/Gi,S/Gz&-out.max=500). Coinciden con las congeladas al omitir comentarios del servidor. A 0,85″ hay diez asociaciones de posiciones en las 34 filas, cuatro entre las 18. Estas cuatro coinciden exactamente con los cuatro I₀ más brillantes de las 18.

| ID en orden de brillo VIS | I₀ | Separación DES (″) | (g−r)₀ DES | (g−r)₀ Legacy forzado |
|---|---:|---:|---:|---:|
| 10 | 23,280 | 0,0432 | 0,461 ± 0,137 | 0,445 ± 0,078 |
| 4 | 24,418 | 0,0365 | 0,569 ± 0,195 | 0,628 ± 0,224 |
| 24 | 24,456 | 0,2173 | 1,857 ± 0,778 | 0,776 ± 0,262 |
| 22 | 24,761 | 0,1447 | 0,538 ± 0,453 | 0,704 ± 0,377 |

Rehice mínimos cuadrados en cada plano griz, a posiciones fijas, con las 35 plantillas, fondo constante, PSF de 25 × 25 y caja de 120 × 120. Los colores forzados son reproducibles. Los errores que añado son formales, obtenidos de los residuos y la matriz de diseño bajo independencia de píxeles y bandas. Para 24 obtengo 0,274 / 0,560 / 0,491 / 0,621 μJy. La diferencia de color de 1,081 mag equivaldría a solo 1,32σ suponiendo independencia. DES y Legacy pueden compartir exposiciones DECam. El resultado admite una gigante roja, sin clasificar la fuente como tal.

Las correlaciones formales de las amplitudes de 6 y P01 son −0,78 / −0,71 / −0,69 / −0,60 en griz, frente a −0,018 en VIS. Hay 41 entradas MER a menos de 14″. L1159 anuncia incluirlas todas, pero el ajuste recorre las 34 a 12″. Añadir los vecinos con soporte en la caja, probar los perfiles extendidos y publicar covarianzas. El 4 dista 1,312″ del 6. El centro es especialmente sensible a incluir solo componentes puntuales.

| ID | FWHM (″) | (I−H)₀ | z fotométrico, intervalo del 70 % |
|---|---:|---:|---|
| 3 | 0,404 | 3,271 | 1,71 [1,43, 2,01] |
| 11 | 0,339 | 1,316 | 0,93 [0,83, 1,04] |
| 23 | 0,374 | 2,308 | 0,64 [0,57, 0,72] |
| 27 | 0,689 | 1,007 | 0,65 [0,64, 0,65] |
| 34 | 0,330 | 2,358 | 0,93 [0,84, 0,96] |

Son cinco candidatas plausibles a galaxias rojas de fondo. Verifiqué directamente `dr1.phz_photo_z_wide` y `dr1.phz_classification_wide`. Los intervalos son de plantilla y el especialmente estrecho del 27 merece cautela. Las parejas 11/34 y 23/27 son compatibles en z fotométrico. No asigno su z al exceso puntual.

**Corregir REPORT L79.** La descripción consultada de `TAP_SCHEMA.columns` dice 1 galaxia, 2 estrella. La [ficha DPDD de clasificación](https://euclid.esac.esa.int/dr/dr1/dpdd/phzdpd/dpcards/phz_phzpfoutputforl3.html) y la [de foto-z](https://euclid.esac.esa.int/dr/dr1/dpdd/phzdpd/dpcards/phz_phzpfoutputcatalog.html) dicen 1 estrella, 2 galaxia. La comprobación empírica favorece el manual. Entre 40 filas del catálogo local con identificador Gaia y probabilidad puntual > 0,95, 36 reciben 1, con mediana de probabilidad estelar de 0,988 para las 40. Las 34 centrales reciben 2 y la mediana estelar de las 18 es 0,157. En las selecciones de 12″ de los controles reciben 2 respectivamente 30/31, 37/37 y 15/15. Procede mantener el código sin veto. La S/R baja es una explicación plausible, sin demostración causal exclusiva.

## 5. Rivales físicos y luz difusa

**La retirada de la detección está justificada. La receta descrita necesita corrección.** Recalculé en el VIS de 120″ el anillo común de cielo de 22″ a 40″ y los discos de radio 10″ con paso de 21″ entre 42″ y 96,6″. Se requieren ≥ 1 000 píxeles limpios por control. Las aperturas no se solapan entre sí, aunque comparten el cielo de referencia y pueden tener estructura correlacionada. Al centrar respecto a los controles se cancela el término de cielo común.

| Máscara realmente ejecutada | Píxeles centrales limpios | Controles ≥ centro | z centrado |
|---|---:|---:|---:|
| 2,5σ y 4 dilataciones | 19 703 | 12/60 | +0,479 |
| 2,5σ y 8 dilataciones | 8 297 | 6/59 | +1,303 |
| 2,5σ y 12 dilataciones | 2 747 | 6/54 | +1,229 |
| Círculos de 0,8″ sobre MER y P01 | 25 921 | 26/60 | −0,162 |

En L1525 y L1585 a 1596 se aplica un corte único a **2,5σ** seguido de dilatación. REPORT L96 dice 1,5σ. Repetir literalmente a 1,5σ deja 2 922, 17 y 0 píxeles centrales para 4, 8 y 12 dilataciones y 57, 0 y 0 controles elegibles. Los dos últimos contrastes son indefinidos. En el ensayo externo los conjuntos vacíos generaron avisos al intentar promediar. Repetí el conteo comprobando primero la elegibilidad. Los avisos no pertenecen a la reproducción en frío de §9. La máscara circular utiliza la lista de 2 920 MER disponible en el campo más P01, con recorte a la imagen. Esa lista carece del 33. Rectificar la descripción de «34 + P01» en L97.

En el caso de ocho dilataciones, μ_VIS bruto ≈ 28,70 mag arcsec⁻². Las inyecciones se normalizan por **brillo medio dentro de 10″**, no por μ₀ como se indica en L98. Recalculé la fracción del incremento de señal que queda al reconstruir la máscara y sustraer el anillo.

| Perfil | Recuperación para media 27 | Para media 28 | μ₀ real para medias 27 / 28 |
|---|---:|---:|---:|
| Plummer, r_h = 7,97″ | 49,38 % | 63,47 % | 25,97 / 26,97 |
| Exponencial, r_h = 7,97″ | 51,86 % | 65,84 % | 25,62 / 26,62 |

Son cuatro ensayos de transmisión en la posición real. No fijan un límite de exclusión de anfitrionas. Los recuentos puntuales a 5″, 10″, 12″ y 14″ dan 9, 17, 18 y 18 frente a 0,32, 1,29, 1,85 y 2,52 esperados del anillo 35″ a 110″. Las extendidas con dμ ≥ −2,30 dan 4, 9, 13 y 19 frente a 1,46, 5,85, 8,42 y 11,46. Las aperturas acumuladas están anidadas. El exceso de extendidas merece prueba específica.

- **Cúmulo o galaxia de estrellas viejas.** Los perfiles estrechos y las cuatro contrapartidas lo motivan. Se necesita una secuencia común y coherencia de miembros. El tamaño por sí solo no separa estas familias.
- **Anfitriona tenue con nudos, grupo de fondo o imágenes de lente.** La luz difusa carece de potencia para descartarlos. Comparar perfiles y colores de nudos, buscar líneas a z común y, para lente, una configuración de masa e imágenes consistente. Los z de los rojos no son una medida de los nudos.
- **Selección de campo, proyecciones y fragmentación de imagen.** Los controles locales y la segunda instalación dificultan una explicación enteramente instrumental. Aún se necesita medir la frecuencia del máximo tras detección y selección en campos con galaxias, gradientes y mezclas reales.

## 6. Distancia y luminosidad

### 6.1. Qué estima la familia de modelos

Rehice ambas funciones de verosimilitud a partir de los FITS y los tres ficheros [PARSEC](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/data/parsec_true_12p5gyr_euclid.dat) del paquete. Tienen 799 filas alineadas, log₁₀(edad/año) = 10,097, unos 12,5 Gyr. Se retienen fases 1 a 3. La malla contiene 242 módulos de 16,00 a 28,05 en pasos de 0,05. La conversión D(kpc) = 10^((DM−10)/5) da **257,04 a 302,00 kpc para [22,05, 22,40]**. El extremo 28,05 equivale a 4,074 Mpc. El intervalo estricto de 1 a 4 Mpc acaba en 28,0103. Repetir hasta el último nodo admisible, 28,00, deja iguales los máximos citados.

La mezcla adoptada es 82 % población y 18 % campo, con completitud logística de mitad 26,35 y escala 0,30 mag. No está medida por inyección de la cadena completa. La receta histórica usa masa inicial con pendiente por tramos y gradiente local de masa. En cuatro bandas integré incrementos positivos de `int_IMF`, subdividiendo a ≤ 0,025 mag en VIS. Hay 713 elementos para [M/H] = −1,80. Se usan modelos de I aparente entre 21,8 y 26,8 y errores gaussianos diagonales con suelos del 10 %, 13 % y 20 % del flujo VIS observado en VIS, NISP y óptico. El campo presupone I uniforme con jacobiano de flujo y dispersión adicional de 0,75 veces el flujo VIS en las demás bandas. Es una comparación condicionada a esos supuestos.

### 6.2. Sensibilidad de dos bandas

| Modificación sobre R1 a [M/H] = −1,80 | DM máximo | Extremos de malla con Δ ln L ≤ 0,5 | D del máximo (kpc) |
|---|---:|---|---:|
| Base de dos bandas | 22,25 | 22,05 a 22,40 | 281,84 |
| Solo correcciones Gaia8 | 22,25 | 22,05 a 22,40 | 281,84 |
| Solo error de color empírico | 24,00 | 23,60 a 24,25 | 630,96 |
| Solo criterio empírico de detección H | 17,65 | 17,60 a 18,75 | 33,88 |
| Tres cambios | 24,00 | 23,60 a 24,25 | 630,96 |

Los extremos son la envolvente de nodos, sin garantía de continuidad o cobertura frecuentista. La variante de error cambia además el tope de 0,45 mag del error de color. En la variante de detección **no se eliminan fuentes**. Se deja de usar el color en esas filas y se integra el término de no detección logística con punto medio H = 26 y escala 0,35, conservando I (L1639 a 1655). También se desvía a esa rama un color fuera de [−0,9, 1,5]. Rectificar L112 y L140 de REPORT. En la base histórica las cuatro metalicidades crecientes dan DM 22,40 / 22,25 / 22,00 / 21,75. A −1,80 obtengo penalización mínima 4,658 para 1 a 4 Mpc y 2,449 para DM ≤ 19,5.

### 6.3. Flujos con y sin fotometría óptica

El ajuste IYJH utiliza las 18 posiciones y 71 de 72 valores. Retiene los flujos débiles. En estas 18 los valores IYJH válidos resultaron todos positivos, aunque la fórmula admitiría valores negativos. En griz forzado hay 1, 1, 2 y 2 flujos negativos, respectivamente, y se conservan. DES aporta cuatro objetos. DES y Legacy se ensayan por separado. El apéndice B da flujos y errores antes de los suelos de modelo.

Defino las dos penalizaciones como el máximo de ln L menos su valor en 22,25 o menos su mejor valor en 1 a 4 Mpc. Solo comparo diferencias dentro de una misma elección de datos y densidad.

| IYJH a 0,7″, [M/H] | DM | kpc | ln L máximo | Δ en 22,25 | Δ en 1 a 4 Mpc | Mejor DM en 1 a 4 Mpc |
|---|---:|---:|---:|---:|---:|---:|
| −2,19 | 24,30 | 724,4 | 52,450 | 4,416 | 1,574 | 25,35 |
| −1,80 | 24,05 | 645,7 | 52,512 | 4,088 | 1,723 | 25,05 |
| −1,40 | 23,75 | 562,3 | 52,396 | 3,236 | 5,124 | 25,00 |
| −1,00 | 23,40 | 478,6 | 51,287 | 1,270 | 9,050 | 25,00 |

| Variante a −1,80 | DM | ln L máximo | Δ en 22,25 | Δ en 1 a 4 Mpc |
|---|---:|---:|---:|---:|
| + DES griz de 4 | 24,05 | 45,771 | 2,032 | 3,770 |
| + Legacy griz forzado de 18 | 24,05 | 90,584 | 4,976 | 1,963 |
| Solo IYJH, corrección a 1,3″ | 24,00 | 47,499 | 6,407 | 0,298 |

Los resultados numéricos de R2 se reproducen. En L115 conviene dar 2,03, ligeramente mayor que 2,00. A −1,80 la familia IYJH penaliza DM ≤ 19,5 en 11,82. La alternativa cercana se sostiene por la sensibilidad a la receta, no por un empate dentro del ajuste de cuatro bandas. Los máximos de las tres metalicidades más bajas difieren entre sí en solo 0,12 de ln L. Los cambios de malla de isocrona, ponderación, ventana, tratamiento de la censura y campo impiden atribuir todo el salto a una sola causa.

**Extensión de esta revisión.** R2 solo calcula las dos variantes ópticas a −1,80 (L1724 a 1730). Con el mismo modelo medí las combinaciones restantes. Los valores son DM del máximo y, entre paréntesis, penalización mínima de 1 a 4 Mpc.

| [M/H] | IYJH + DES | IYJH + Legacy |
|---|---:|---:|
| −2,19 | 24,30 (2,68) | 24,30 (1,72) |
| −1,80 | 24,05 (3,77) | 24,05 (1,96) |
| −1,40 | 23,70 (7,69) | 23,70 (5,99) |
| −1,00 | 21,60 (13,90) | 23,35 (12,85) |

**Influencia de miembros.** En IYJH a −1,80 y 0,7″, quitar 4 y 6 mantiene DM 24,05 y reduce Δ en 22,25 de 4,09 a 2,13. Quitar además el 13 lo reduce a 1,61. Usar solo los 12 FM da 24,05 y 3,29. En 17 de las 18 omisiones individuales el máximo sigue en 24,05. **Sin el 10 pasa a 25,10, aproximadamente 1,047 Mpc.** El 10 es precisamente el más brillante y tiene contrapartida DES. La prueba cuantifica influencia, sin justificar su eliminación.

**Transferencia.** Reextraje las tres muestras de los 12 mosaicos positivos y apliqué la misma función en flujo. Las referencias provienen de [Fornax 7](https://arxiv.org/abs/2609.14535), [Gatto et al.](https://arxiv.org/abs/2611.16025) y [Pai et al.](https://arxiv.org/abs/2612.10813).

| Control | DM publicado | N R2 | DM recuperado | Diferencia | Variante 10,5″, N y DM |
|---|---|---:|---:|---:|---|
| Fornax 7 | 20,86 ± 0,37 | 31 | 20,60 | −0,26 | 30 y 20,60 |
| Eridanus V | 21,10 ± 0,30 | 37 | 20,70 | −0,40 | 29 y 20,60 |
| Eridanus VI | 21,63 ± 0,19 estad. ± 0,10 sist. | 15 | 21,75 | +0,12 | 12 y 21,60 |

REPORT L122 a 126 habla de cadena idéntica y dispersión sistemática irreducible de 0,3 a 0,5 mag. En L1452 a 1474 los controles usan 12″, pico VIS ≥ 4, flujo VIS positivo y ruido local estimado suponiendo independencia multiplicado por el factor de Columba. El objetivo usa 10,5″, sin ese corte de pico, y σ absoluta de aperturas vacías. La última columna ensaya 10,5″, sin filtro de pico, con VIS positivo y las σ absolutas de Columba como prueba de sensibilidad. Para calibrar en serio hay que medir el ruido de cada campo. En los tres residuos originales, media −0,18, RMS 0,284 y desviación muestral 0,269 mag. Tres controles con incertidumbres propias, ya examinados en el desarrollo, no establecen un suelo irreducible transferible.

**Límite físico.** La penalización pequeña cerca de 1 Mpc corresponde a una población vieja trasladada en distancia. REPORT L141 la asigna también a una enana irregular, a emisión H II y a un grupo o lente. No hay modelos de esas familias en la verosimilitud. Cambiar esa atribución por «siguen sin excluirse» y especificar qué modelo se comparó. No hay posterior marginal de distancia, razón de evidencia entre esas familias ni medida de metalicidad o membresía individual.

### 6.4. Fracción espacial, luminosidad, masa y geometría

**Defecto material.** REPORT L129 presenta M_init corregida por la cobertura espacial. En L1752 a 1777 se calcula solo la fracción fotométrica f_fot integrando la completitud y la ventana 22,50 a 26,45. El tamaño de la población se obtiene de Gamma(18, 1) dividido por f_fot, con redondeo y mínimo de 18. El radio de apertura no interviene. El r_h entra después en el tamaño físico y en la expresión de brillo superficial. La fracción circular de Plummer a 10,5″ es

`f_ap = R² / (R² + r_h²) = 0,634474` para `r_h = 7,969689″`.

Repetí 2 000 sorteos por caso, semilla 457 reiniciada por distancia. Reproduje las tres medianas y percentiles sin factor espacial. Después dividí por f_fot × f_ap manteniendo todo lo demás fijo, únicamente para medir la magnitud del efecto.

| DM | f_fot | M_V de R2 [P16, P84] | Σ Mini de R2 (M☉) | M_V ilustrativo con f_ap | Σ Mini ilustrativa (M☉) |
|---|---:|---|---:|---:|---:|
| 18,75 | 0,147494 | +2,335 [+1,632, +2,941] | 33,3 | +1,752 | 52,6 |
| 22,25 | 0,008601 | −1,172 [−1,852, −0,716] | 564,1 | −1,739 | 896,6 |
| 24,05 | 0,001213 | −3,526 [−3,880, −3,162] | 4 035,4 | −4,038 | 6 355,8 |

El factor nominal en número es 1,576. La mediana de la luminosidad de una población escasa es sensible a las gigantes sorteadas. **Las dos últimas columnas no son una propuesta de totales corregidos.** Se ha supuesto que los 18 son miembros. La selección de la muestra de 18 tampoco coincide con la del MLE de 62. Una corrección coherente debe modelar conjuntamente fondo, pertenencia, conteo en la ventana, estrellas más brillantes ausentes, cobertura radial, incompletitud y dispersión de la función de luminosidad. Evitar corregir dos veces si se normaliza al N efectivo ya ajustado a 120″.

La suma de `Mini` usa la masa inicial de las estrellas sorteadas de fases 1 a 3, de 0,09 a 0,793 M☉ a −1,80. Es correcta la retirada de «masa dinámica» y «masa estelar actual». No se estimó la masa inicial completa de formación con progenitores ya evolucionados fuera de esas fases. Para cerrar en E1 basta etiquetar la normalización de apertura y ese intervalo de masas, o rehacer la inferencia total y propagar su incertidumbre. Revisar a la vez M_V, μ_eff, las cifras de hipótesis y la figura 2d.

**Geometría comprobada.** Obtuve l = 247,1809°, b = −30,0481°. Repetí la traslación adoptada (−8,122, 0, +0,0208) kpc y la proyección sobre la normal galáctica (169,3°, −2,8°) del [plano VPOS](https://arxiv.org/abs/2001.11564). El ángulo fuera del plano es arcsen(|r·n|/R_GC).

| DM | D heliocéntrica (kpc) | R_GC (kpc) | r_h circular (pc) | Ángulo al plano | Distancia perpendicular (kpc) |
|---|---:|---:|---:|---:|---:|
| 18,75 | 56,23 | 59,45 | 2,17 | 19,20° | 19,55 |
| 22,05 | 257,04 | 259,87 | 9,93 | 13,56° | 60,91 |
| 22,25 | 281,84 | 284,66 | 10,89 | 13,41° | 66,02 |
| 22,40 | 302,00 | 304,81 | 11,67 | 13,31° | 70,17 |
| 24,05 | 645,65 | 648,42 | 24,95 | 12,56° | 140,96 |
| 25,00 | 1 000,00 | 1 002,75 | 38,64 | 12,32° | 213,94 |

A DM 22,25, el cinturón isotrópico abarca el 23,2 % del cielo. Es una fracción geométrica. No acredita pertenencia orbital al plano o a la Vía Láctea. El ángulo agudo a la **normal** es 76,59°, complementario del representado.

## 7. Estructura espacial y búsqueda múltiple

### 7.1. Máxima verosimilitud sin agrupar

Partí de la selección MW de la tesela. Para fracción f y escala s ajusté el contraste circular `2 Σ ln[1−f + f (120²+s²)s²/(s²+rᵢ²)²]`, con derivadas analíticas independientes, radios iniciales 3,5″, 8″ y 16″ y hasta cuatro posiciones adicionales. La normalización circular de R2 presupone disco centrado. La pequeña traslación de Columba apenas afecta al resultado. Para los casos amplios y desplazados de §8 conviene integrar el borde desplazado también en circular.

| Muestra o perfil | N | TS | r_h (″) | N efectivo |
|---|---:|---:|---:|---:|
| Plummer circular | 62 | 67,27655 | 7,9697 | 17,701 |
| dμ < −2,75 | 47 | 58,04860 | 8,2275 | 14,918 |
| Calidad exactamente cero | 61 | 67,77809 | 7,9317 | 17,653 |
| Exponencial circular | 62 | 66,07204 | 8,1449 | 16,695 |
| Plummer elíptico | 62 | 70,97798 | 7,5241 geométrico | 17,486 |

El ajuste circular independiente desplaza la semilla (+0,07906″, −0,41161″) y reproduce el centro. √TS = 8,2022 es un estadístico local. Conservo como referencia el intervalo de perfil de R1, a ΔTS = 1, 6,06″ a 10,50″ en s y 13,58 a 22,23 en N efectivo. Son condicionales al modelo y la selección.

**Normalización elíptica cerrada.** Para cada rayo u que parte del centro ajustado c, usé B = −u·c + √[(u·c)² + 120² − |c|²], con proyecciones sobre los ejes mayor y menor que dan g = u_mayor² + u_menor²/q². Integré en ángulo la primitiva B²/[2(1 + gB²/a²)]. Con 1 536 direcciones y Nelder-Mead recuperé TS 70,977979, a = 10,7764″, q = 0,48749, e = 0,51251 y PA = 79,583° de norte a este, módulo 180°. Las 384 direcciones de R2 concuerdan en TS mejor que 10⁻⁶. El eje mayor es (sen PA, cos PA) en Este y Norte. ΔTS = 3,70 para dos parámetros adicionales y PA indefinido en el límite circular no prueba elongación de marea.

### 7.2. Controles e inyecciones locales

R2 selecciona 200 posiciones de la misma tesela con semilla 2026, entre los percentiles 6 y 94 de α y δ, a ≥ 180″ del centro y con ≥ 10 entradas por disco. El objetivo y los controles usan ahora los mismos tres inicios más hasta cuatro semillas locales. En la repetición sellada obtuve mediana 6,696, P95 11,011, P99 14,248 y máximo **18,837**, con 0/200 a la altura de Columba. Con mi gradiente independiente resultan 6,716 / 11,169 / 14,248 / 18,837. Los máximos secundarios de algunos fondos son sensibles al optimizador. La conclusión sobre el extremo observado se mantiene.

Con cos δ fijo como R2 cuento **1 273** pares de discos solapados entre 19 900 posibles. Con separación esférica sobre estos mismos centros cuento **1 275** y diez parejas de centros a menos de 20″. La cifra anterior de R1, 1 272, no coincide exactamente. Especificar la métrica. El límite binomial unilateral al 95 % sería 1−0,05^(1/200) = **0,014867** bajo independencia. No tiene esa cobertura garantizada aquí. Ni 0/200 ni el rango mínimo corregido 1/201 calibran una cola de 8σ.

Repetí las 100 inyecciones de catálogo, semilla 4026, Plummer circular de 8″ y cuantil uniforme truncado en 0,992. Se conoce el centro de inyección y se usan los tres inicios centrales, sin los adicionales (L1020).

| N añadido | Ensayos | TS mediana [Q1, Q3] | TS ≥ 25 | TS ≥ 45 |
|---:|---:|---|---:|---:|
| 12 | 34 | 43,51 [36,23, 52,74] | 32/34 | 14/34 |
| 16 | 34 | 59,81 [52,49, 64,01] | 34/34 | 28/34 |
| 20 | 32 | 75,58 [65,11, 86,35] | 32/32 | 32/32 |

El ensayo caracteriza recuperación por MLE tras disponer ya de las posiciones seleccionadas. No mide la probabilidad de descubrir y promover un sistema a partir de imágenes.

### 7.3. Búsqueda en toda la huella

Con N = 62 condicionado, campo uniforme, centro y escala fijos y fracción perfilada, R2 obtiene p_local = (8,843 ± 0,101) × 10⁻¹⁷ en 100 000 simulaciones por muestreo de importancia. Hice una segunda integración con semilla 7844, 200 000 simulaciones, fracción de propuesta 0,295 y 22 bisecciones. Da (8,926 ± 0,074) × 10⁻¹⁷, compatible dentro del error Monte Carlo. El cociente de densidades usado es `g = k(1+k)/(k+t)²` con k = (s/120)² y t = (r/120)².

Multiplicar por 1,273 × 10⁸ discos equivalentes de 8″ o 6,399 × 10⁹ nodos de 2″ sobre 1 975 deg² da 1,126 × 10⁻⁸ o 5,659 × 10⁻⁷. Son dos elecciones ilustrativas de factor de ensayos. Ni la malla ni los discos representan ensayos independientes de todo el procedimiento. La posición, perfil, radio, cortes, canales, asociaciones, vetos y seguimiento fueron seleccionados. El valor real queda correctamente en `UNCALIBRATED_PENDING_END_TO_END_SKY_MOCKS`. No hay significación global medida para el cielo real.

## 8. Censo, selección y procedencia

### 8.1. Qué se repitió desde los catálogos

**Confirmado el resultado de los dos barridos, con una limitación de trazabilidad.** Separé la reproducción portátil del paquete de una repetición ampliada desde la caché original y los servicios de ESA. Consulté `dr1.mosaic_product` y conté 14 064 productos VIS, 12 574 WIDE y 1 490 DEEP. La unión de índices únicos coincide con los 10 990 auditados. Los productos, índices y grados cuadrados útiles son unidades distintas. Véanse la [descripción de DR1](https://arxiv.org/abs/2611.16510) y la [máscara de cobertura VMPZ](https://arxiv.org/abs/2611.16602).

| Conjunto | Verificación |
|---|---|
| 10 375 NPZ en la caché | 9 547 WIDE y 828 DEEP, 355 centros en franjas de veto, 93 436 933 filas. Hay 393 con menos de 200 filas, incluidas 210 vacías. |
| 615 índices DEEP adicionales | Descarga nueva por bloques de **1 193 763 filas**. Coinciden los 615 conteos, 512 con datos, 490 con ≥ 200, 194 centros en franjas de veto. Cero picos adicionales tras aplicar ambos canales a las 490 elegibles. |
| Contraste directo de columnas con ESA | En Columba, Fornax 7, Eridanus V, Eridanus VI y los otros tres supervivientes, respectivamente 10 641, 13 435, 9 343, 8 850, 11 468, 9 666 y 18 235 filas. Tras ordenar y aplicar la conversión a magnitudes, precisión de caché y probabilidad puntual ausente a cero, no encontré diferencias en los ocho campos usados a tolerancia absoluta 10⁻⁷. Los cuatro NPZ entregados coinciden en sus matrices. |

La extracción de `dr1.mer_catalogue_wide_survey` o `dr1.mer_catalogue_deep_survey` exige `spurious_flag = 0`, flujo VIS PSF de 0,065 a 3,65 μJy y dμ < −2,45. Repetí desde los NPZ la función de búsqueda del [paso 17b](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/step17b_deep_all_dr1_mw_and_lv_plp_sweep.py) con orquestación separada, centros de precisión original y preferencia WIDE en índices compartidos. Este contraste utiliza el detector original. No supone haber vuelto a descargar los otros miles de campos ni haber desarrollado un detector nuevo.

- Ambos canales vetan los bits 4, 8 y 16. MW usa dμ < −2,55, I₀ entre 22,50 y 26,45 y color I−H finito entre −0,50 y 0,95. LV usa dμ < −2,45, I₀ entre 23,85 y 26,65 y color entre 0,15 y 1,70 o ausente. Umbrales de Z, N y mediana de probabilidad puntual de 6,0 / 10 / 0,14 y 6,3 / 12 / 0,12. La cabecera histórica de 5,8 no describe la ejecución.
- La malla de 2″, suavizados de 4″ y 8″, aperturas de 10″ y 18″, referencia de 45″ a 135″ y demás filtros dan 244 y 329 picos de canal. Unificar a 40″ por tesela deja 285 y a 55″ globales quedan **232**, 81 MW y 151 LV, todos WIDE. Recalculé vecinos y máscaras y reconstruí el [CSV de picos](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/data/all_euclid_dr1_deep_plp_peaks.csv) byte a byte. SHA-256 `8d6eda95d7bdbaa797f0c2bb6a9fa1ebcf17fc3e23fa51fc8f98d549b9f89b4c`.
- Los vetos se aplican a posiciones de picos. Las franjas son α < 25° con δ < −66°, α > 68° con δ < −58°, o 264,5° a 274° con δ de 64,2° a 68,5°. Los centros contados dentro de ellas no equivalen a pérdida completa de cada tesela. Faltan máscara, bordes y sensibilidad por magnitud, tamaño, fondo y posición.
- En Columba 61/62 tienen calidad 0 y una 256. El veto adicional del [bit 512](https://euclid.esac.esa.int/dr/dr1/dpdd/merdpd/merphotometrycookbook.html) mantiene TS 67,28. Es un bit de zona de objeto extendido, también presente en combinaciones. No se resuelve su impacto general. El barrido y el MLE siguen usando H de `templfit`. La fotometría de píxeles se aplica después. Falta comparar ambas selecciones y los vetos en cielo reservado.

El [paso 21a](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/step21a_fetch_r2_data.py) L259 a 284 consulta conteos y escribe `n_step17b_peaks = 0` en cada fila. R2 suma esa columna y lee los picos archivados de las 10 375. El cero DEEP queda corroborado por mi ejecución externa al paquete. Para sostener la trazabilidad, enlazar la corrida de origen, los productos y versiones, conteos por canal, omisiones, parámetros y huellas por tesela. Distinguir «omitida por N» de «buscada sin detecciones». Para cada versión se puede publicar un inventario compacto aunque la caché completa no esté dentro del paquete.

### 8.2. Identidad, coincidencias fortuitas y prioridad de selección

Comprobé con distancias esféricas los 232 vecinos frente a 4 021 entradas de la lista maestra y Eridanus VI añadida en L1806. El [mapa de correspondencias](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/outputs/peak_to_system_mapping.csv) contiene los **136** picos a menos de 180″ y concuerda en distancia al redondeo de 0,1″. Resultan 87 cadenas crudas, 78 valores de `canonical_name` y **69 claves `canonical_key`**. Hay 16 grupos con varios nombres, por ejemplo KDG 61 / KDG061 / kdg61. Unificar también el nombre mostrado, por ejemplo DDO 190 y DDO190. En este cruce no vi dos claves distintas con sus posiciones de referencia a menos de 3′. La separación dentro de una clave alcanza 2,235′ en F8D1. Las 69 son asociaciones de catálogo tras reconciliar cadenas, sin certificar individualmente 69 descubrimientos ni 69 recuperaciones independientes.

| Objeto | Tesela | N en apertura / esperado | Z de barrido | Separación al control |
|---|---|---|---:|---:|
| Columba | 102028223 | 12 / 0,32 | 7,82 | sin coincidencia |
| Fornax 7 | 102036729 | 14 / 0,41 | **8,30** | 2,9″ |
| Eridanus V | 102021940 | 37 / 1,28 | 12,68 | 3,5″ |
| Eridanus VI | 102037979 | 18 / 1,56 | 7,21 | 0,6″ |

**Error de identidad en REPORT L40 y en `dynamic_benchmark_z_lima.Fornax_7`.** L1829 a 1833 y L1942 toman la primera subcadena «Fornax». La línea 4 del CSV corresponde a (39,886017°, −34,231748°), tesela 102036731, vecino Fornax_GC3 a 216,2″, `is_known=False` y Z = 15,55. Queda a 55,27′ de Fornax 7. La línea 93 corresponde a (38,824818°, −33,957418°), `mboxFornax~7`. Vincular por clave FORNAX7, radio, posición explícita y estado de asociación, y verificar la fila completa. La recuperación sobrevive.

**Control desplazado.** REPORT L41 dice ±1°. L1840 desplaza los picos ±0,25° en cada eje por separado y ±0,18° por componente en diagonales, corrigiendo α por cos δ. En el orden del código obtengo 3, 3, 4, 3, 0, 1, 0 y 4. Media 2,25, rango 0 a 4, cociente orientativo 2,25/136 = 1,65 %. Al multiplicar por cuatro los ocho vectores obtengo 3, 0, 0, 1, 6, 0, 0 y 0, media 1,25. Ocho traslaciones correlacionadas con geometría cambiante no validan una tasa de falsos descubrimientos. Corregir amplitudes y evitar «confirma».

El encabezado de 17b L3 a 7 describe explícitamente el desarrollo de los filtros tras mirar Columba y referencias. La exploración automatizada no fue una validación ciega reservada. Las tres referencias están **dentro de las 69**. Entre las recuperaciones del catálogo figuran Euclid-M81-UFD1, UFD2 y ESO245-G005-Euclid-UDG1. En cambio, los picos más próximos a [M81-Euclid-dwS1](https://zenodo.org/records/25407105) y [Ursa Minor II](https://arxiv.org/abs/2611.16025) están a 68,82′ y 128,01′. Un ajuste forzado en una posición conocida no subsana una ausencia del barrido.

### 8.3. Los cuatro supervivientes

De 96 sin asociación, 59 satisfacen el corte de distancia a NGC/IC/ESO ≥ 4,5′ y cuatro pasan las 22 máscaras de anfitriones. Repetí la misma selección MW y el MLE circular en las cuatro posiciones de barrido.

| Tesela | α, δ del pico (°) | Entrada | Z | N MW | TS MW | r_h (″) |
|---|---|---|---:|---:|---:|---:|
| 102038001 | 78,013281, −33,003627 | LV | 7,98 | 114 | 71,735 | 41,69 |
| 102028223 | 85,511817, −41,443638 | MW | 7,82 | 62 | 67,276 | 7,97 |
| 102028200 | 69,971164, −41,258191 | MW | 6,89 | 94 | 50,262 | 21,39 |
| 102009182 | 66,786448, −62,749799 | LV | 6,31 | 154 | 115,565 | 50,00 |

Columba es la más compacta de estas cuatro. La diferencia de 0,00014 en TS respecto a §7 se explica por la semilla y el disco. El último caso alcanza los límites de radio y de desplazamiento de −22″ en Este. La comparación MW de detecciones LV es exploratoria. La identificación de brazos o halos de cúmulos globulares en REPORT L49 a 52 no se obtiene del MLE.

- [PGC 16904 en VII/237](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=VII/237/pgc&PGC=16904) es UGCA 106, SBm, a 2,02′ con la posición de esa tabla. Una asociación con el brazo espiral es plausible y queda por demostrar.
- [PGC 15757](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=VII/237/pgc&PGC=15757) se identifica con [MCG −07-10-015 en NED](https://ned.ipac.caltech.edu/byname?objname=PGC%2015757), a 1,66′ en PGC, de tipo S0 en ese catálogo. NED da (69,93939°, −41,27190°) y **z = 0,033360**. El z = 0,034507 de la zona pertenece a [WISEA J043955.90-411449.9](https://ned.ipac.caltech.edu/byname?objname=WISEA%20J043955.90-411449.9), a 0,847′ del pico. No atribuirlo a PGC 15757.
- [PGC 3095684](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=VII/237/pgc&PGC=3095684) queda a 1,94′. La consulta NED por ese nombre no devolvió fila. Hay estructura extragaláctica cercana. La causa del pico sigue sin adjudicarse.

Registrar cada asociación como hipótesis con coordenadas, fuente y criterio de rechazo. Eliminar las identificaciones prefijadas por índice de tesela y la asignación del último anfitrión por defecto.

## 9. Reproducción en frío e inspección visual

### 9.1. Integridad

**Cerrada.** Inventarié primero ambos originales. Creé una copia nueva bajo `%TEMP%`, con directorio nuevo de configuración de Matplotlib, 70 archivos iniciales y carpetas vacías para productos y figuras. Ejecuté sin consultas de red desde esa copia, con Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0 y Matplotlib 3.10.8, UTF-8 y un hilo numérico. Las consultas de procedencia, reanálisis con Astropy y barridos ampliados se hicieron por separado.

| Orden exacta | Tiempo | rc | stdout | stderr | Avisos |
|---|---:|---:|---:|---:|---:|
| `python -B -W error::RuntimeWarning reproduce_all.py` | 31,605 s | 0 | 302 B | 0 B | 0 |
| `python -B verify_bundle.py --verify-sums` | 5,173 s | 0 | 137 B | 0 B | 0 |

Regenerados desde cero los 3 archivos de resultados y los 4 PNG. Comparé los bytes de todos los archivos y recalculé SHA-256 independientemente del verificador. Los dos manifiestos de cada versión son idénticos entre sí. Las rutas, los tamaños y los bytes se compararon también fuera del verificador.

| Paquete | Entradas correctas | SHA-256 común de `manifest.sha256` y `SHA256SUMS.txt` |
|---|---:|---|
| [R1](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2/manifest.sha256) | 31/31 | `3cb1d7c2167eec4ff2f60a498956f6caf57a6588c529a560d41c61aabba526e5` |
| [R2](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/manifest.sha256) y copia fría | 75/75 | `d799da417f774939757947f068318bdb2c5ff38c387340eea361077b8583afbc` |

**Paridad del 100 %**, 77/77 incluyendo manifiestos, sin archivos adicionales. Cero U+2013 y cero U+2014 en todos los textos de R1, R2 y copia, incluidos código y tablas. Al cierre coinciden rutas, contenidos y fechas de última escritura de los 33 ficheros originales de R1 y los 77 de R2 con el inventario inicial. Ningún cambio en los paquetes. Esta prueba se refiere al entorno medido. No extiendo la paridad a otras versiones, a ejecución multihilo ni al proceso exterior de obtención de datos.

### 9.2. Los cuatro PNG regenerados

Inspeccioné a escala 1:1 toda la superficie de los cuatro PNG en 20 vistas contiguas, sin reducción. La resolución codificada es 299,9994 ppp. Contrasté los rótulos con el código, las tablas y las fuentes publicadas.

**[Figura 1](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/figures/fig1_columba_discovery_and_multifacility.png) · 4 800 × 2 730 · SHA-256 empieza por `b2d44c77d8e1`.** Cierre sustancial de R1. Los ocho paneles muestran el núcleo, la combinación de color, el residual VIS en la misma orientación, DECam, tres positivos y la ampliación. Se han identificado los componentes clave y marcado las posiciones reales de DES. El residual aún contiene estructura en torno a 6, 11, 23 y 34. En a, los rótulos de 6, 11 y P01 quedan ambiguos sin el aumento h. Añadir líneas guía. Especificar que los círculos de 6,6″, 10″ y 10″ en las referencias son ayudas gráficas si se mantienen. No son tres radios de semiluz publicados.

**[Figura 2](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/figures/fig2_fourband_cmd_and_parsec_isochrone.png) · 3 780 × 2 940 · `346ccb5d919e`.** Cierre parcial.

- a muestra 12 detecciones y 6 límites H individuales, con sentido correcto hacia colores menores. El 18 ya es un límite y no reproduce el antiguo problema de la barra azul. Los triángulos de 17 y 18 casi coinciden.
- b recupera 20 y 29 pero **sigue fuera el ID 17**. Sus coordenadas (g−r, r)₀ son (−0,728, 26,717), con borde en 26,6 (L2274). Los valores de 20 y 29 son (−0,678, 26,509) y (−0,732, 25,910). Ampliar hasta al menos 26,85 y comprobar los 18 centros. Hay barras DES, incluida la del 24. Separar las etiquetas del 24 y 22 de la barra y el punto contiguos. El cuadrado de Legacy 24 necesita su incertidumbre. No deducir completitud local del trazo de r ≈ 24,1 sin calibración del campo.
- c usa un máximo común para las cuatro metalicidades en flujo. La histórica gris se refiere al máximo de su familia. La forma es comparable, la escala absoluta de densidad entre familias no lo es.
- d muestra los tres escenarios y percentiles horizontales sin la antigua barra espuria. Rehacerlos tras §6.4 y marcar que se mantiene fijo el radio angular. En L2310, **Eridanus VI se dibuja a 15 pc**. La tabla de [Pai et al.](https://arxiv.org/abs/2612.10813) da 0,60′ a 211 kpc, es decir **37 pc (+8, −7)** y M_V = −1,8 (+0,5, −0,7). El error de tamaño cambia la comparación física. Fornax 7 (+0,51, 5 pc) y Eridanus V (−1,45, 12 pc) concuerdan con [Gatto et al.](https://arxiv.org/abs/2611.16025). Congelar las parejas, definiciones y errores en una tabla citada. Separar rótulos y líneas guía de brillo superficial.

**[Figura 3](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/figures/fig3_raw_psf_controls_and_injection_recovery.png) · 3 780 × 2 880 · `87e88028f021`.** La acumulada naranja llega a 1 y se explicitan los cortes para 25/134. El histograma de A del panel b usa [−0,35, 1,35] con normalización de densidad. Reconté dos de 67 extendidas por encima de 1,35 (máximo 1,35356), ninguna de 408 inyecciones ni de 17 centrales fuera. Ampliar el extremo para no renormalizar solo 65. En c se ven las extendidas con errores de conteo y el exceso 19 frente a 11,5. La curva puntual usa la selección MW y las barras son aproximaciones de Poisson. En d aparecen ya las tres series, 34/34/32, y el máximo de control 18,8. Mencionar el solapamiento de discos y los distintos inicios para inyección.

**[Figura 4](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/figures/fig4_all_euclid_dr1_footprint_and_vpos.png) · 4 140 × 1 860 · `9996672d9aae`.** En a se muestran los 10 375 centros de caché y se citan los 615 adicionales en la leyenda. El recuento picos/nombres/claves es correcto. El texto de Columba ya despeja la elipse y dice candidato con √TS local. Etiquetar explícitamente α, pues la transformación invierte su signo. Cambiar «Published Euclid DR1 MW UFDs» por «sistemas ultradébiles de referencia». Las clasificaciones físicas de Fornax 7 y Eridanus V siguen abiertas.

En b ahora constan las distancias condicionales y los 285 [260, 305] kpc galactocéntricos. La flecha de 648 kpc indica una posición fuera de escala. **L2498 debe decir ángulo al plano VPOS**, o representar su complemento si se conserva «normal». Las posiciones de Fornax dSph y Fornax 7 siguen casi superpuestas aunque las etiquetas se separaron. La línea punteada atraviesa el área del rótulo y la SMC se confunde visualmente con el escenario DM 18,75. Usar símbolos huecos concéntricos, ampliación o llamadas, sin desplazar las coordenadas físicas.

## 10. Criterios de cierre y seguimiento

| Condición expresa de R1 §10 | Estado, responsable y prueba pendiente |
|---|---|
| 1. Catálogo, máscara, alias, supervivientes y prioridad | **Parcial.** El responsable de catálogo debe vincular identificadores y coordenadas de referencia, documentar la ejecución DEEP y la asociación de los cuatro supervivientes, y conservar la prioridad como provisional hasta disponer de una tabla SIMBAD. Para rendimiento de encuesta hacen falta versiones por producto, máscara efectiva, omisiones y cielo reservado con las dos recetas de H y los vetos de calidad. |
| 2. Fotometría y rivales en imagen | **Parcial.** El responsable de fotometría ha eliminado el 10 de la PSF, medido ruido y planteado un ajuste simultáneo. Falta un modelo espacial de PSF, vecinos extendidos y fondo, covarianzas en el núcleo e inyecciones de poblaciones, anfitrionas con nudos y grupos, hasta la decisión final. Publicar los flujos débiles con errores, incluidos los negativos. |
| 3. Inferencia y máximo global | **Parcial.** Se ha abierto la distancia y separado el nulo ideal. El responsable de inferencia debe corregir masa y luminosidad, contrastar población, binariedad, campo empírico, membresía, posición y tamaño con la misma selección y medir el máximo en huellas independientes con incertidumbre. Una distancia precisa exige estabilidad y validación. |
| 4. Prueba observacional | **Externa y pendiente.** Medir el giro y la secuencia por debajo de él con imagen profunda de alta resolución. Extraer espectros de 10, 4, 22, 24 y, si es posible, P01, más los rojos 3 y 11. Comparar absorción estelar, líneas nebulares y z de fondo. Para distinguir cúmulo y galaxia hacen falta química, dispersión intrínseca con control de binarias o evidencia dinámica equivalente, además de validación externa. |

**Corregir también la predicción de seguimiento de REPORT L144 a 145.** En la isocrona fiducial el último punto de fase 1 tiene M_I = 3,540. Como marcador aproximado del giro da I₀ = 22,29 a 56 kpc, 25,79 a 282 kpc, 27,59 a 646 kpc y 28,54 a 31,55 entre 1 y 4 Mpc. Usar el punto más caliente de fase 1 desplaza estas cifras unos +0,34 mag. Ninguna definición da 25,5 a 56 kpc. Una profundidad nominal de 28,5 a 29 en gri no garantiza por sí sola detección bajo el giro en todas las distancias ni separación de 0,52″. Predecir en los filtros observados y medir completitud y resolución. Un corte aislado |v_helio| < 400 km/s tampoco clasifica un sistema o acredita ligadura a la Vía Láctea.

**Decisión editorial.** Para reconsiderar esta versión a E1 se deben subsanar las contradicciones cuantitativas, limitar cada inferencia al modelo realmente ensayado, actualizar las cuatro figuras y las justificaciones y repetir el sellado y el ensayo en frío. No condiciono la aceptación de una candidatura E1 a conseguir espectros ni a una detección global. El trabajo futuro de la tabla es necesario para elevar la madurez de las proposiciones correspondientes. Los errores que impiden hoy la certificación ya son demostrables con los datos actuales. La evidencia positiva justifica conservar y seguir el candidato.

## Apéndice A. Las 34 entradas, sin confundir los denominadores

R angular respecto del centro publicado, S/R recalculadas sobre los mosaicos con ruido de aperturas vacías. FWHM de la ejecución fría. FM y F integran la muestra fotométrica. OTHER y SPUR no intervienen en el ajuste de distancia. La columna DES da la separación a la posición más próxima dentro de la tolerancia, sin adjudicar pertenencia.

| ID | MER object_id | Uso | R (″) | FWHM (″) | S/R VIS | S/R Y | S/R J | S/R H | DES a menos de 0,85″ |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `-855116269414436332` | OTHER | 1,304 | 0,2689 | 0,46 | 3,75 | 1,39 | 0,00 | · |
| 2 | `-855119593414433122` | OTHER | 1,654 | 0,3666 | 11,72 | 0,87 | 0,83 | 0,80 | · |
| 3 | `-855114977414440162` | OTHER | 1,812 | 0,4041 | 5,61 | 4,13 | 12,79 | 18,86 | · |
| 4 | `-855117894414442567` | FM | 1,941 | 0,1986 | 44,69 | 9,66 | 15,44 | 7,92 | 0,0365″ |
| 5 | `-855129453414437364` | OTHER | 2,342 | 0,6222 | 5,51 | 1,66 | 3,85 | 1,87 | · |
| 6 | `-855120249414445756` | F | 2,929 | 0,2348 | 30,62 | 3,07 | 7,19 | 5,95 | · |
| 7 | `-855123993414428909` | FM | 3,257 | 0,2016 | 25,25 | 3,12 | 5,67 | 3,63 | · |
| 8 | `-855118810414427677` | FM | 3,622 | 0,1822 | 13,88 | 2,57 | 3,09 | 1,36 | · |
| 9 | `-855114078414447158` | OTHER | 3,878 | 0,1703 | 2,39 | 1,03 | 2,00 | 1,92 | · |
| 10 | `-855109614414430688` | FM | 3,915 | 0,2014 | 127,50 | 27,89 | 28,71 | 23,96 | 0,0432″ |
| 11 | `-855125119414448787` | OTHER | 4,184 | 0,3388 | 84,63 | 31,75 | 46,26 | 47,03 | 0,5093″ |
| 12 | `-855113852414427097` | FM | 4,228 | 0,1967 | 16,74 | 3,18 | 2,46 | 1,73 | · |
| 13 | `-855131704414446954` | F | 4,467 | 0,2119 | 12,01 | 2,81 | 2,43 | 2,81 | · |
| 14 | `-855109867414447908` | F | 4,729 | 0,1961 | 8,27 | 1,29 | 1,76 | 0,01 | · |
| 15 | `-855116915414450804` | F | 4,856 | 0,2158 | 10,16 | 2,59 | 1,58 | 2,53 | · |
| 16 | `-855139763414436870` | FM | 5,130 | 0,1990 | 7,76 | máscara | 0,59 | 2,24 | · |
| 17 | `-855101077414442218` | FM | 5,568 | 0,2127 | 7,14 | 0,93 | 1,66 | 1,28 | · |
| 18 | `-855125867414452952` | FM | 5,684 | 0,1969 | 7,11 | 0,04 | 1,39 | 0,69 | · |
| 19 | `-855097751414446001` | FM | 6,907 | 0,1962 | 12,18 | 2,55 | 2,78 | 3,76 | · |
| 20 | `-855111142414419618` | F | 6,986 | 0,1864 | 10,67 | 2,50 | 3,63 | 4,47 | · |
| 21 | `-855092999414434518` | OTHER | 7,580 | 0,2513 | 10,08 | −0,24 | 0,74 | 0,22 | · |
| 22 | `-855149556414440360` | FM | 7,827 | 0,1978 | 32,61 | 6,40 | 7,87 | 5,40 | 0,1447″ |
| 23 | `-855151735414434517` | OTHER | 8,428 | 0,3744 | 67,01 | 41,36 | 70,64 | 92,85 | 0,0851″ |
| 24 | `-855150054414428614` | FM | 8,541 | 0,2085 | 43,16 | 11,41 | 11,36 | 9,53 | 0,2173″ |
| 25 | `-855100279414456538` | FM | 8,772 | 0,1959 | 17,82 | 1,23 | 5,12 | 2,41 | · |
| 26 | `-855150545414424502` | OTHER | 9,320 | 0,3935 | 9,76 | 5,71 | 5,39 | 3,31 | · |
| 27 | `-855149354414452197` | OTHER | 9,325 | 0,6892 | 95,59 | 32,39 | máscara | 39,94 | 0,0168″ |
| 28 | `-855084790414436378` | OTHER | 9,723 | 0,7642 | 18,79 | 12,01 | 14,42 | 14,16 | 0,1014″ |
| 29 | `-855136800414463259` | F | 10,189 | 0,2108 | 12,35 | 2,22 | 2,39 | 0,34 | · |
| 30 | `-855159493414437026` | OTHER | 10,449 | 0,2192 | 7,88 | −0,27 | 1,70 | 0,25 | · |
| 31 | `-855111484414466342` | OTHER | 10,637 | 0,2854 | 20,69 | 6,24 | 5,58 | 6,04 | 0,1543″ |
| 32 | `-855158999414423092` | OTHER | 11,566 | 0,4137 | 15,19 | 8,76 | 6,69 | 4,82 | · |
| 33 | `-855161670414448658` | SPUR | 11,727 | 0,2652 | 3,41 | 0,87 | 1,91 | 2,20 | · |
| 34 | `-855160886414451068` | OTHER | 11,855 | 0,3303 | 52,30 | 42,69 | 62,41 | 75,87 | 0,0854″ |

## Apéndice B. Fotometría que entra en la prueba de distancia

Flujos corregidos de extinción y errores en μJy, redondeados únicamente para esta tabla. I/Y/J/H son aperturas de 0,3″ llevadas a 0,7″. griz son mis amplitudes simultáneas de Legacy convertidas a μJy y sus errores formales, con la posición de P01 de R2. Se preserva el signo. Las cuatro medidas DES de la variante alternativa proceden del [catálogo TSV](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/data/columba_des_dr2_60as_coords.tsv). La verosimilitud añade los suelos de §6.1.

| ID | I | Y | J | H | g | r | i | z |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 0,620±0,014 | 0,765±0,079 | 1,124±0,073 | 0,665±0,084 | 0,365±0,066 | 0,651±0,064 | 1,278±0,159 | 0,791±0,177 |
| 6 | 0,425±0,014 | 0,243±0,079 | 0,523±0,073 | 0,499±0,084 | 0,576±0,098 | 0,790±0,088 | 1,123±0,215 | 0,748±0,219 |
| 7 | 0,350±0,014 | 0,247±0,079 | 0,413±0,073 | 0,305±0,084 | 0,128±0,059 | 0,169±0,061 | 0,538±0,153 | 0,263±0,174 |
| 8 | 0,193±0,014 | 0,204±0,079 | 0,225±0,073 | 0,114±0,084 | 0,212±0,062 | 0,193±0,062 | 0,143±0,155 | −0,192±0,175 |
| 10 | 1,770±0,014 | 2,209±0,079 | 2,089±0,073 | 2,011±0,084 | 0,985±0,058 | 1,484±0,061 | 2,171±0,152 | 2,235±0,174 |
| 12 | 0,232±0,014 | 0,252±0,079 | 0,179±0,073 | 0,145±0,084 | 0,155±0,060 | 0,257±0,062 | 0,219±0,154 | 0,110±0,175 |
| 13 | 0,167±0,014 | 0,222±0,079 | 0,177±0,073 | 0,236±0,084 | 0,140±0,058 | 0,083±0,061 | −0,101±0,152 | 0,224±0,174 |
| 14 | 0,115±0,014 | 0,102±0,079 | 0,128±0,073 | 0,001±0,084 | 0,150±0,062 | 0,211±0,063 | 0,016±0,156 | 0,295±0,176 |
| 15 | 0,141±0,014 | 0,205±0,079 | 0,115±0,073 | 0,212±0,084 | 0,097±0,059 | 0,121±0,061 | −0,089±0,153 | 0,337±0,174 |
| 16 | 0,108±0,014 | máscara | 0,043±0,073 | 0,188±0,084 | 0,180±0,058 | 0,110±0,061 | 0,084±0,152 | 0,300±0,174 |
| 17 | 0,099±0,014 | 0,074±0,079 | 0,121±0,073 | 0,108±0,084 | 0,106±0,058 | −0,012±0,061 | 0,382±0,153 | 0,216±0,174 |
| 18 | 0,099±0,014 | 0,003±0,079 | 0,101±0,073 | 0,058±0,084 | 0,011±0,059 | 0,074±0,061 | 0,263±0,153 | 0,233±0,174 |
| 19 | 0,169±0,014 | 0,202±0,079 | 0,202±0,073 | 0,315±0,084 | −0,035±0,058 | 0,078±0,061 | 0,154±0,153 | −0,103±0,174 |
| 20 | 0,148±0,014 | 0,198±0,079 | 0,264±0,073 | 0,375±0,084 | 0,029±0,058 | 0,025±0,061 | 0,231±0,152 | 0,072±0,174 |
| 22 | 0,453±0,014 | 0,507±0,079 | 0,573±0,073 | 0,453±0,084 | 0,190±0,058 | 0,363±0,061 | 0,431±0,152 | 0,480±0,174 |
| 24 | 0,599±0,014 | 0,904±0,079 | 0,827±0,073 | 0,800±0,084 | 0,274±0,059 | 0,560±0,061 | 0,491±0,153 | 0,621±0,174 |
| 25 | 0,247±0,014 | 0,098±0,079 | 0,373±0,073 | 0,202±0,084 | 0,112±0,058 | 0,059±0,061 | 0,170±0,152 | 0,084±0,174 |
| 29 | 0,171±0,014 | 0,176±0,079 | 0,174±0,073 | 0,029±0,084 | 0,175±0,058 | 0,081±0,061 | 0,269±0,152 | 0,061±0,174 |

## Apéndice C. Alcance de las pruebas reproducibles

Los [insumos](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/data/), las [sumas](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/SHA256SUMS.txt), los dos comandos de §9 y las semillas explicitadas identifican la versión y los ensayos. La repetición de la búsqueda sobre la caché exterior usó el paso 17b con SHA-256 `98b3d9cd25cdac99f5002b5b177749e1c12e90e3427d52c015c679dd836252fc`. El paso 21a examinado tenía SHA-256 `73cb21155c701b8d3b073b94f44baa34b205d28b446429b037837c529c3aa505`. Las columnas de las nuevas consultas de las siete teselas de contraste y las 615 adicionales fueron posición, flujo VIS PSF, H de plantilla, dμ, probabilidad puntual, E(B−V) y bandera de calidad, agrupadas por índice. El cotejo en línea de catálogos y los ensayos de sensibilidad de este dictamen son comprobaciones del árbitro, externas al contenido de los manifiestos.
