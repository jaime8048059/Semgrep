
# CODIGO_SUCIO: Uso de manejo de excepciones inadecuado
def procesar_pago(transaccion):
    try:
        ejecutar_cargo(transaccion)
    except ValueError:
        log_error("Fallo de valor esperado") # Manejo correcto (no se captura)
        return False
    except:
        pass # USO SUCIO: Oculta fallas críticas del sistema
def leer_archivo(ruta):
    try:
        with open(ruta, 'r') as f: return f.read()
    except Exception:
        pass # USO SUCIO: Captura la clase base Exception y la ignora

# REGLA
rules:
  - id: control-excepciones-silencioso
    pattern-either:
      - pattern: |
          try:
              ...
          except:
              pass
      - pattern: |
          try:
              ...
          except Exception:
              pass
    message: "CALIDAD: Bloque except vacío con 'pass' detectado. Rompe la mantenibilidad y depuración."
    severity: WARNING
    languages:
      - python