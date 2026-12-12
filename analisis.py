"""Exploración de temperaturas diarias de Seattle con DuckDB."""
from pathlib import Path
import duckdb

archivo = Path(__file__).with_name("seattle-weather.csv")
con = duckdb.connect(":memory:")

# Una vista permite consultar el CSV por nombre sin copiarlo a una base.
con.read_csv(str(archivo)).create_view("origen")
con.execute("""
    CREATE VIEW clima AS
    SELECT CAST("date" AS DATE) AS fecha,
           TRY_CAST(temp_max AS DOUBLE) AS maxima,
           TRY_CAST(temp_min AS DOUBLE) AS minima
    FROM origen
""")

def mostrar(titulo, consulta):
    print("\n" + titulo)
    resultado = con.execute(consulta)
    print(" | ".join(col[0] for col in resultado.description))
    for fila in resultado.fetchall():
        print(" | ".join(map(str, fila)))

# 1. Revisamos la cobertura antes de descartar valores.
mostrar("Control de calidad", """
    SELECT COUNT(*) AS filas, COUNT(DISTINCT fecha) AS fechas,
           COUNT(*) - COUNT(maxima) AS sin_maxima,
           COUNT(*) - COUNT(minima) AS sin_minima,
           COUNT(*) FILTER (WHERE maxima < minima) AS invertidas
    FROM clima
""")

# Para comparar ambas temperaturas usamos los mismos días en cada cálculo.
con.execute("""
    CREATE VIEW dias_validos AS
    SELECT fecha, maxima, minima
    FROM clima
    WHERE fecha IS NOT NULL AND maxima IS NOT NULL
      AND minima IS NOT NULL AND maxima >= minima
""")

# 2. Diferenciamos, por ejemplo, enero de 2012 de enero de 2013.
mostrar("Promedios mensuales (°C)", """
    SELECT strftime(fecha, '%Y-%m') AS mes, COUNT(*) AS dias,
           ROUND(AVG(maxima), 2) AS media_max,
           ROUND(AVG(minima), 2) AS media_min
    FROM dias_validos
    GROUP BY mes
    ORDER BY mes
""")

# 3. Conservamos todas las fechas en caso de empate.
mostrar("Máxima del período en Seattle (°C)", """
    SELECT fecha, maxima
    FROM dias_validos
    WHERE maxima = (SELECT MAX(maxima) FROM dias_validos)
    ORDER BY fecha
""")

# 4. El umbral de 30 °C es un criterio descriptivo elegido para el análisis.
mostrar("Meses con al menos tres días de 30 °C o más", """
    SELECT strftime(fecha, '%Y-%m') AS mes, COUNT(*) AS dias_calidos
    FROM dias_validos
    WHERE maxima >= 30
    GROUP BY mes
    HAVING COUNT(*) >= 3
    ORDER BY dias_calidos DESC, mes
""")
con.close()
