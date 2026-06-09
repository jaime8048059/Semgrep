
# CODIGO_SUCIO: Deserialización insegura con 'pickle.loads'
import pickle
 import base64

 def recibir_paquete_red(socket_cliente):
 	datos_crudos = socket_cliente.recv(1024)
 	# INSEGURO: Carga dinámica sin sanitizar
 	objeto_final = pickle.loads(datos_crudos)
 	return objeto_final

 def leer_backup_local():
 	# EXCEPCIÓN SEGURA: Texto binario fijo local
 	cadena_segura = b"gASVDAAAAAAAAACMCWhvbGEgbXVuZG+UaS4="
 	return pickle.loads(base64.b64decode(cadena_segura))

# REGLA: 
rules:
  - id: deserializacion-inseguro-pickle
    patterns:
      - pattern: pickle.loads($ARG)
      - pattern-not: pickle.loads(base64.b64decode(...))
    message: "AMENAZA ALTA: Uso de 'pickle.loads' expone a RCE. Use JSON en su lugar."
    severity: ERROR
    languages:
      - python