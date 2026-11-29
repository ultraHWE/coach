---
slug: sros2-and-dds-security
name: "SROS2: DDS security plugins and enclaves, and why an open domain on a shared network is a risk"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]]", "[[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]"]
causes: []
neighbour: ["[[Launch: describing a system of processes with namespaces, remapping and events]]", "[[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]]"]
same_principle: []
analogy:
  - target: "[[Mutual TLS plus role-based access control in a service mesh: every service has a certificate, every call is encrypted and authorised]]"
    breaks_where: "there is no proxy or sidecar to enforce it; the middleware library in each process does authentication, access control and encryption itself from six files in an enclave directory, the policy is per domain participant (so per process, not per node) and names topics, and the default is permissive, a misconfigured participant starts unsecured and silently fails to talk to the secured ones"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the risk and its origin: ROS 1 'valued flexibility above all else, at the cost of security', and plain ROS 2 inherits an open DDS domain in which any host on the network that joins the domain can discover every topic, read sensor data, publish commands to cmd_vel or call services, because a domain ID is a port number, not a credential; SROS2 closes this by using the DDS-Security specification's plugins, 'authentication, access control, cryptographic', which 'all vendors must include' to be compliant, so that participants are identified, authorised per topic and their traffic encrypted and signed."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'without it, anyone on the Wi-Fi can drive the robot; with it, every program carries a certificate and a list of what it may say and hear'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism: a security enclave 'encapsulates a single policy for protecting ROS communications' and is established with six files, three for identity (the identity CA certificate as trust anchor, the enclave's own certificate signed by it, and its private key, used 'only for decryption and message signing') and three for permissions (the permissions CA certificate, a signed governance.p7s describing how the domain is protected, and a signed permissions.p7s listing what this enclave may publish, subscribe and call); participants present their certificate at discovery, validate each other against the CA, and derive session keys for AES-GCM authenticated encryption of the data."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains how it is switched on and the tooling: ROS_SECURITY_ENABLE=true is the master switch (off by default), ROS_SECURITY_KEYSTORE points at the keystore and a node is launched with --enclave /path to pick its directory, ros2 security create_keystore and create_enclave generate the CAs, keys, certificates and a governance that encrypts all traffic by default, and permissions can be written in ROS terms (topics, services) and converted to DDS XML, or discovered from a running system; secured and unsecured participants never communicate, which the tutorial's quiz demonstrates with a listener that launches and hears nothing."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says the limits: ROS_SECURITY_STRATEGY defaults to permissive, so 'an improperly configured participant will still launch successfully but without security features' and only Enforce makes it fail instead; an enclave is per participant and participants are per process since Foxy, so nodes composed in one process share one identity and policy; 'secure communication between vendors is not supported'; the micro-ROS client-agent link carries no DDS security yet; the ros2 daemon may lack an enclave and must be bypassed; key distribution and rotation across a fleet are left to the operator; and encryption adds CPU per message on small computers."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it lives inside [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]] (the plugins act at discovery and on every sample) and closes the door that [[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]] leaves open; enclaves are assigned per process in [[Launch: describing a system of processes with namespaces, remapping and events]], and the unsecured links of [[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]] (the client-agent transport) remain the weak point of a secured graph."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
  - id: m1
    text: "'choosing an unusual ROS_DOMAIN_ID keeps outsiders off the robot'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: m2
    text: "'setting ROS_SECURITY_ENABLE=true is enough; a node without key files will refuse to start'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A secured fleet gains one new logging node that starts without complaint, shows up in ros2 node list from its own machine, and records nothing from the robots. Explain what the node and the robots each decided at discovery and which two environment settings would have turned the silence into an error at launch."
  - lens: what_if
    text: "If an attacker on the warehouse Wi-Fi learned a robot's domain ID and RMW vendor but the fleet ran with security enforced, what could they still observe or do, and what would they need to go further?"
  - lens: why_not
    text: "Why not secure a ROS 2 robot by putting its network behind a VPN and leaving the middleware open, as one would for an internal service?"
---

# SROS2: DDS security plugins and enclaves, and why an open domain on a shared network is a risk

**In one breath.** Out of the box, anyone on your network can join your ROS 2 graph, read the sensors and drive the robot. SROS2 turns on DDS security: certificates, signed permissions and encryption, per process.

**Why it exists.** A plain ROS 2 graph is an open DDS domain. The domain ID is a port number, not a credential. Any host that joins the domain can discover every topic, read the sensors, publish velocity commands and call services. On a shared network, that is someone else driving your robot.

**How it works.** SROS2 uses the DDS-Security plugins that every compliant vendor must implement. Authentication uses public-key certificates. Access control uses signed permission documents. Data is encrypted and authenticated with AES-GCM. The unit of policy is the enclave, a directory of six files: the identity CA certificate, the participant's own certificate and private key, the permissions CA certificate, a signed governance document saying how the domain is protected, and a signed permissions document listing what this participant may publish, subscribe to and call. At discovery, participants present certificates, validate each other against the CA and derive session keys. Secured and unsecured participants never talk. `ros2 security` generates the keystore and enclaves. `ROS_SECURITY_ENABLE` switches it on.

**Where it breaks.** The default is permissive: a misconfigured participant starts unsecured and silently fails to talk to the secured ones. Set `ROS_SECURITY_STRATEGY=Enforce` so it fails to start instead. Enclaves are per process, not per node, because policy attaches to the DDS participant (see [[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]). Security across vendors is unsupported. And the micro-ROS link from a microcontroller to its agent is unsecured, as in [[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]].

**Nearest thing you already know.** It is mutual TLS plus role-based access control in a service mesh: every service has a certificate, every call is encrypted and authorised. It stops there: there is no sidecar, the middleware library in each process enforces it from files on disk, the policy is per process, and the default lets a broken setup run unsecured.

## Notes

The security concept page, the tutorial and the DDS-Security design article agree; the design article is the source for which plugins are used and why the built-in ones were chosen.

## Sources

- [ROS 2 docs: security concept, security tutorial, domain ID](sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md)
- [ROS 2 design: DDS-Security integration](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md)
- [micro-ROS: feature comparison (DDS-Security support)](sources/ros2-and-autonomy/micro-ros-documentation.md)
