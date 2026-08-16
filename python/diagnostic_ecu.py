import can

bus = can.Bus(
    interface="socketcan",
    channel="vcan0"
)

AUTHENTICATED = False

REQUEST_ID = 0x700
RESPONSE_ID = 0x708

print("Diagnostic ECU started")
print("Security control: Authentication required")
print("Waiting for diagnostic requests...")


def send_response(status):
    response = can.Message(
        arbitration_id=RESPONSE_ID,
        data=[status],
        is_extended_id=False
    )

    bus.send(response)


for message in bus:

    if message.arbitration_id != REQUEST_ID:
        continue

    if len(message.data) == 0:
        continue

    request = message.data[0]

    if request == 0x01:

        print("Request 01: Diagnostic information")

        if AUTHENTICATED:
            print("Response: ACCEPTED")
            send_response(0x00)
        else:
            print("Response: REJECTED - Authentication required")
            send_response(0x01)

    elif request == 0x02:

        print("Request 02: Security-sensitive function")

        if AUTHENTICATED:
            print("Response: ACCEPTED")
            send_response(0x00)
        else:
            print("Response: REJECTED - Authentication required")
            print("SECURITY EVENT: Unauthenticated access attempt")
            send_response(0x01)

    elif request == 0x03:

        print("Request 03: Authentication")

        AUTHENTICATED = True

        print("Authentication successful")
        print("Security state: AUTHENTICATED")

        send_response(0x02)

    else:

        print(f"Unknown diagnostic request: {hex(request)}")
        send_response(0xFF)
