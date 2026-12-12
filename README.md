# Temperaturas diarias en Seattle · 2012–2015

¿El día más caluroso ocurrió en el mes con el promedio de máximas más alto? El análisis compara picos diarios con promedios mensuales y frecuencia de días cálidos.

## Datos

Se incluye una copia de [Seattle Weather de Vega Datasets](https://raw.githubusercontent.com/vega/vega-datasets/main/data/seattle-weather.csv). Cada fila representa un día entre el 1 de enero de 2012 y el 31 de diciembre de 2015. Se usan date (fecha), temp_max y temp_min (temperaturas diarias en °C). El archivo representa una sola ciudad y carece de identificador de estación. Por eso se calcula el máximo del período para la serie completa.

## Reproducir el análisis

Descargá y descomprimí el proyecto o cloná el repositorio. Abrí una terminal en la carpeta que contiene analisis.py. Se probó con Python 3.12 y DuckDB 2.0.1. Se necesita conexión para instalar la dependencia. El CSV ya está incluido.

```bash
python -m pip install -r requirements.txt
python analisis.py
```

En Windows podés reemplazar python por py. En macOS o Linux podés usar python3. Para guardar las cuatro tablas en un archivo de texto, ejecutá `python analisis.py > resultados.txt`.

## Método y resultados

DuckDB abre una conexión en memoria y registra el CSV como vista virtual. TRY_CAST convierte las temperaturas ilegibles en NULL. Después del control de calidad se excluyen días sin fecha, sin alguna temperatura o con máxima inferior a la mínima. El CSV original queda intacto.

| Pregunta | Resultado |
| --- | --- |
| ¿Qué cobertura hay? | 1.461 filas y 1.461 fechas distintas. Sin temperaturas faltantes ni invertidas. |
| ¿Qué mes tuvo la mayor media de máximas? | Julio de 2015, con 28,09 °C en 31 días. Su media de mínimas fue de 15,50 °C. |
| ¿Cuál fue el pico diario? | 35,6 °C el 11 de agosto de 2014. |
| ¿Qué meses tuvieron al menos tres días con máximas de 30 °C o más? | Diez meses cumplieron el criterio. Julio de 2015 encabezó la lista con 11 días, seguido por julio de 2014 con 9. |

La segunda consulta devuelve 48 meses en orden cronológico. El promedio de máximas usa la máxima de cada día, incluso los días frescos. La cuarta consulta cuenta únicamente los días que alcanzaron el umbral elegido. No exige días consecutivos.

El pico de agosto de 2014 describe un solo día. Julio de 2015 se destacó por la frecuencia de temperaturas altas y el promedio mensual. Estos cuatro años permiten describir la muestra, pero son insuficientes para establecer una tendencia climática de largo plazo.
