import secrets

def generate_isn():
    return secrets.randbits(32)

isn_client = generate_isn()
isn_server = generate_isn()
print(f"Client ISN: {isn_client}")
print(f"Server ISN: {isn_server}")

#example ACK calculation
def add1_mod32(x):
    return (x + 1) & 0xFFFFFFFF

ack_from_server = add1_mod32(isn_client)
ack_from_client = add1_mod32(isn_server)
print(f"\nServer ACK: {ack_from_server}")
print(f"Client ACK: {ack_from_client}")
