# KAN-21 Threat Analysis

## Objective

Identify potential cybersecurity threats affecting the simulated electric vehicle cybersecurity architecture and determine the main attack scenarios requiring further risk assessment.

## Assets in Scope

| Asset | Description | Security Concern |
|---|---|---|
| Infotainment ECU | Simulated ECU providing infotainment and diagnostic functionality | Unauthorised diagnostic access |
| Gateway ECU | Simulated gateway connecting vehicle network components | Unauthorised message forwarding |
| TCU | Simulated telematics control unit | Unauthorised communication |
| CAN Bus | Simulated vehicle CAN communication network | Message injection and spoofing |
| Diagnostic Service | Diagnostic interface used to communicate with ECU services | Unauthenticated diagnostic requests |
| Automotive Ethernet | Simulated IP-based vehicle network | Network reconnaissance and unauthorised access |

## Identified Threats

### TH-01: Unauthenticated Diagnostic Access

An attacker sends diagnostic requests to the Infotainment ECU without successfully authenticating.

Affected asset: Infotainment ECU

Potential impact:
- Unauthorised diagnostic access
- Access to security-sensitive functions
- Possible modification of ECU state
- Potential compromise of ECU integrity

### TH-02: CAN Message Injection

An attacker injects crafted CAN messages onto the vehicle CAN network.

Affected assets:
- CAN Bus
- Connected ECUs

Potential impact:
- Manipulation of ECU behaviour
- Unauthorised commands
- Communication disruption

### TH-03: Diagnostic Message Spoofing

An attacker sends spoofed diagnostic messages using an expected diagnostic identifier.

Affected asset: Diagnostic Service

Potential impact:
- Unauthorised diagnostic operations
- ECU state manipulation
- Loss of message authenticity

### TH-04: Gateway Compromise

An attacker compromises the Gateway ECU and uses it to communicate with other vehicle network components.

Affected asset: Gateway ECU

Potential impact:
- Access to additional ECUs
- Network traversal
- Increased attack surface
- Potential compromise of connected systems

### TH-05: Automotive Ethernet Network Access

An attacker gains access to the simulated automotive Ethernet network and performs reconnaissance against exposed ECU services.

Affected asset: Automotive Ethernet

Potential impact:
- Service discovery
- Unauthorised network communication
- Potential exploitation of exposed services

## Primary Threat

The primary threat selected for detailed investigation is:

TH-01: Unauthenticated Diagnostic Access to the Infotainment ECU.

This threat is prioritised because diagnostic services may expose security-sensitive ECU functionality when authentication and authorisation controls are not enforced.

## Attack Path

Attacker
↓
Vehicle communication interface
↓
Diagnostic request
↓
Infotainment ECU
↓
Diagnostic service
↓
Security-sensitive function

## Security Properties at Risk

- Authenticity
- Authorisation
- Integrity
- Confidentiality
- Availability

## Recommended Security Controls

- Require authentication before security-sensitive diagnostic operations.
- Reject unauthenticated diagnostic requests.
- Implement diagnostic session access control.
- Apply authorisation checks to security-sensitive functions.
- Log failed authentication attempts.
- Monitor diagnostic traffic for suspicious activity.
- Apply appropriate gateway filtering and network segmentation.
- Perform security testing after implementation.

## TARA Input

The identified threats will be carried forward to KAN-22 for Threat Analysis and Risk Assessment (TARA).

KAN-22 will assess the potential impact and attack feasibility of the identified threats and determine the appropriate cybersecurity risk treatment.
