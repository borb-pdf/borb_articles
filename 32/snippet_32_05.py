from datetime import datetime, timedelta, timezone
from secrets import token_hex
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.serialization import pkcs12
from cryptography.x509.oid import NameOID

# Create a disposable demonstration credential, not a production identity.
key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
identity = x509.Name([
    x509.NameAttribute(NameOID.COMMON_NAME, "Demo Delivery Approver"),
])
now = datetime.now(timezone.utc)
certificate = (
    x509.CertificateBuilder()
    .subject_name(identity)
    .issuer_name(identity)
    .public_key(key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(now - timedelta(minutes=5))
    .not_valid_after(now + timedelta(days=365))
    .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
    .sign(key, hashes.SHA256())
)
password = token_hex(24).encode("ascii")
pkcs12_data = pkcs12.serialize_key_and_certificates(
    name=b"Demo Delivery Approver",
    key=key,
    cert=certificate,
    cas=None,
    encryption_algorithm=serialization.BestAvailableEncryption(password),
)
