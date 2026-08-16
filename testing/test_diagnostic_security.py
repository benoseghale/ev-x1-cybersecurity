import can
import time

REQUEST_ID = 0x700
RESPONSE_ID = 0x708

bus = can.Bus(
    interface="socketcan",
    channel="vcan0"
)


def send_request(data):
    message = can.Message(
        arbitration_id=REQUEST_ID,
        data=data,
        is_extended_id=False
    )

    bus.send(message)


def get_response(timeout=2):
    end_time = time.time() + timeout

    while time.time() < end_time:

        message = bus.recv(timeout=0.2)

        if message is None:
            continue

        if message.arbitration_id == RESPONSE_ID:
            return message.data[0]

    return None


def test_unauthenticated_access():

    print("\nTC01 - Unauthenticated security-sensitive request")

    send_request([0x02])

    response = get_response()

    if response == 0x01:
        print("PASS - Request rejected")
        return True

    print("FAIL - Request was not rejected")
    return False


def test_authentication():

    print("\nTC02 - Authentication")

    send_request([0x03])

    response = get_response()

    if response == 0x02:
        print("PASS - Authentication successful")
        return True

    print("FAIL - Authentication failed")
    return False


def test_authenticated_access():

    print("\nTC03 - Authenticated security-sensitive request")

    send_request([0x02])

    response = get_response()

    if response == 0x00:
        print("PASS - Request accepted after authentication")
        return True

    print("FAIL - Authenticated request was rejected")
    return False


def run_tests():

    results = []

    results.append(test_unauthenticated_access())

    time.sleep(1)

    results.append(test_authentication())

    time.sleep(1)

    results.append(test_authenticated_access())

    print("\n==============================")
    print("AUTOMATED SECURITY TEST RESULT")
    print("==============================")

    passed = sum(results)
    total = len(results)

    print(f"Tests passed: {passed}/{total}")

    if passed == total:
        print("OVERALL RESULT: PASS")
    else:
        print("OVERALL RESULT: FAIL")


if __name__ == "__main__":
    try:
        run_tests()
    finally:
        bus.shutdown()
