
# Mesa de Corte Wintec 2026

Diplomado en Ingeniería de Datos con Python - DPL1056

**Grupo 05 | Entrega 2**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/blob/main/notebooks/E1_GRUPO_05_Wintec.ipynb)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec?quickstart=1)

## 1. Big Idea

La mejora de la productividad industrial permite compensar parcialmente el incremento de los costos laborales y energéticos, reduciendo el costo operacional estimado por plancha.

## 2. Preguntas analíticas

- ¿Cómo afectan el tipo de cambio y la productividad al costo de mano de obra por plancha?
- ¿Cómo influye el precio de la electricidad en el costo operacional?
- ¿Qué variable presenta el mayor impacto económico dentro de los escenarios simulados?

## 3. Principales hallazgos

### Producción y horas operativas

Se obtuvo una correlación de Pearson de 0,8661, considerando 132 jornadas registradas.

![Producción](figures/DISPERSION.png)

### Evolución de la productividad

La mediana diaria aumentó desde 18,21 planchas por hora en agosto hasta 21,44 en noviembre.

![Productividad](figures/SERIE.png)

### Costos operacionales

Agosto presentó el mayor costo operacional estimado, con 825,73 CLP por plancha.

![Costos](figures/barras%20de%20costos.png)

### Mejoras incorporadas en la Entrega 2

Se desarrolló un modelo de sensibilidad con 270 escenarios para el período junio-noviembre de 2026.

Parámetros evaluados:

- Potencia eléctrica: 10, 15 y 20 kW.
- Sueldo mensual: USD 810, 900 y 990.
- Dotación: tres operarios.
- Productividad: variaciones entre -20 % y +20 %.

### Sensibilidad a la productividad

![Sensibilidad productiva](figures/e2_sensibilidad_productividad.png)

### Sensibilidad energética

![Sensibilidad energética](figures/e2_sensibilidad_energia.png)

### Impacto económico por variable

![Gráfico tornado](figures/e2_grafico_tornado.png)

El modelo estima que un aumento de productividad del 20 % podría reducir el costo unitario de noviembre desde 759,37 hasta 632,81 CLP por plancha, manteniendo constantes los costos horarios.

Los escenarios son hipotéticos y no representan ahorros efectivamente obtenidos.

## 4. Reproducibilidad

### Requisitos

- Python 3.
- Google Colab o Jupyter.
- Dependencias especificadas en requirements.txt.
- Registros productivos autorizados.
- Credenciales del Banco Central para consultas en vivo.

### Instalación

```bash
pip install -r requirements.txt
```

### Ejecución

1. Abrir el notebook mediante el enlace de Colab.
2. Cargar los archivos productivos autorizados.
3. Ejecutar las celdas en orden.
4. Introducir las credenciales cuando corresponda.
5. Verificar los resultados y las visualizaciones.

Los registros industriales originales no se publican por motivos de confidencialidad.

### Ejecución en GitHub Codespaces

1. Botón **Code → Codespaces → Create codespace on main** (o la insignia). Tarda 2 a 4 minutos: instala Python 3.12, `requirements.txt` y las extensiones.
2. Token del BCCh (opcional): GitHub → **Settings → Codespaces → Secrets** → `BCCH_TOKEN`. Sin token se usan los valores de respaldo.
3. Arrastrar los cinco `HOP*.csv` autorizados a `data/` (git los ignora; no se publican).
4. Abrir `notebooks/E1_GRUPO_05_Wintec.ipynb` → **Select Kernel → Python 3.12** → **Run All**.
5. Antes de un commit: **Clear All Outputs**. Al terminar: detener el codespace en github.com/codespaces.

## 5. Estructura del repositorio

