

\# Fuentes de datos



\## Proyecto Mesa de Corte Wintec 2026



Grupo 05 - Diplomado en Ingeniería de Datos con Python.



\## 1. Registros industriales Wintec



\- Fuente: registros de eventos de la mesa de corte.

\- Archivos: HOP0001 a HOP0005 en formato CSV.

\- Periodo: mayo a noviembre de 2026.

\- Registros originales: 144112.

\- Licencia: propiedad de Wintec, uso restringido.

\- Acceso: requiere autorización de la empresa.



Los archivos originales no se publican en este

repositorio por motivos de confidencialidad.



Regeneración: cargar los cinco archivos originales

autorizados al ejecutar el notebook en Google Colab.



\## 2. Banco Mundial



\- Fuente: World Development Indicators (WDI).

\- Indicador: PA.NUS.FCRF.

\- Periodo: 2015-2025.

\- Licencia: CC BY 4.0.

\- Fecha de consulta: 01-12-2026.

\- URL: https://api.worldbank.org/v2/



Regeneración: ejecutar la función de consulta WDI

incorporada en el notebook.



\## 3. Banco Central de Chile



\- Fuente: Base de Datos Estadísticos (BDE).

\- Indicador: F073.TCO.PRE.Z.D.

\- Variable: dólar observado.

\- Periodo: mayo a noviembre de 2026.

\- Fecha de consulta: 01-12-2026.

\- URL: https://www.bcentral.cl/

\- Condiciones de reutilización: consultar términos

&#x20; oficiales del Banco Central de Chile.



Regeneración: consultar la API GetSeries y calcular

el promedio mensual de las observaciones diarias.



Las credenciales no se incluyen en el repositorio.



\## 4. Comisión Nacional de Energía



\- Fuente: histórico PMM SEN.

\- Variable: Precio Medio de Mercado.

\- Unidad: CLP/kWh.

\- Periodo utilizado: junio a noviembre de 2026.

\- Fecha de consulta: 01-12-2026.

\- URL: https://www.cne.cl/

\- Condiciones de reutilización: consultar términos

&#x20; oficiales de la CNE.



Regeneración: descargar programáticamente el

archivo histórico oficial, seleccionar la hoja

PMM SEN y normalizar fechas y precios.



Se utilizó la descarga programática como

contingencia ante la mantención de la API energética.



Mayo se excluye del análisis energético por falta

de información recuperada.



\## 5. Consideraciones metodológicas



\- Dotación: 3 operarios.

\- Sueldo referencial: USD 900 por operario.

\- Horas mensuales: 182 por operario.

\- Potencia eléctrica estimada: 15 kW.

\- Intervalo operativo máximo: 30 minutos.



Los costos calculados son estimaciones y no

representan costos contables reales de Wintec.



La licencia MIT del repositorio se aplica al código

propio autorizado, no a los datos de terceros.



