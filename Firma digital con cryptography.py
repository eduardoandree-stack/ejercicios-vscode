from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

privada = ec.generate_private_key(ec.SECP256R1())
publica = privada.public_key()

pem = privada.private_bytes(
    serialization.Encoding.PEM,
    serialization.PrivateFormat.PKCS8,
    serialization.NoEncryption())

firma = privada.sign(
    b"Envia 1 Euro al IBAN 123",
    ec.ECDSA(hashes.SHA256()))

try:
    publica.verify(
        firma, 
        b"Envia 1 Euro al IBAN 123",
        ec.ECDSA(hashes.SHA256()))
    print("Verificacion OK")
except InvalidSignature:
    print("Verificacion NOK")
# Verificacion OK

try:
    publica.verify( 
        firma, 
        b"Envia 100 Euros al IBAN 456",
        ec.ECDSA(hashes.SHA256()))
    print("Verificacion OK")
except InvalidSignature:
    print("Verificacion NOK")
# Verificacion NOK