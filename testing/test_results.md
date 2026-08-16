# EV-X1 Cybersecurity Remediation Test Results

## Requirement

CS-REQ-001

The Infotainment ECU shall authenticate and authorise diagnostic
requests before permitting access to security-sensitive diagnostic
functions.

## Test Environment

Interface: vcan0

Diagnostic CAN ID: 0x700

Tool: Python CAN / SocketCAN

Monitoring: candump and Wireshark

## Test Cases

### TC01 - Unauthenticated Security-Sensitive Request

Request:

700#02

Expected:

Request rejected.

Actual:

Request rejected - Authentication required.

Result:

PASS


### TC02 - Authentication

Request:

700#03

Expected:

Authentication successful.

Actual:

Authentication successful.

Result:

PASS


### TC03 - Authenticated Security-Sensitive Request

Request:

700#02

Expected:

Request accepted.

Actual:

Request accepted.

Result:

PASS


### TC04 - Unauthenticated Diagnostic Information

ECU restarted before test.

Request:

700#01

Expected:

Request rejected.

Actual:

Request rejected - Authentication required.

Result:

PASS


### TC05 - Unauthenticated Security-Sensitive Request After Restart

ECU restarted before test.

Request:

700#02

Expected:

Request rejected.

Actual:

Request rejected - Authentication required.

Result:

PASS


## Overall Result

PASS

The implemented authentication control successfully prevented
unauthenticated access to the security-sensitive diagnostic function.

The security-sensitive diagnostic function remained available after
successful authentication.

## Evidence

- Terminal 1 candump output
- Terminal 2 Diagnostic ECU output
- Terminal 3 CAN requests
- Wireshark vcan0 capture
