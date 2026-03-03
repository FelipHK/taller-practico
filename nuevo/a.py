import hashlib
import sys

try:
    from cryptography.fernet import Fernet
except ImportError:
    sys.exit("Error: El módulo 'cryptography' no fue encontrado. Por favor instálelo ejecutando: pip install cryptography")

def simular_transaccion_financiera():
    print("--- INICIANDO TRANSACCIÓN SEGURA ---")
    
    # 1. Obtener mensaje
    entrada_usuario = input("Ingrese el mensaje de la transacción (o presione Enter para usar el ejemplo): ")
    if entrada_usuario:
        mensaje_transaccion = entrada_usuario
    else:
        mensaje_transaccion = "Transacción: Transferir $5,000,000 COP a la cuenta 987654321."
    mensaje_bytes = mensaje_transaccion.encode('utf-8')
    
    # 2. Generar Hash (Integridad)
    hash_original = hashlib.sha256(mensaje_bytes).hexdigest()
    print(f"\n[EMISOR] Hash SHA-256 original: {hash_original}")
    
    # 3. Cifrar Mensaje (Confidencialidad)
    clave_simetrica = Fernet.generate_key()
    cipher_suite = Fernet(clave_simetrica)
    
    mensaje_cifrado = cipher_suite.encrypt(mensaje_bytes)
    print(f"[EMISOR] Mensaje cifrado (AES): {mensaje_cifrado}")
    
    print("\n... Transmitiendo datos ...")
    
    # 4. Recepción y Validación
    # Descifrar mensaje
    mensaje_descifrado_bytes = cipher_suite.decrypt(mensaje_cifrado)
    mensaje_recibido = mensaje_descifrado_bytes.decode('utf-8')
    
    # Calcular hash de lo recibido
    hash_calculado_receptor = hashlib.sha256(mensaje_descifrado_bytes).hexdigest()
    print(f"\n[RECEPTOR] Hash calculado al recibir: {hash_calculado_receptor}")
    
    # Verificar integridad
    if hash_original == hash_calculado_receptor:
        print(f"\n✅ VALIDACIÓN EXITOSA: La integridad está intacta. No hubo ataque MITM.")
        print(f"✅ DATOS RECUPERADOS: {mensaje_recibido}")
    else:
        print("\n❌ ALERTA DE SEGURIDAD: Los hashes no coinciden. Los datos fueron alterados.")

# Ejecutar la simulación
simular_transaccion_financiera()