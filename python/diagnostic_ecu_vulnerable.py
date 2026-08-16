import can

bus = can.Bus(
    interface="socketcan",
    channel="vcan0"
)

print("Diagnostic ECU started")
print("Waiting for diagnostic requests...")

for message in bus:

    if message.arbitration_id != 0x700:
        continue

    request = message.data[0]

    if request == 0x01:
        print("Request 01: Diagnostic information")
        print("Response: ACCEPTED")

    elif request == 0x02:
        print("Request 02: Security-sensitive function")
        print("Response: ACCEPTED")
        print("WARNING: Unauthenticated security-sensitive request accepted")

    elif request == 0x03:
        print("Request 03: Authentication")
        print("Response: ACCEPTED")

    else:
        print(f"Unknown diagnostic request: {hex(request)}")
