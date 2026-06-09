
#CODIGO_SUCIO: Concatenación insegura de variables en consultas SQL
def buscar_usuario_inseguro(cursor, entrada_usuario):
 	# ERROR: Concatenación directa de variables
 	query = "SELECT * FROM usuarios WHERE nombre = '" + entrada_usuario + "'"
 	cursor.execute(query)

 def buscar_usuario_seguro(cursor, entrada_usuario):
 	# CORRECTO: Parámetros nativos seguros
 	cursor.execute("SELECT * FROM usuarios WHERE nombre = %s", (entrada_usuario,))
    
# REGLA:
rules:
  - id: inyeccion-sql-concatenacion
    patterns:
      - pattern-either:
          - pattern: $DB.execute("..." + $VAR + "...")
          - pattern: |
              $QUERY = "..." + $VAR + "..."
              $DB.execute($QUERY)
      - pattern-not: $DB.execute("...", ...)
    message: "CRÍTICO: Riesgo severo de Inyección SQL. Use consultas parametrizadas."
    severity: ERROR
    languages:
      - python
