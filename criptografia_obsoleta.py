
# CODIGO_SUCIO: Uso inseguro de MD5 para almacenar contraseñas
import hashlib

def registrar_usuario(username, password):
    # USO INSEGURO: MD5 está roto
    hash_object = hashlib.md5(password.encode())
    return hash_object.hexdigest()

def generar_token(data):
    # Segunda ocurrencia detectada por la elipsis
    return hashlib.md5(data.encode()).hexdigest()

# REGLA: 
rules:
  - id: detectar-md5-inseguro
    pattern: hashlib.md5(...)
    message: "CRÍTICO: No use MD5 para hashing de seguridad. Cámbielo por SHA-256 o bcrypt."
    severity: ERROR
    languages:
      - python