| Elemento | Descripción |
|---|---|
| .devcontainer/ | Configuración de GitHub Codespaces (Python 3.12 y dependencias) |
| notebooks/ | Notebook del proyecto |
| figures/ | Figuras exportadas mediante Python |
| data/ | Documentación de fuentes y respaldos |
| requirements.txt | Dependencias de Python |
| LICENSE | Licencia MIT |
| .gitignore | Exclusiones de seguridad |
| README.md | Documentación principal |

## 6. Fuentes, licencias y limitaciones

- Wintec: registros industriales de uso restringido.
- Banco Mundial: indicadores WDI.
- Banco Central de Chile: dólar observado.
- Comisión Nacional de Energía: histórico PMM SEN.

Consultar [documentación de datos](data/README.md).

### Limitaciones

- Potencia eléctrica referencial de 15 kW.
- Remuneraciones estimadas.
- Precio energético de referencia.
- Exclusión de mayo del análisis energético.
- Tiempo operativo estimado mediante intervalos de eventos.
- Los costos no representan costos contables reales.

La fuente energética sustituye OpenStreetMap según la autorización recibida para la Entrega 1.

## 7. Equipo, contribuciones y uso de IA

### Integrantes

| Integrante | Responsabilidad |
|---|---|
| Luis Silva | Análisis de sensibilidad y control de versiones |
| Iván Gallegos | Adquisición y validación de datos |


### Trazabilidad del desarrollo

