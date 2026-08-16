import can

bus = can.Bus(
    interface="socketcan",
    channel="vcan0"
)

print("Infotainment ECU started")

for message in bus:
    print(
        f"Received CAN ID: {hex(message.arbitration_id)} "
        f"Data: {message.data.hex()}"
    )
