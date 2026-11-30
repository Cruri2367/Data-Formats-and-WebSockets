frame = bytes.fromhex(
    "81 85 37 FA 21 3D 7F 9F 4D 51 58"
)

fin = (frame[0] >> 7) & 1
rsv = (frame[0] >> 4) & 7
opcode = frame[0] & 0x0F

mask = (frame[1] >> 7) & 1
length = frame[1] & 0x7F

offset = 2

if length == 126:
    length = int.from_bytes(
        frame[offset:offset + 2], "big"
    )
    offset += 2
elif length == 127:
    length = int.from_bytes(
        frame[offset:offset + 8], "big"
    )
    offset += 8

print("FIN:", fin)
print("RSV:", rsv)
print("Opcode:", hex(opcode))
print("MASK:", mask)
print("Payload length:", length)

if mask:
    key = frame[offset:offset + 4]
    offset += 4

    payload = frame[offset:offset + length]

    decoded = bytes(
        b ^ key[i % 4]
        for i, b in enumerate(payload)
    )

    print("Masking key:", key.hex(" "))
    print("Masked payload:", payload.hex(" "))
else:
    decoded = frame[offset:offset + length]

print("Payload:", decoded.decode("utf-8"))