- [Issue #1 - Sensibilidad de costos](https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/issues/1)
- [PR #2 - Análisis de sensibilidad](https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/pull/2)
- [Issue #3 - Adquisición y validación de datos](https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/issues/3)
- [PR #4 - Actualización del README](https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/pull/4)
- [PR #5 - Respaldos de fuentes externas](https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/pull/5)
- [PR #6 - Seguridad del repositorio](https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/pull/6)
- [PR #7 - Validación de respaldos CSV](https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/pull/7)
- [PR #8 - Actualización del encabezado del notebook](https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/pull/8)

La rama principal cuenta con protección activa, requiere Pull Requests y al menos una aprobación de otro integrante antes de integrar modificaciones.



### Declaración de uso de inteligencia artificial

Se utilizó ChatGPT como herramienta de apoyo para el desarrollo de código Python, documentación, interpretación de resultados y orientación sobre Git.

Los integrantes son responsables de revisar, comprender y validar las contribuciones incorporadas.

## Licencia

El código propio autorizado se distribuye bajo licencia MIT. Los datos conservan las condiciones de sus respectivas fuentes.

---

## 8. Proyecto Integrador (PI)

### Objetivo

Transformar el análisis desarrollado en las entregas E1 y E2
en un pipeline modular, reproducible y automatizado,
orientado al procesamiento de registros industriales y al
análisis de productividad y costos operacionales.

### Arquitectura del pipeline

```mermaid
flowchart TD
    A[Registros industriales HOP] --> C[Adquisicion]
    B[Fuentes economicas externas] --> C
    S[Datos sinteticos] --> C
    C --> D[Limpieza y depuracion]
    D --> E[Indicadores de productividad]
    E --> F[Costos operacionales]
    F --> G[Visualizaciones]
    G --> H[Exportacion CSV JSON PNG]
    I[Pruebas pytest] --> J[GitHub Actions]
    J --> S
    H --> K[Resultados de demostracion]
```

### Estructura técnica

| Módulo | Responsabilidad |
|---|---|
| src/adquisicion.py | Lectura y consolidación de archivos HOP |
| src/respaldos.py | Recuperación y validación de fuentes externas |
| src/limpieza.py | Depuración y eliminación de duplicados |
| src/productividad.py | Indicadores diarios y mensuales |
| src/costos.py | Cálculo de costos operacionales |
| src/visualizaciones.py | Generación automática de gráficos |
| src/pipeline.py | Orquestación del procesamiento |
| src/datos_sinteticos.py | Generación reproducible de datos ficticios |
| tests/ | Pruebas unitarias y de integración |
| .github/workflows/ | Automatización mediante GitHub Actions |
| outputs/ | Resultados locales excluidos de Git |

### Instalación

Entorno de referencia: Python 3.13.

```bash
python -m pip install -r requirements.txt
```

### Ejecución con datos reales

Los cinco archivos industriales originales deben estar
disponibles en el directorio data/ y contar con autorización
de Wintec.

```bash
python -m src.pipeline
```

Los registros originales no se incluyen en el repositorio
por motivos de confidencialidad.

### Ejecución reproducible con datos sintéticos

No requiere acceso a los registros industriales originales.

```bash
python -m src.datos_sinteticos
python -m src.pipeline --datos outputs/demo/data --salida outputs/demo/resultados
```

La semilla predeterminada es 42, lo que permite reproducir
la generación de datos de demostración.

### Validación de resultados reales

| Indicador | Resultado validado |
|---|---:|
| Registros originales | 144112 |
| Fechas inválidas | 0 |
| Duplicados eliminados | 1 |
| Activaciones depuradas | 17262 |
| Horas operativas estimadas | 839.6567 |
| Jornadas analizadas | 132 |
| Productividad global | 20.5584 |
| Correlación de Pearson | 0.8661 |
| Gráficos generados automáticamente | 5 |
| Tiempo de ejecución local observado | 2.23 segundos |

La modularización reproduce los indicadores y costos
mensuales obtenidos en las entregas anteriores.

### Calidad y pruebas automatizadas

```bash
python -m pytest tests -v -W error
```

| Componente | Pruebas aprobadas localmente |
|---|---:|
| Calidad de datos | 8 |
| Productividad | 7 |
| Costos operacionales | 8 |
| Integración del pipeline | 1 |
| Total | 24 |

Resultado de la validación local:
24 pruebas aprobadas, sin errores ni advertencias.

Las pruebas utilizan registros sintéticos y respaldos
económicos, sin requerir archivos industriales privados.

### Automatización y publicación

El proyecto incorpora dos workflows de GitHub Actions:

- pipeline.yml: instalación de dependencias, validación
  de sintaxis, ejecución de pruebas y reporte XML.
- demostracion.yml: generación de datos sintéticos,
  ejecución del pipeline y publicación de resultados
  de demostración.

Consultar el estado de ejecución en:

https://github.com/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/actions

La integración continua fue validada mediante GitHub Actions.

Se corrigió una incompatibilidad entre Matplotlib y Pyparsing,
manteniendo el control estricto de advertencias.

Los workflows automatizan las pruebas, la generación de datos
sintéticos y la publicación de resultados de demostración,
sin utilizar registros industriales confidenciales.

### Resultados generados

- productividad_diaria.csv
- productividad_mensual.csv
- costos_operacionales.csv
- calidad_datos.json
- resumen_indicadores.json
- figures/01_produccion.png
- figures/02_productividad.png
- figures/03_correlacion.png
- figures/04_costos.png
- figures/05_sensibilidad.png

### Seguridad y confidencialidad

- Los registros industriales originales permanecen privados.
- Las credenciales no se almacenan en el repositorio.
- Los resultados locales se excluyen mediante .gitignore.
- La demostración pública utiliza producción sintética.
- Los datos sintéticos no representan la producción real.
- Los costos corresponden a estimaciones referenciales.

### Limitaciones y trabajo futuro

- Validación definitiva de la integración continua en Linux.
- Incorporación de todas las visualizaciones del notebook
  al pipeline modular.
- Ampliación de la adquisición directa desde fuentes externas.
- Actualización periódica de indicadores.
- Validación de costos con información contable autorizada.
- Confirmación de las condiciones de redistribución de CNE.

### Equipo

Grupo 05 - Diplomado en Ingeniería de Datos con Python.

- Luis Silva.
- Iván Gallegos.

Asignatura: DPL1056.
Proyecto Integrador: Mesa de Corte Wintec 2026.
```
