

\# Mesa de Corte Wintec 2026



\## 1. Big Idea



La mejora de la productividad industrial permite compensar

el incremento de los costos laborales y energéticos,

reduciendo el costo operacional estimado por plancha.



\*\*Diplomado en Ingeniería de Datos con Python\*\*



\- Asignatura: DPL1056

\- Grupo: 05

\- Entrega: 2

\- Periodo analizado: mayo a noviembre de 2026



\## 2. Preguntas analíticas



\*\*P1:\*\* ¿Cómo afectan las variaciones del tipo de cambio

y la productividad mensual al costo referencial de mano

de obra por plancha cortada?



\*\*P2:\*\* ¿Cómo influye la evolución del precio de la

electricidad y el rendimiento de la mesa de corte

en el costo energético estimado por plancha?



\## 3. Principales hallazgos



\### Hallazgo 1: La producción aumenta con las horas operativas



Se identificó una correlación positiva de 0,8661 entre

las horas operativas y la producción diaria, considerando

132 jornadas registradas.



!\[Relacion entre produccion y horas](figures/DISPERSION.png)



\### Hallazgo 2: Noviembre recupera la productividad



La mediana diaria de productividad aumentó desde

18,21 planchas por hora en agosto hasta 21,44 en noviembre.



!\[Evolucion temporal de productividad](figures/SERIE.png)



\### Hallazgo 3: Mayor productividad permite reducir costos



El costo operacional estimado disminuyó desde

825,73 CLP por plancha en agosto hasta 759,37 CLP

en noviembre, equivalente a una reducción del 8,04%.



!\[Costos operacionales](figures/barras%20de%20costos.png)



Los resultados corresponden a un modelo referencial

y no constituyen costos contables reales de Wintec.



\## 4. Cómo reproducir el análisis



\[!\[Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/blob/main/notebooks/E1\_GRUPO\_05\_Wintec.ipynb)



\### Requisitos



\- Python 3.

\- Google Colab o entorno Jupyter.

\- Bibliotecas indicadas en requirements.txt.

\- Acceso autorizado a los registros productivos.

\- Credenciales del Banco Central para consultas en vivo.



\### Instalación



```bash

pip install -r requirements.txt

```



\### Ejecución



1\. Abrir el notebook desde la insignia de Colab.

2\. Reiniciar el entorno de ejecución.

3\. Ejecutar todas las celdas.

4\. Cargar los archivos productivos autorizados.

5\. Introducir las credenciales cuando corresponda.

6\. Verificar las tablas y visualizaciones generadas.



Los archivos industriales originales no se publican

por motivos de confidencialidad.



\## 5. Estructura del repositorio



| Elemento | Descripción |

|---|---|

| notebooks/ | Notebook del análisis |

| figures/ | Visualizaciones exportadas |

| data/ | Documentación y respaldos autorizados |

| src/ | Módulos Python previstos para las mejoras |

| tests/ | Pruebas previstas para las mejoras |

| requirements.txt | Dependencias Python |

| LICENSE | Licencia MIT del código |

| .gitignore | Exclusiones de seguridad |

| README.md | Documentación principal |



\## 6. Fuentes y licencias



| Fuente | Información | Licencia o condiciones |

|---|---|---|

| Wintec | Registros productivos | Uso restringido |

| Banco Mundial | Indicadores WDI | CC BY 4.0 |

| Banco Central de Chile | Dólar observado | Términos oficiales BCCh |

| Comisión Nacional de Energía | PMM SEN | Términos oficiales CNE |



La fuente energética sustituye OpenStreetMap según

la autorización recibida para la Entrega 1.



La información CNE se obtuvo mediante descarga

programática del histórico oficial como contingencia

ante la indisponibilidad de su API.



Más información en \[data/README.md](data/README.md).



\### Limitaciones



\- Potencia eléctrica estimada de 15 kW.

\- Tres operarios con remuneraciones referenciales.

\- Precio energético de referencia, no tarifa contractual.

\- Mayo excluido del análisis energético.

\- Tiempo operativo estimado mediante intervalos de eventos.

\- Los resultados no representan costos contables reales.



\## 7. Equipo, contribuciones y uso de IA



| Integrante | Rol propuesto | Pull Requests |

|---|---|---|

| Luis Silva | Integración y control de versiones | Pendiente |

| Ivan Gallegos | Mejoras analíticas y validación | Pendiente |



\### Declaración de inteligencia artificial



Se utilizó ChatGPT de OpenAI como herramienta de apoyo

para la elaboración de código Python, documentación,

interpretación de resultados y orientación sobre Git.



Los integrantes son responsables de revisar, comprender,

validar y ejecutar los cambios incorporados.



\## Licencia



El código propio autorizado se distribuye bajo licencia MIT.

Los datos conservan las condiciones de sus fuentes.



