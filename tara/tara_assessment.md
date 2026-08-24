# EV-X1 Automotive Cybersecurity TARA Assessment

**Jira Issue:** KAN-22  
**Title:** Perform Threat Analysis and Risk Assessment (TARA)  
**Project:** EV-X1 Automotive Cybersecurity Assessment  
**Status:** Completed

---

## 1. Objective

This Threat Analysis and Risk Assessment (TARA) assesses the cybersecurity
threats identified during KAN-21 and determines the risk associated with
the EV-X1 simulated vehicle architecture.

The assessment focuses on threats affecting the Infotainment ECU, Gateway
ECU, TCU, CAN communication, diagnostic services and automotive Ethernet.

The identified threats are:

- TH-01: Unauthenticated Diagnostic Access
- TH-02: CAN Message Injection
- TH-03: Diagnostic Message Spoofing
- TH-04: Gateway Compromise
- TH-05: Automotive Ethernet Network Access

The highest priority threat selected for detailed assessment is TH-01:
Unauthenticated Diagnostic Access to the Infotainment ECU.

---

# 2. Assets and Security Properties

| Asset | Interface | Security Properties |
|---|---|---|
| Infotainment ECU | CAN / SocketCAN | Authenticity, Integrity, Authorisation, Availability |
| Gateway ECU | CAN / Automotive Ethernet | Integrity, Availability, Authorisation |
| TCU | Automotive Ethernet | Authenticity, Integrity, Confidentiality |
| CAN Bus | SocketCAN / vcan0 | Authenticity, Integrity, Availability |
| Diagnostic Service | CAN ID 0x700 | Authenticity, Authorisation, Integrity |
| Automotive Ethernet | 192.168.100.0/24 | Confidentiality, Integrity, Availability |

---

# 3. Threat Summary

| Threat ID | Threat Scenario | Primary Asset | Initial Risk |
|---|---|---|---|
| TH-01 | Unauthenticated Diagnostic Access | Infotainment ECU | High |
| TH-02 | CAN Message Injection | CAN Bus / ECUs | High |
| TH-03 | Diagnostic Message Spoofing | Diagnostic Service | High |
| TH-04 | Gateway Compromise | Gateway ECU | High |
| TH-05 | Automotive Ethernet Network Access | Automotive Ethernet | Medium |

---

# 4. TH-01: Unauthenticated Diagnostic Access

## Asset

Asset: Infotainment ECU

System: EV-X1 Simulated Vehicle

Interface: CAN / SocketCAN

CAN ID: 0x700

Security-sensitive diagnostic function: Diagnostic Request 02

## Threat Scenario

An unauthenticated entity with access to the vehicle CAN network sends
a security-sensitive diagnostic request to the Infotainment ECU.

Attack request:

CAN ID: 0x700

Payload: 02

## Observed Vulnerability

The simulated ECU accepted the security-sensitive diagnostic request
without requiring authentication.

Observed response:

Request 02: Security-sensitive function

Response: ACCEPTED

WARNING: Unauthenticated security-sensitive request accepted

## Attack Path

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

## Threat Impact

Safety Impact: Medium

Operational Impact: High

Financial Impact: Medium

Privacy Impact: Medium

Vehicle Function Impact: High

## Attack Feasibility

Required access: Access to CAN network

Authentication required: No

Special equipment required: Low

Technical knowledge required: Medium

Attack complexity: Low

Overall attack feasibility: Medium

## Risk Assessment

Overall Risk: High

Rationale:

The diagnostic function is accessible without authentication.
An attacker with access to the CAN network could potentially invoke
security-sensitive functionality without first proving their identity.

---

# 5. TH-02: CAN Message Injection

## Threat Scenario

An attacker with access to the CAN network injects crafted CAN messages
towards connected ECUs.

## Potential Impact

- Unauthorised ECU commands
- Manipulation of ECU behaviour
- Disruption of vehicle communication
- Potential loss of integrity and availability

## Attack Feasibility

Access to the CAN network is required.

Special equipment requirement: Low to Medium

Technical knowledge: Medium

Attack complexity: Low to Medium

## Initial Risk

High

## Recommended Controls

