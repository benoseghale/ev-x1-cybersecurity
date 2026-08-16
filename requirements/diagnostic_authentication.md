# EV-X1 Cybersecurity Requirement

## Requirement ID

CS-REQ-001

## Requirement Title

Authentication and Authorisation of Security-Sensitive Diagnostic Requests

## Source

TARA Assessment:

tara/tara_assessment.md

Related Jira Issue:

EVCS-1

## Cybersecurity Goal

Prevent unauthorised access to security-sensitive diagnostic
functions on the Infotainment ECU.

## Cybersecurity Requirement

The Infotainment ECU shall authenticate and authorise diagnostic
requests before permitting access to security-sensitive diagnostic
functions.

Unauthenticated or unauthorised requests shall be rejected.

Invalid authentication attempts shall be logged for security
monitoring and investigation.

## Rationale

The TARA identified a security weakness in which an unauthenticated
CAN diagnostic request with CAN ID 0x700 and payload 0x02 was accepted
by the simulated Infotainment ECU.

Authentication and authorisation controls are therefore required to
prevent unauthorised access to security-sensitive diagnostic functions.

## Verification Method

The requirement shall be verified through security testing.

The following test cases shall be performed:

1. Send an unauthenticated diagnostic request.
   Expected result: Request rejected.

2. Send a valid authenticated request.
   Expected result: Request accepted.

3. Send an invalid authentication request.
   Expected result: Request rejected and security event logged.

4. Send repeated invalid authentication requests.
   Expected result: Requests rejected and security events logged.

5. Attempt to access the security-sensitive function without
   authorisation.
   Expected result: Access rejected.

## Traceability

Threat:
Unauthorised diagnostic access

TARA:
tara/tara_assessment.md

Jira:
EVCS-1

Requirement:
CS-REQ-001

Implementation:
Diagnostic ECU authentication control

Verification:
Security test cases
