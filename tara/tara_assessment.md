# EV-X1 Automotive Cybersecurity TARA Assessment

## 1. Asset

Asset: Infotainment ECU

System: EV-X1 Simulated Vehicle

Interface: CAN / SocketCAN

CAN ID: 0x700

Security-sensitive diagnostic function: Diagnostic Request 02


## 2. Cybersecurity Property

The diagnostic function should only be accessible to an authenticated
and authorised diagnostic entity.

Security properties:

- Authenticity
- Integrity
- Authorisation
- Availability


## 3. Threat Scenario

An unauthenticated entity with access to the vehicle CAN network sends
a diagnostic request to the Infotainment ECU.

Attack request:

CAN ID: 0x700

Payload: 02


## 4. Observed Vulnerability

The simulated ECU accepted the security-sensitive diagnostic request
without authentication.

Observed response:

Request 02: Security-sensitive function

Response: ACCEPTED

WARNING: Unauthenticated security-sensitive request accepted


## 5. Attack Path

Attacker
    |
    v
Vehicle CAN Network
    |
    v
CAN ID 0x700
    |
    v
Diagnostic Request 02
    |
    v
Infotainment ECU
    |
    v
Security-sensitive function
    |
    v
Unauthorised access


## 6. Threat Impact

Safety Impact: Medium

Operational Impact: High

Financial Impact: Medium

Privacy Impact: Medium

Vehicle Function Impact: High


## 7. Attack Feasibility

Required access: Access to CAN network

Authentication required: No

Special equipment required: Low

Technical knowledge required: Medium

Attack complexity: Low

Overall attack feasibility: Medium


## 8. Risk Assessment

Overall Risk: High

Rationale:

The diagnostic function is accessible without authentication.
An attacker with access to the CAN network could potentially invoke
security-sensitive functionality without first proving their identity.


## 9. Cybersecurity Goal

Prevent unauthorised access to security-sensitive diagnostic
functions on the Infotainment ECU.


## 10. Recommended Security Control

The ECU shall authenticate and authorise diagnostic requests before
allowing access to security-sensitive diagnostic functions.

Unauthenticated requests shall be rejected.

Invalid authentication attempts should be logged for security
monitoring and investigation.


## 11. Verification

The security control shall be verified using automated CAN test cases.

Test cases shall include:

1. Unauthenticated diagnostic request
2. Valid authenticated request
3. Invalid authentication attempt
4. Repeated invalid authentication attempts
5. Unauthorised access to a security-sensitive function


## 12. Evidence

Evidence collected:

- candump vcan0 output
- Diagnostic ECU Python output
- Wireshark vcan0 capture
- Jira EVCS-1 vulnerability record


## 13. Status

TARA Status: Completed

Risk Status: Open

Remediation Status: Required