- CAN message validation
- Gateway filtering
- Message integrity protection where applicable
- Detection of abnormal CAN traffic
- Network segmentation

---

# 6. TH-03: Diagnostic Message Spoofing

## Threat Scenario

An attacker sends spoofed diagnostic messages using a valid diagnostic
identifier.

## Potential Impact

- Unauthorised diagnostic operations
- ECU state manipulation
- Loss of diagnostic message authenticity
- Potential access to security-sensitive functions

## Attack Feasibility

Required access: Vehicle diagnostic or CAN network

Technical knowledge: Medium

Attack complexity: Medium

## Initial Risk

High

## Recommended Controls

- Diagnostic authentication
- Request validation
- Authorisation checks
- Diagnostic session control
- Security event logging

---

# 7. TH-04: Gateway Compromise

## Threat Scenario

An attacker compromises the Gateway ECU or exploits its communication
interfaces to gain access to additional vehicle networks.

## Potential Impact

- Network traversal
- Increased attack surface
- Access to multiple ECUs
- Potential manipulation of vehicle communication

## Attack Feasibility

Required access: Gateway communication interface

Technical knowledge: High

Attack complexity: Medium

## Initial Risk

High

## Recommended Controls

- Network segmentation
- Gateway access control
- Message filtering
- Secure configuration
- Security monitoring

---

# 8. TH-05: Automotive Ethernet Network Access

## Threat Scenario

An attacker gains access to the simulated automotive Ethernet network and
performs reconnaissance against exposed ECU services.

The simulated network includes:

192.168.100.0/24

## Potential Impact

- Service discovery
- Identification of exposed services
- Unauthorised network communication
- Potential exploitation of vulnerable services

## Attack Feasibility

Required access: Automotive Ethernet network

Technical knowledge: Medium

Attack complexity: Low to Medium

## Initial Risk

Medium

## Recommended Controls

- Network segmentation
- Service hardening
- Access control
- Firewall rules
- Vulnerability management
- Network monitoring

---

# 9. Primary Cybersecurity Goal

The primary cybersecurity goal for the highest-risk scenario is:

Prevent unauthorised access to security-sensitive diagnostic functions
on the Infotainment ECU.

---

# 10. Cybersecurity Risk Treatment

The risk associated with TH-01 is considered unacceptable.

Risk treatment is required.

The selected treatment is risk reduction through the implementation of
diagnostic authentication and authorisation controls.

The following requirements shall be defined:

- Authentication shall be required before security-sensitive diagnostic access.
- Authorisation shall be verified before executing security-sensitive functions.
- Unauthenticated requests shall be rejected.
- Invalid authentication attempts shall be logged.
- Repeated invalid authentication attempts shall be monitored.

---

# 11. Traceability to Subsequent Jira Issues

| Jira Issue | Activity | TARA Relationship |
|---|---|---|
| KAN-23 | Define Diagnostic Authentication Requirement | Defines the security requirement for TH-01 |
| KAN-24 | Investigate Unauthenticated Diagnostic Access | Investigates and demonstrates the identified vulnerability |
| KAN-25 | Implement Diagnostic Authentication Control | Implements risk treatment |
| KAN-26 | Perform Diagnostic Security Testing | Tests the implemented control |
| KAN-27 | Verify Cybersecurity Remediation | Verifies that the cybersecurity risk has been reduced |

---

# 12. Verification

The implemented security control shall be verified using automated CAN
test cases.

Test cases shall include:

1. Unauthenticated diagnostic request
2. Valid authenticated request
3. Invalid authentication attempt
4. Repeated invalid authentication attempts
5. Unauthorised access to a security-sensitive function

---

# 13. Evidence

Evidence collected:

- candump vcan0 output
- Diagnostic ECU Python output
- Wireshark vcan0 capture
- Automated Python diagnostic security tests
- Nmap assessment of the simulated automotive Ethernet network
- Jira EVCS-1 vulnerability record

---

# 14. Assessment Result

**Primary Threat:** TH-01 Unauthenticated Diagnostic Access

**Risk Level:** High

**Risk Status:** Open

**Risk Treatment:** Required

**Selected Treatment:** Diagnostic authentication and authorisation

**Next Jira Issue:** KAN-23 Define Diagnostic Authentication Requirement
