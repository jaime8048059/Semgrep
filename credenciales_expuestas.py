
# Configuraciones del servicio cloud
 URL_PROD = "https://api.produccion.com/v1"
 API_KEY_SECRET = "sk_live_51NxW23A8FjKLe9023XyZ" # ERROR: Secreto expuesto

 def conectar_servicio():
 	token_temporal = "temp_990123" # Cadena normal
 	client.auth(token=API_KEY_SECRET)
     
# REGLA:
rules:
  - id: api-key-hardcoded
    patterns:
      - pattern: $X = "$VAL"
      - metavariable-regex:
          metavariable: $X
          regex: (?i)(.*_KEY.*|.*SECRET.*|.*TOKEN.*)
      - metavariable-regex:
          metavariable: $VAL
          regex: ^.{15,}$
    message: "SEGURIDAD: Posible credencial o API Key expuesta directamente en la variable '$X'."
    severity: ERROR
    languages:
      - python
      
    