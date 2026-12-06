\# Validación de respaldos de fuentes externas



\*\*Proyecto:\*\* Mesa de Corte Wintec 2026



\*\*Diplomado:\*\* Ingeniería de Datos con Python - DPL1056



\*\*Grupo:\*\* 05



\*\*Fecha de validación:\*\* 06/12/2026



\## Objetivo



Comprobar la disponibilidad, integridad y lectura de los archivos CSV de respaldo sin realizar nuevas consultas a las fuentes externas.



\## Resultados



| Fuente | Archivo | Registros | Resultado |

|---|---|---:|---|

| Banco Mundial | wdi\_respaldo.csv | 55 | Correcto |

| Banco Central de Chile | dolar\_mensual.csv | 7 | Correcto |

| Comisión Nacional de Energía | energia\_mensual.csv | 6 | Correcto |



\## Controles realizados



\- Validación de cantidad de registros.

\- Verificación de datos faltantes.

\- Verificación de claves duplicadas.

\- Validación de períodos mensuales.

\- Exclusión de mayo de 2026 del respaldo energético.

\- Lectura local mediante pandas.

\- Lectura de los respaldos sin realizar nuevas consultas a las APIs.



\## Resultado de la prueba



VALIDACION EXITOSA



Respaldos leídos sin consultar las APIs.



\## Limitaciones



La prueba confirma la lectura y consistencia básica de los respaldos locales. La recuperación automática ante fallas de las fuentes externas y la ejecución completa del análisis en modo offline deben validarse por separado.



\## Trazabilidad



\- Pull Request #5.

\- Commit de incorporación de respaldos: eef6417.

\- Commit de integración: 2916596.

\- Issue relacionado: #3.



\## Seguridad



Los respaldos contienen indicadores externos procesados. No incluyen credenciales ni registros industriales originales de Wintec.

