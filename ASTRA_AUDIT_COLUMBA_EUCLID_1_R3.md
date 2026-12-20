VERDICT: ASTRA_NEEDS_FIX | Columba-Euclid-1: A · E1 · [OBJ] | Distancia extrema e hipótesis UFD: S · E1 · [OBJ] | Método Euclid DR1: A · E1 · [INFRA]
# Columba-Euclid-1 · Arbitraje científico de cierre R3

**20 de diciembre de 2026 · Wave 8, frente 40 · Euclid J054202.9-412637**  
ICRS (85,512078°, −41,443763°), tesela 102028223. Cotejo de [R2, §10](ASTRA_AUDIT_COLUMBA_EUCLID_1_R2.md#L442) con la [escala v1.0](../../DISCOVERY_CLASSIFICATION_SCALE.md), el [informe v3](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/REPORT.md), el [programa](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/reproduce_all.py), el [JSON](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/outputs/summary_results.json) y el [verificador](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/verify_bundle.py). Las líneas L remiten al programa v3 salvo indicación expresa.

**Mantengo los tres grados E1.** La reproducción exacta de v3 confirma un error material en el denominador del barrido. La detección local y las tres recuperaciones de referencia sobreviven.

## 1. Qué impide el cierre

[REPORT L20 y L30](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/REPORT.md#L30) indica **393** teselas de caché con menos de 200 filas. El [JSON L17](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/outputs/summary_results.json#L17) recién regenerado da **10 375** en `survey_census_provenance.cached_tiles_lt_200_rows`. El [CSV de caché](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/data/all_euclid_dr1_10375_tiles_summary.csv) solo contiene `tile_index,ra,dec,mode`. [L2121](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/reproduce_all.py#L2121) busca `n_stars` y sustituye su ausencia por cero en todas las filas. El [verificador L155 a 169](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/verify_bundle.py#L155) omite ese campo.

Reconté `len(ra)` en los 10 375 NPZ de `mer_tile_stars_v2`. Los índices coinciden uno a uno. El [paso 17b L189](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/step17b_deep_all_dr1_mw_and_lv_plp_sweep.py#L189) omite la tesela antes de ambos canales si hay menos de 200 filas.

| Caché | Índices | Filas | Vacías | < 200, incluidas las vacías | ≥ 200 |
|---|---:|---:|---:|---:|---:|
| WIDE | 9 547 | 89 607 650 | 208 | 358 | 9 189 |
| DEEP | 828 | 3 829 283 | 2 | 35 | 793 |
| **Total** | **10 375** | **93 436 933** | **210** | **393** | **9 982** |

El JSON implica cero teselas elegibles de caché frente a **9 982** reales. Los 232 picos proceden de 81 teselas elegibles. El propio NPZ de Columba tiene 10 641 filas. Mi recuento en líneas ASCII `tile_index,n_filas` por índice ascendente, sin cabecera y con LF final, da SHA-256 `e850ec5a4601c928aff18a54314a1518c58dba36d803d25f673e48acd20b504b`.

**Corrección mínima.** En una nueva versión, congelar las filas por índice, exigir el dato y comprobar 393 omitidas, 210 vacías y 9 982 elegibles también en el verificador. Si solo se distribuye el inventario de posiciones, marcar el recuento como externo y enlazar su evidencia. Regenerar, volver a sellar y repetir en frío.

## 2. Censo y controles que sí cierran

- Las **615 teselas DEEP adicionales** aportan 1 193 763 filas. Se buscaron picos en 490 teselas y se omitieron 125, entre ellas 103 vacías. Hay 194 centros en franjas de veto, además de 355 en caché. Los vetos operan sobre picos. Quedan 10 990 índices distintos, 10 472 elegibles por N. El cero de picos adicionales procede de la ejecución externa comprobada en R2. El paquete suma la columna archivada. El área útil y la significación global real siguen sin calibrar.
- Recalculé los 232 cruces esféricos con 4 021 entradas más Eridanus VI. Los [136 picos a menos de 180″](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/outputs/peak_to_system_mapping.csv) dan 87 cadenas y **69 claves con 69 nombres unificados, incluidas las tres referencias**. En L1982 a 1999 se exige asociación, clave y distancia ≤ 30″. `FORNAX7` en 102036729, (38,824818°, −33,957418°), da **2,8704″ (2,9″) y Z = 8,30** en `dynamic_benchmark_z_lima.Fornax_7.z_lima`. Eridanus V y VI dan 12,68 y 7,21. En VI, 0,6″ es la distancia al catálogo redondeado y 0,791″ la del centro de referencia más preciso.
- Repetí los desplazamientos axiales de ±0,25° y diagonales de ±0,18° por componente, con corrección en α. Obtuve 3, 3, 4, 3, 0, 1, 0, 4. La razón entre la media y las 136 coincidencias es 1,65 % (2,25/136), solo orientativa. De 19 900 pares de discos hay **1 273** solapes con cos δ fijo y **1 275** esféricos, 10 a menos de 20″. El máximo de los 200 controles es 18,84. Para el TS local de 67,2765 hay 0/200 excedencias. El límite del 1,49 % presupone independencia.
- De 96 picos sin asociación, 59 superan el corte de 4,5′ y cuatro pasan las 22 máscaras. Sus NPZ coinciden con la caché. Repetí el ajuste MW, exploratorio para las entradas LV. Las vecindades son hipótesis.

| Tesela | TS MW | r_h (″) | Contraste con [VII/237](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=VII/237/pgc&PGC=15757,16904,3095684) y [NED](https://ned.ipac.caltech.edu/tap/) |
|---|---:|---:|---|
| 102038001 | 71,735 | 41,69 | PGC 16904, UGCA 106, SBm, a 2,02′ |
| 102028223 | 67,276 | 7,97 | Columba, la más compacta de las cuatro |
| 102028200 | 50,262 | 21,39 | [PGC 15757](https://ned.ipac.caltech.edu/byname?objname=PGC%2015757), S0, a 1,66′, z = 0,033360. [WISEA J043955.90-411449.9](https://ned.ipac.caltech.edu/byname?objname=WISEA%20J043955.90-411449.9), a 0,847′, tiene z = 0,034507 |
| 102009182 | 115,565 | 50,00 | PGC 3095684 a 1,94′. El ajuste llega a los límites de radio y de desplazamiento (ΔEste = −22″) |

Las líneas 2038 a 2043 asignan las notas por tesela y dejan PGC 3095684 como caso por defecto. Usar coordenadas y admitir «sin asociación».

## 3. Población, distancia y luminosidad

**Normalización cerrada.** Reconstruí las isocronas PARSEC y repetí 2 000 sorteos por caso, semilla 457, con las 18 fuentes dentro de 10,5″. El divisor es la fracción fotométrica en apertura y su producto por 10,5²/(10,5² + 7,969689²) = 0,634474 en el ejemplo Plummer. Coinciden L1895 a 1931, JSON y REPORT §7.3.

| DM | r_h (pc) | M_V de apertura [P16, P84], f_ap = 1 | M_init (M☉) | M_V ilustrativa, f_ap = 0,6345 | M_init ilustrativa (M☉) |
|---|---:|---|---:|---:|---:|
| 18,75 | 2,17 | +2,33 [+1,63, +2,94] | 33,3 | +1,75 | 52,6 |
| 22,25 | 10,89 | −1,17 [−1,85, −0,72] | 564,1 | −1,74 | 896,6 |
| 24,05 | 24,95 | −3,53 [−3,88, −3,16] | 4 035,4 | −4,04 | 6 355,8 |

M_init suma masas iniciales de fases 1 a 3, entre 0,09 y 0,793 M☉ a [M/H] = −1,80. La extrapolación presupone pertenencia y perfil. Siguen sin medirse masa dinámica, masa actual y luminosidad total.

**Distancia abierta.** Reproduje los 12 máximos de REPORT §7.1. Cada celda da DM y la penalización mínima Δln L para 1 a 4 Mpc respecto al máximo de su receta. Excluir el nodo 28,05, ya fuera de 4 Mpc, conserva los resultados.

| [M/H] | IYJH a 0,7″ | IYJH + DES4 | IYJH + Legacy forzada |
|---:|---:|---:|---:|
| −2,19 | 24,30 (1,57) | 24,30 (2,68) | 24,30 (1,72) |
| −1,80 | 24,05 (1,72) | 24,05 (3,77) | 24,05 (1,96) |
| −1,40 | 23,75 (5,12) | 23,70 (7,69) | 23,70 (5,99) |
| −1,00 | 23,40 (9,05) | 21,60 (13,90) | 23,35 (12,85) |

- A −1,80 las penalizaciones en DM 22,25 son 4,09 / 2,03 / 4,98. Al omitir una fuente en IYJH, 17/18 mantienen 24,05. **Sin el ID 10 obtengo 25,10, equivalente a 1,047 Mpc.** En dos bandas la referencia histórica da 22,25. OAT 3 conserva I y usa la rama logística si H queda por debajo de 2σ o el color sale de [−0,9, 1,5]. Afecta a 8, 12, 14, 17, 18 y 29 y da 17,65.
- Reextraje los controles a 10,5″ con el ruido de Columba, sin corte de pico. Para [Fornax 7](https://arxiv.org/abs/2609.14535), [Eridanus V](https://arxiv.org/abs/2611.16025) y VI obtuve 30/29/12 fuentes y **20,60/20,60/21,60**. La variante de 12″ da 20,60/20,70/21,75, RMS 0,284 mag. Se retira el supuesto suelo irreducible de 0,3 a 0,5 mag.
- Se ha probado una población estelar simple de 12,5 Gyr. Una anfitriona con nudos H II, un grupo de fondo y una lente quedan sin modelar. **Matiz en REPORT L124.** El intervalo 0,30 a 1,96 solo resume algunas recetas. El 0,30 corresponde a IYJH a 1,3″. Con DES4 a −1,80 es 3,77 y la tabla completa alcanza 13,90. Estas diferencias no comparan familias físicas.
- Confirmé M_I = 3,540 al final de fase 1. Para 56, 282, 646 kpc y 1 a 4 Mpc resulta **I₀ = 22,29 / 25,79 / 27,59 / 28,54 a 31,55**. El punto más azul añade 0,338 mag. Se ha retirado el corte aislado de 400 km/s en velocidad heliocéntrica. El seguimiento exige resolver 0,52″, medir completitud y obtener espectros de los componentes y vecinos rojos.

## 4. Fotometría, morfología y luz difusa

- [Gaia](https://gea.esac.esa.int/archive/) devuelve ocho referencias puntuales, excluido el ID 10. G7 cambia de `4804660204706799616` en DR3 a `4804660209004472192` en DR4, a 0,0326″ de MER. G1 está en candidatos a cuásar con z estimado 2,042. Al reconstruir la PSF con spline cúbico sin G1, la FWHM mediana pasa de 0,2034″ a 0,2073″ y las correcciones cambian ≤ 0,001654 mag. Recalculé aparte el estadístico de Kolmogórov-Smirnov (D = 0,970) y el máximo IYJH (DM 24,05). Ambos se mantienen. En L1101 y L1204 aún se llama estrellas a las ocho referencias.
- Con FITS, WCS de Astropy, aperturas y ajuste simultáneo independiente reproduje las **270 parejas válidas de flujo y error** del [CSV](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/outputs/columba_core34_morphology_and_photometry.csv) en IYJH y griz con diferencias < 0,00005 μJy. Se enmascaran Y del 16 y J del 27. Entre las 18 hay 1/1/2/2 negativos en griz, 12 detecciones H y 9 en las cuatro bandas Euclid. DES recupera los cuatro más brillantes, 10, 4, 24 y 22. En el ID 24, (g−r)₀ forzado = 0,776 ± 0,262 frente a 1,857 ± 0,778 en DES.
- El ajuste incluye **34 MER a ≤ 12″ y P01**. [ESA](https://eas.esac.esa.int/tap-server/tap) da 41 a 14″. Para 6/P01 obtengo correlaciones −0,782 / −0,712 / −0,693 / −0,602 en griz y −0,018 en VIS. El desplazamiento del 13 es 1,2504 px. Confirmé la inversión entre `TAP_SCHEMA` y la [DPDD](https://euclid.esac.esa.int/dr/dr1/dpdd/phzdpd/dpcards/phz_phzpfoutputforl3.html). El esquema asigna 1 a galaxia y 2 a estrella. La DPDD los invierte y concuerda mejor con las 36/40 referencias de Gaia que reciben 1. En los tres controles positivos, 30/31, 37/37 y 15/15 reciben 2. Procede mantener `phz_class` sin veto.
- Repetí el corte único a 2,5σ con ocho dilataciones, 6/59 y z = +1,303. La lista circular de 0,8″ parte de 2 920 MER más P01. Tras recortar al mosaico quedan 1 884 centros, 25 921 píxeles limpios en el núcleo, 26/60 y z = −0,162. A brillo **medio** dentro de 10″ de 27 y 28 mag/arcsec² recuperé 49,38 % y 63,47 % para Plummer, 51,86 % y 65,84 % para exponencial. Se sostiene la retirada de la detección difusa. Una anfitriona tenue sigue siendo posible.

## 5. Escala v1.0 y precedencia

El verificador ejecuta **5 familias contrafactuales más 1 base**. Admite los cinco dominios y solo E1 a E4, sin E0. Las etiquetas usan «·». Repetí la función en memoria sin editar archivos.

| Proposición | Resultado y límite |
|---|---|
| A · E1 · [OBJ] | Sobredensidad compacta cuantificada. Al variar por separado DES y controles cambió también la justificación. Con 3 DES y 1/125 conserva A, con 10/200 baja a B. Un antecedente da C · E1 · [OBJ]. Las contrapartidas no demuestran una población común. |
| S · E1 · [OBJ] | Impacto condicional de una UFD dominada por materia oscura a unos 282 kpc, 10,89 pc y M_V de apertura −1,17. Cambiar por separado distancia a 56,2 kpc, radio a 2,17 pc o M_V a +2,33 baja a B. L867 también acepta 646 kpc. Esa solución no acreditaría la hipótesis concreta del halo galáctico. |
| A · E1 · [INFRA] | Método reutilizable con tres recuperaciones. Al dejar dos, aun con 69 claves, baja a B y escribe 2/3. Faltan cielo reservado, máscara efectiva y medidas de pureza y completitud. |

Espectroscopia, SIMBAD y distancia estable juntos dejan ambas proposiciones físicas en E1. Al añadir dinámica o química, validación externa y exclusión cuantitativa de rivales, la simulación da E4. **Retirar cualquiera de los seis requisitos bloquea E4.** La madurez real sigue en E1.

[L41 del verificador](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/verify_bundle.py#L41) admite `D` y omite `Omega`, en contra de v1.0. Esto no afecta a las tres etiquetas. En los contrafactuales, L850 aún dice que la distancia está abierta al marcarla estable y L901 mantiene pendiente la calibración al activar E2. Las cifras sí cambian con las entradas.

**SkyDex, 20 de diciembre, 07:02:00 a 08:00:25 UTC.** Filtré por apertura o fusión y revisé los siete PR distintos, sus textos y posiciones. Cuatro transitorios Roman abiertos antes se fusionaron en el intervalo, [#2584](https://github.com/macrogrants/skydex/pull/2584/commits/37a59955944dc86edacb8635ba9f80a23a1d0fbd), [#2583](https://github.com/macrogrants/skydex/pull/2583/commits/bd231c03a8101aeaf04f94e320b9070dc4f26f4b), [#2581](https://github.com/macrogrants/skydex/pull/2581/commits/40b55edaf88ed62d9988e889236e7cca8c9c2830) y [#2582](https://github.com/macrogrants/skydex/pull/2582/commits/1d2607c688abcb987797330e0dde034f11ac791e). El más próximo es AT 2026aoem a 19,95°. Se abrieron y fusionaron [#2599](https://github.com/macrogrants/skydex/pull/2599/commits/847185c047419745aec7088b72d822be406cfc6a) (siete transneptunianos, mínimo de 59,86° en diez posiciones) y [#2600](https://github.com/macrogrants/skydex/pull/2600/commits/ba57a68ce9c93e5d15a6d66d4c94a57117af3291) (TIC 2232963, 73,90°). A las 08:00:19 se abrió [#2601](https://github.com/macrogrants/skydex/pull/2601/commits/e4af045935ff661992606ce743c5bdea9ad72b51) para TYC 6174-522-1 a 111,41°. La más próxima de sus 348 fuentes está a 111,32°. Ninguna identificación de la agrupación en 180″.

**SIMBAD pendiente.** A las 07:43:06 UTC hice una consulta TAP por sede a `basic`, cono ICRS de 0,05° alrededor del centro. [CDS](https://simbad.cds.unistra.fr/simbad/sim-tap) devolvió HTTP 404 y [CfA](https://simbad.cfa.harvard.edu/simbad/sim-tap) agotó 45 s. Mantengo `PENDING_SERVICE_OUTAGE`, `hits = null`. Portada y resumen limitan correctamente la prioridad a los archivos examinados. Retirar también «Unpublished» de L5 y actualizar la mención R2 en L3 y en los metadatos de los cuatro PNG (L48). El [registro de precedentes](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/data/gate_v0_exclusion_audit.json) sigue fechado a las 06:06 UTC. El corte de las 07:02 consta en R2.

## 6. Reproducción e inspección visual

Partí de 70 archivos en `%TEMP%` con `outputs/` y `figures/` vacíos, configuración nueva de Matplotlib, Agg y un hilo numérico. Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0 y Matplotlib 3.10.8. Usé Astropy 8.0.3 y consultas externas por separado.

| Comando | s | rc | stdout | stderr | Avisos |
|---|---:|---:|---:|---:|---:|
| `python -B -W error::RuntimeWarning reproduce_all.py` | 43,443 | 0 | 343 B | 0 B | 0 |
| `python -B verify_bundle.py --verify-sums` | 4,930 | 0 | 168 B | 0 B | 0 |

Recalculé SHA-256 y comparé también los bytes. **77/77 idénticos**, incluidos los tres resultados, cuatro PNG y ambos manifiestos. Sin extras ni U+2013/U+2014 en los textos de los tres originales y la copia. Los 63 insumos de v3 coinciden con R2, incluidos los 43 FITS autenticados en esa ronda. No repetí su descarga ni el barrido completo.

| Paquete | Entradas válidas | SHA-256 común de `manifest.sha256` y `SHA256SUMS.txt` |
|---|---:|---|
| [R1](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2/manifest.sha256) | 31/31 | `3cb1d7c2167eec4ff2f60a498956f6caf57a6588c529a560d41c61aabba526e5` |
| [R2](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v2/manifest.sha256) | 75/75 | `d799da417f774939757947f068318bdb2c5ff38c387340eea361077b8583afbc` |
| [R3](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/manifest.sha256) | 75/75 | `a7887c578b95aef83783e61330596b078dd36a85dc24312f3696f556fef03f82` |

Los inventarios antes y después coinciden en rutas, tamaños, contenido y última escritura de los 33, 77 y 77 ficheros originales. Inspeccioné los cuatro PNG regenerados a 300 ppp.

- [Figura 1](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/figures/fig1_columba_discovery_and_multifacility.png). Guías claras en (a) para 4, 6, 11 y P01. Los círculos de (e), (f) y (g) se rotulan como referencias de 6,6″, 10″ y 10″.
- [Figura 2](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/figures/fig2_fourband_cmd_and_parsec_isochrone.png). En (b) entran 18/18, incluido 17 en (−0,728, 26,717), y se ven las barras de Legacy 24. Mover la leyenda inferior derecha, que tapa parcialmente el 18 en (1,377, 26,161). En (d) se usan para Columba solo las magnitudes de apertura con r_h angular fijo de 7,97″. [Eridanus VI](https://arxiv.org/abs/2612.10813) queda en 37 pc (+8, −7), M_V = −1,8 (+0,5, −0,7).
- [Figura 3](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/figures/fig3_raw_psf_controls_and_injection_recovery.png). Reconté **67/67** extendidas en (b) entre −0,35 y 1,48. Dos superan 1,35 y el máximo es 1,3536. En (d) se distinguen controles solapados e inyecciones de tres inicios.
- [Figura 4](../wave8_moonshots_superlatives/40_omega_euclid_dr1_local_volume_resolved_ufds/bundle_p2_v3/figures/fig4_all_euclid_dr1_footprint_and_vpos.png). En (a) figuran la ascensión recta ICRS, este a la izquierda, y «Reference ultra-faint systems». Las marcas aún corresponden a −α. Conviene mostrar la ascensión recta real de 0° a 360°. En (b) se lee «Angle from Pawlowski+2021 VPOS Plane [deg]». Verifiqué 13,41° al plano a DM 22,25. Los círculos huecos y las llamadas distinguen Fornax dSph de Fornax 7 y SMC del triángulo de DM 18,75, aunque los símbolos se tocan.

**Decisión editorial.** Devolver v3 por el recuento de omisiones. Conservar la candidatura para seguimiento. La prioridad absoluta, la distancia y la naturaleza física siguen abiertas a E1.
