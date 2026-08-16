import can

bus = can.Bus(
    interface="socketcan",
    channel="vcan0"
)

AUTHENTICATED = False

print("Diagnostic ECU started")
print("Security control: Authentication required")
print("Waiting for diagnostic requests...")

for message in bus:

    if message.arbitration_id != 0x700:
        continue

    if len(message.data) == 0:
        continue

    request = message.data[0]

    if request == 0x01:
        print("Request 01: Diagnostic information")

        if AUTHENTICATED:
            print("Response: ACCEPTED")
        else:
            print("Response: REJECTED - Authentication required")

    elif request == 0x02:
        print("Request 02: Security-sensitive function")

        if AUTHENTICATED:
            print("Response: ACCEPTED")
        else:
            print("Response: REJECTED - Authentication required")
            print("SECURITY EVENT: Unauthenticated access attempt")

    elif request == 0x03:
        print("Request 03: Authentication")

        AUTHENTICATED = True

        print("Authentication successful")
        print("Security state: AUTHENTICATED")

    else:
        print(f"Unknown diagnostic request: {hex(request)}")
