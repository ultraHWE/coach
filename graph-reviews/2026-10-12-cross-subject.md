---
subject: cross-subject
date: '2026-10-12'
trigger: review-graph
decisions:
- kind: merge
  what: field-containment-principle into loop-area-principle
  decision: approved
  note: drop field-containment-principle; keep loop-area-principle with subjects power-electronics-and-protection, pcb-layout
- kind: move
  what: 'can-fd: trade_off -> protocol'
  decision: approved
  note: CAN FD is a protocol revision (ISO 11898-1:2015) with its own frame fields, CRCs and bit-rate switch; the trade-off
    (data rate against transceiver loop delay and sample-point tolerance) is one criterion inside it, as with can-bus and
    pcie-link-training which are filed as protocol
- kind: move
  what: 'source-synchronous-clocking: principle -> design_pattern'
  decision: approved
  note: '''send the clock with the data'' is a reusable technique applied in DDR strobes, RGMII and SPI, not a law like loop
    area or energy conservation; the law it answers to is the propagation-delay principle proposed in this review; the same_principle
    links that name it as principle stay valid'
- kind: move
  what: 'flyback-and-isolated-supplies: component -> mechanism'
  decision: approved
  note: the file explains how a topology works (a buck-boost with its inductor split into a gapped transformer, energy stored
    then released through the secondary) and why isolation exists; buck-converter and boost-and-buck-boost-converters, its
    siblings, are filed as mechanism
- kind: concept
  what: budget-and-margin-principle
  decision: approved
  note: new principle concept, inbox/cross-subject/budget-and-margin-principle.md (solid); subjects rf-engineering, high-speed-digital-design,
    pcb-layout, power-electronics-and-protection
- kind: concept
  what: negotiate-before-committing
  decision: approved
  note: new principle concept, inbox/cross-subject/negotiate-before-committing.md (solid); subjects internet-transport, embedded-interfaces,
    high-speed-digital-design, memory-technologies
- kind: concept
  what: timeout-as-the-failure-detector
  decision: approved
  note: new principle concept, inbox/cross-subject/timeout-as-the-failure-detector.md (solid); subjects embedded-compute-platforms,
    internet-transport, embedded-interfaces
- kind: concept
  what: error-check-matched-to-the-error-model
  decision: approved
  note: new principle concept, inbox/cross-subject/error-check-matched-to-the-error-model.md (thin); subjects internet-transport,
    embedded-interfaces, memory-technologies, high-speed-digital-design
- kind: concept
  what: propagation-delay-against-the-unit-time
  decision: approved
  note: new principle concept, inbox/cross-subject/propagation-delay-against-the-unit-time.md (solid); subjects embedded-interfaces,
    high-speed-digital-design, internet-transport
- kind: link
  what: xs001 return-current-and-reference-plane same_principle loop-area-principle
  decision: approved
  note: 'same-principle: the high-speed statement (return under the trace above tens of kilohertz) is the loop-area rule applied
    to one trace and its plane'
- kind: link
  what: xs002 loop-area-principle same_principle return-current-and-reference-plane
  decision: approved
  note: 'same-principle: the switching-supply statement of the rule the high-speed subject applies trace by trace; reverse
    of the link above'
- kind: link
  what: xs003 return-path-discontinuities same_principle loop-area-principle
  decision: approved
  note: 'same-principle: a slot, split or layer change enlarges the loop; the failure mode is the principle violated'
- kind: link
  what: xs004 io-entry-point-and-cable-as-antenna same_principle loop-area-principle
  decision: approved
  note: 'same-principle: the common-mode voltage that drives the cable is L di/dt of the ground path between connector and
    circuit: loop inductance'
- kind: link
  what: xs005 termination-as-impedance-matching same_principle maximum-power-transfer
  decision: approved
  note: 'same-principle: the matched terminator of the interfaces subject is the wave face of Jacobi''s condition: no reflected
    wave when Z_L equals Z_0'
- kind: link
  what: xs006 maximum-power-transfer same_principle termination-as-impedance-matching
  decision: approved
  note: 'same-principle: reverse: the RF theorem''s practical face on a cable or bus is the terminator'
- kind: link
  what: xs007 s-parameters-return-loss-and-vswr same_principle reflections-and-termination-schemes
  decision: approved
  note: 'same-principle: S11 and the reflection coefficient (Zt - Z0)/(Zt + Z0) are one formula, measured against frequency
    by the VNA and against time by the TDR'
- kind: link
  what: xs008 matching-networks same_principle termination-as-impedance-matching
  decision: approved
  note: 'same-principle: the matching network makes the antenna look like Z0 to the line for the same reason a terminator
    does: no reflected wave on the line'
- kind: link
  what: xs009 via-design-anti-pads-and-stubs same_principle termination-as-impedance-matching
  decision: approved
  note: 'same-principle: the via is a local departure from Z0 and reflects for the same reason an unterminated end does; the
    stub is a quarter-wave open'
- kind: link
  what: xs010 ddr-fly-by-length-matching-and-odt same_principle termination-as-impedance-matching
  decision: approved
  note: 'same-principle: on-die termination and the Thevenin and AC terminations at the end of the fly-by chain are the principle
    applied inside the package and at the line end'
- kind: link
  what: xs011 rs232-and-rs485 same_principle transmission-line-critical-length
  decision: approved
  note: 'same-principle: the RS-485 stub rule (under a tenth of the driver rise time) is the critical-length rule in cable
    units'
- kind: link
  what: xs012 esd-immunity-iec-61000-4-2 same_principle edge-rate-versus-margin
  decision: approved
  note: 'same-principle: the 0.8 ns rise time puts the strike''s energy near 300 MHz, which is why clamp placement is a high-speed
    layout problem'
- kind: link
  what: xs013 gpio-and-pin-multiplexing same_principle edge-rate-versus-margin
  decision: approved
  note: 'same-principle: drive strength trading edge speed against ringing is the edge-rate-against-margin trade made at the
    pad'
- kind: link
  what: xs014 rs232-and-rs485 same_principle layering-and-abstraction
  decision: approved
  note: 'same-principle: the UART fixes logic and timing and the electrical standard beneath it is swappable: the physical/data-link
    cut inside one device'
- kind: link
  what: xs015 system-on-module same_principle layering-and-abstraction
  decision: approved
  note: 'same-principle: the module hides SoC, DRAM, PMIC and BSP behind a connector contract the carrier designs to: a boundary
    with a small service description'
- kind: link
  what: xs016 pcie-lanes-links-and-layers same_principle end-to-end-vs-hop-by-hop
  decision: approved
  note: 'same-principle: PCIe retries and flow-controls per link, hop by hop, and leaves nothing to the ends; the opposite
    placement from TCP'
- kind: link
  what: xs017 pcie-lanes-links-and-layers same_principle multiplexing-across-layers
  decision: approved
  note: 'same-principle: striping bytes across lanes and de-skewing them is X.200''s splitting and recombining'
- kind: link
  what: xs018 quic same_principle multiplexing-across-layers
  decision: approved
  note: 'same-principle: many ordered streams multiplexed on one connection, with loss recovery able to see the stream boundaries'
- kind: link
  what: xs019 power-over-ethernet same_principle multiplexing-across-layers
  decision: approved
  note: 'same-principle: power at DC and data as a differential signal share one pair because the transformer centre tap separates
    them'
- kind: link
  what: xs020 spi-chip-select-scaling-and-daisy-chaining same_principle multiplexing-across-layers
  decision: approved
  note: 'same-principle: the select wire is the demultiplexing identifier that I2C carries as an address field and TCP as
    a port'
- kind: link
  what: xs021 pdn-hierarchy-bulk-local-and-plane-capacitance same_principle memory-hierarchy
  decision: approved
  note: 'same-principle: tiers ordered by speed and size, each serving the band the next cannot and recharging the one above:
    the memory hierarchy for charge'
- kind: link
  what: xs022 adc-basics same_principle charge-storage-and-leakage
  decision: approved
  note: 'same-principle: the sampling capacitor is charged through the source within a window and then holds its value by
    leakage alone: the same RC settling and decay as a DRAM cell'
- kind: link
  what: xs023 power-performance-trade-off same_principle power-loss-and-energy-conservation
  decision: approved
  note: 'same-principle: every joule the platform does not turn into work is heat the thermal path must carry; the throttling
    ladder is the energy accounting'
- kind: link
  what: xs024 jetson-orin-nx-module same_principle thermal-resistance-and-junction-temperature
  decision: approved
  note: 'same-principle: the 99 C throttle and 105 C shutdown are the junction limit written into firmware'
- kind: link
  what: xs025 tdr-and-oscilloscope-bandwidth same_principle noise-adds-in-quadrature
  decision: approved
  note: 'same-principle: the displayed rise time is the root sum of squares of the signal''s and the scope''s: independent
    terms add in quadrature'
- kind: link
  what: xs026 charger-ic-and-power-path-management same_principle congestion-control-slow-start-aimd
  decision: approved
  note: 'same-principle: VIN-DPM and DPPM back the charge current off when the source sags, as a sender backs off when the
    path shows strain'
- kind: link
  what: xs027 uart same_principle serdes-and-embedded-clock
  decision: approved
  note: 'same-principle: both recover the sampling instant from the data itself: the UART resynchronises on each start edge,
    the CDR tracks every transition'
- kind: link
  what: xs028 serdes-and-embedded-clock same_principle uart
  decision: approved
  note: 'same-principle: reverse: the embedded clock is the asynchronous link''s idea taken to gigabit rates with a transition
    guarantee instead of a start bit'
- kind: link
  what: xs029 usb-signalling-and-speed-tiers same_principle serdes-and-embedded-clock
  decision: approved
  note: 'same-principle: NRZI with bit stuffing guarantees transitions for clock recovery exactly as 8b/10b and scrambling
    do'
- kind: link
  what: xs030 can-bus same_principle serdes-and-embedded-clock
  decision: approved
  note: 'same-principle: stuffing after five equal bits keeps edges for resynchronisation: the same transition-density guarantee
    as a line code'
- kind: link
  what: xs031 link-budget same_principle budget-and-margin-principle
  decision: approved
  note: 'new-principle: the radio form of the budget: gains and losses in dB against sensitivity, with the fade margin as
    the remainder'
- kind: link
  what: xs032 setup-hold-and-flight-time same_principle budget-and-margin-principle
  decision: approved
  note: 'new-principle: the timing form: period minus skew, clock-to-out, flight time, crosstalk and setup is the margin'
- kind: link
  what: xs033 conductor-and-dielectric-loss same_principle budget-and-margin-principle
  decision: approved
  note: 'new-principle: the channel form: total insertion loss at the Nyquist frequency against what the equaliser can recover'
- kind: link
  what: xs034 pdn-hierarchy-bulk-local-and-plane-capacitance same_principle budget-and-margin-principle
  decision: approved
  note: 'new-principle: the power form turned round: a target impedance ceiling V_ripple / I_transient that every tier must
    stay under'
- kind: link
  what: xs035 lna-noise-figure-cascade-and-sensitivity same_principle budget-and-margin-principle
  decision: approved
  note: 'new-principle: sensitivity is a budget of noise figure against kTB; loss before the LNA is the term that costs dB-for-dB'
- kind: link
  what: xs036 skew-and-length-matching same_principle budget-and-margin-principle
  decision: approved
  note: 'new-principle: the matching tolerance is derived by subtracting chip timing, jitter and training resolution from
    the bit time'
- kind: link
  what: xs037 budget-and-margin-principle requires noise-adds-in-quadrature
  decision: approved
  note: 'new-principle: the combining rule for the random terms in any budget: independent contributions add as the root of
    the sum of squares'
- kind: link
  what: xs038 budget-and-margin-principle neighbour link-budget
  decision: approved
  note: 'new-principle: the canonical instance and the one that names the margin'
- kind: link
  what: xs039 budget-and-margin-principle neighbour setup-hold-and-flight-time
  decision: approved
  note: 'new-principle: the timing instance; shows a term (hold) that is independent of rate'
- kind: link
  what: xs040 budget-and-margin-principle neighbour conductor-and-dielectric-loss
  decision: approved
  note: 'new-principle: the loss-budget instance'
- kind: link
  what: xs041 budget-and-margin-principle neighbour pdn-hierarchy-bulk-local-and-plane-capacitance
  decision: approved
  note: 'new-principle: the target-impedance instance'
- kind: link
  what: xs042 budget-and-margin-principle neighbour lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: 'new-principle: the noise-budget instance'
- kind: link
  what: xs043 budget-and-margin-principle neighbour skew-and-length-matching
  decision: approved
  note: 'new-principle: the skew-budget instance'
- kind: link
  what: xs044 budget-and-margin-principle neighbour eye-diagram-bathtub-and-ber
  decision: approved
  note: 'new-principle: the jitter budget closed at a stated BER: where a random term becomes a budget entry'
- kind: link
  what: xs045 tcp-three-way-handshake same_principle negotiate-before-committing
  decision: approved
  note: 'new-principle: SYN carries the sender''s limits, the number must come back before data, the third segment rejects
    stale state'
- kind: link
  what: xs046 ethernet-auto-negotiation same_principle negotiate-before-committing
  decision: approved
  note: 'new-principle: link pulses an old device tolerates carry the ability word; both PHYs apply the same priority table'
- kind: link
  what: xs047 usb-c-cc-pins-and-power-delivery same_principle negotiate-before-committing
  decision: approved
  note: 'new-principle: VBUS stays at 0 V until Rd is seen, 5 V until the PD exchange completes, and only then 9 to 20 V'
- kind: link
  what: xs048 power-over-ethernet same_principle negotiate-before-committing
  decision: approved
  note: 'new-principle: detect the 25 kohm signature, classify, then power: no voltage on an unknown cable'
- kind: link
  what: xs049 pcie-link-training-and-generations same_principle negotiate-before-committing
  decision: approved
  note: 'new-principle: L0 at 2.5 GT/s first, then speed change and equalisation in stages gated by measured BER'
- kind: link
  what: xs050 usb-host-device-and-enumeration same_principle negotiate-before-committing
  decision: approved
  note: 'new-principle: address 0 at 100 mA, read 8 bytes of descriptor before anything can be sized, then SET_ADDRESS and
    configuration'
- kind: link
  what: xs051 ddr-signalling-and-training same_principle negotiate-before-committing
  decision: approved
  note: 'new-principle: write levelling and read training per lane before a byte is trusted: the analogue setting of the link
    is negotiated'
- kind: link
  what: xs052 mss-and-path-mtu same_principle negotiate-before-committing
  decision: approved
  note: 'new-principle: the MSS option is the capability advertised in the SYN; the default of 536 is the rule for a partner
    that sends none'
- kind: link
  what: xs053 negotiate-before-committing requires connection-mode-vs-connectionless
  decision: approved
  note: 'new-principle: the establishment phase of a connection-mode service is where negotiation lives; the principle generalises
    it to power and signalling'
- kind: link
  what: xs054 negotiate-before-committing neighbour tcp-three-way-handshake
  decision: approved
  note: 'new-principle: the transport instance'
- kind: link
  what: xs055 negotiate-before-committing neighbour ethernet-auto-negotiation
  decision: approved
  note: 'new-principle: the PHY instance'
- kind: link
  what: xs056 negotiate-before-committing neighbour usb-c-cc-pins-and-power-delivery
  decision: approved
  note: 'new-principle: the connector-power instance'
- kind: link
  what: xs057 negotiate-before-committing neighbour power-over-ethernet
  decision: approved
  note: 'new-principle: the line-power instance'
- kind: link
  what: xs058 negotiate-before-committing neighbour pcie-link-training-and-generations
  decision: approved
  note: 'new-principle: the staged-commit instance'
- kind: link
  what: xs059 negotiate-before-committing neighbour usb-host-device-and-enumeration
  decision: approved
  note: 'new-principle: the discovery-from-descriptors instance'
- kind: link
  what: xs060 negotiate-before-committing neighbour ddr-signalling-and-training
  decision: approved
  note: 'new-principle: the memory-training instance'
- kind: link
  what: xs061 negotiate-before-committing neighbour mss-and-path-mtu
  decision: approved
  note: 'new-principle: the advertised-capability instance'
- kind: link
  what: xs062 watchdog-timer same_principle timeout-as-the-failure-detector
  decision: approved
  note: 'new-principle: a counter the program cannot stop, restarted by a kick, resets the chip when the kick is late'
- kind: link
  what: xs063 retransmission-timeout same_principle timeout-as-the-failure-detector
  decision: approved
  note: 'new-principle: a timer in the sender, restarted by acknowledgements, retransmits and doubles at expiry; interval
    estimated from samples'
- kind: link
  what: xs064 i2c-stuck-bus same_principle timeout-as-the-failure-detector
  decision: approved
  note: 'new-principle: silence on SDA after a controller reset is detected by the controller''s own timeout and repaired
    by the nine-clock bus clear'
- kind: link
  what: xs065 usb-signalling-and-speed-tiers same_principle timeout-as-the-failure-detector
  decision: approved
  note: 'new-principle: suspend after 3 ms of bus silence; start-of-frame packets are the evidence that keeps a device awake'
- kind: link
  what: xs066 tcp-connection-teardown same_principle timeout-as-the-failure-detector
  decision: approved
  note: 'new-principle: TIME-WAIT holds a closed connection for two segment lifetimes so that stale evidence cannot be mistaken
    for new'
- kind: link
  what: xs067 watchdog-timer same_principle retransmission-timeout
  decision: approved
  note: 'new-principle: the hardware and the network form of the same detector: expected evidence late, act, and choose the
    interval against false alarms'
- kind: link
  what: xs068 retransmission-timeout same_principle watchdog-timer
  decision: approved
  note: 'new-principle: reverse: both back off after repeated expiry and both are defeated by evidence that proves too little'
- kind: link
  what: xs069 timeout-as-the-failure-detector requires timers-and-pwm
  decision: approved
  note: 'new-principle: a free-running counter that compares itself with a register is the detector''s hardware'
- kind: link
  what: xs070 timeout-as-the-failure-detector neighbour watchdog-timer
  decision: approved
  note: 'new-principle: the microcontroller instance'
- kind: link
  what: xs071 timeout-as-the-failure-detector neighbour retransmission-timeout
  decision: approved
  note: 'new-principle: the transport instance, with the adaptive interval'
- kind: link
  what: xs072 timeout-as-the-failure-detector neighbour i2c-stuck-bus
  decision: approved
  note: 'new-principle: the bus-recovery instance'
- kind: link
  what: xs073 timeout-as-the-failure-detector neighbour usb-signalling-and-speed-tiers
  decision: approved
  note: 'new-principle: the suspend-on-silence instance'
- kind: link
  what: xs074 timeout-as-the-failure-detector neighbour tcp-connection-teardown
  decision: approved
  note: 'new-principle: the stale-evidence instance (TIME-WAIT)'
- kind: link
  what: xs075 transport-checksum same_principle error-check-matched-to-the-error-model
  decision: approved
  note: 'new-principle: a ones''-complement sum with a pseudo-header: cheap, catches misdelivery, only a statistical guarantee'
- kind: link
  what: xs076 can-error-confinement same_principle error-check-matched-to-the-error-model
  decision: approved
  note: 'new-principle: five overlapping checks (bit monitor, stuffing, CRC, form, ACK) each built for one way a bit goes
    wrong on a wire'
- kind: link
  what: xs077 soft-errors-and-ecc same_principle error-check-matched-to-the-error-model
  decision: approved
  note: 'new-principle: SECDED corrects in place because a soft error flips one bit and there is no sender to ask'
- kind: link
  what: xs078 pcie-lanes-links-and-layers same_principle error-check-matched-to-the-error-model
  decision: approved
  note: 'new-principle: a 32-bit LCRC and sequence number on every packet, with replay per link, so corruption never reaches
    the transaction layer'
- kind: link
  what: xs079 uart same_principle error-check-matched-to-the-error-model
  decision: approved
  note: 'new-principle: the single parity bit catches only an odd number of flips: the weakest check and what it buys'
- kind: link
  what: xs080 can-fd same_principle error-check-matched-to-the-error-model
  decision: approved
  note: 'new-principle: the CRC lengthened to 17 or 21 bits and made to include stuff bits when the frame grew: the check
    follows the error model'
- kind: link
  what: xs081 soft-errors-and-ecc same_principle transport-checksum
  decision: approved
  note: 'new-principle: the stored-data and the in-flight forms of the same question: how strong a code for the errors this
    medium actually makes, and correct or retransmit'
- kind: link
  what: xs082 can-fd same_principle setup-hold-and-flight-time
  decision: approved
  note: 'new-principle: both escape the bound that propagation delay sits inside the bit time: CAN FD by switching rate once
    one node owns the bus, the bus designer by removing flight time from the budget'
- kind: link
  what: xs083 error-check-matched-to-the-error-model requires end-to-end-vs-hop-by-hop
  decision: approved
  note: 'new-principle: where the check sits (per link, in memory, end to end) is this question; the principle depends on
    it'
- kind: link
  what: xs084 error-check-matched-to-the-error-model neighbour transport-checksum
  decision: approved
  note: 'new-principle: the end-to-end checksum instance'
- kind: link
  what: xs085 error-check-matched-to-the-error-model neighbour can-error-confinement
  decision: approved
  note: 'new-principle: the serial-bus instance'
- kind: link
  what: xs086 error-check-matched-to-the-error-model neighbour soft-errors-and-ecc
  decision: approved
  note: 'new-principle: the correct-in-place instance'
- kind: link
  what: xs087 error-check-matched-to-the-error-model neighbour pcie-lanes-links-and-layers
  decision: approved
  note: 'new-principle: the per-hop CRC and replay instance'
- kind: link
  what: xs088 error-check-matched-to-the-error-model neighbour uart
  decision: approved
  note: 'new-principle: the parity instance'
- kind: link
  what: xs089 error-check-matched-to-the-error-model neighbour can-fd
  decision: approved
  note: 'new-principle: the instance where the check had to follow a changed frame'
- kind: link
  what: xs090 bus-arbitration-as-distributed-priority same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'new-principle: every node must see every other''s bit within one bit time, so propagation delay bounds the rate times
    the length'
- kind: link
  what: xs091 can-fd same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'new-principle: the escape: switch to the fast rate only after arbitration, when bus-wide agreement is no longer needed'
- kind: link
  what: xs092 setup-hold-and-flight-time same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'new-principle: flight time sits inside the clock period, so a common-clock bus''s rate falls with length'
- kind: link
  what: xs093 source-synchronous-clocking same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'new-principle: the escape for the bus: send the clock with the data so the flight time drops out of the budget'
- kind: link
  what: xs094 transmission-line-critical-length same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'new-principle: a trace is a transmission line once the edge is shorter than a fraction of its propagation delay'
- kind: link
  what: xs095 sliding-window-flow-control same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'new-principle: the network form: stop-and-wait delivers one frame per round trip, so the window must cover the bandwidth-delay
    product'
- kind: link
  what: xs096 propagation-delay-against-the-unit-time requires physical-layer
  decision: approved
  note: 'new-principle: the medium''s delay is a physical-layer fact every higher design has to live with'
- kind: link
  what: xs097 propagation-delay-against-the-unit-time neighbour bus-arbitration-as-distributed-priority
  decision: approved
  note: 'new-principle: the shared-bus instance'
- kind: link
  what: xs098 propagation-delay-against-the-unit-time neighbour can-fd
  decision: approved
  note: 'new-principle: the rate-switch escape'
- kind: link
  what: xs099 propagation-delay-against-the-unit-time neighbour setup-hold-and-flight-time
  decision: approved
  note: 'new-principle: the timing-budget instance'
- kind: link
  what: xs100 propagation-delay-against-the-unit-time neighbour source-synchronous-clocking
  decision: approved
  note: 'new-principle: the forwarded-clock escape'
- kind: link
  what: xs101 propagation-delay-against-the-unit-time neighbour transmission-line-critical-length
  decision: approved
  note: 'new-principle: the board instance'
- kind: link
  what: xs102 propagation-delay-against-the-unit-time neighbour sliding-window-flow-control
  decision: approved
  note: 'new-principle: the pipelining escape and the bandwidth-delay product'
- kind: link
  what: xs103 protocol-data-unit neighbour mss-and-path-mtu
  decision: approved
  note: 'reverse: segmenting an SDU to fit a maximum PDU size is the transport''s instance of the PDU-size function'
- kind: link
  what: xs104 data-link-layer neighbour transport-checksum
  decision: approved
  note: 'reverse: the link CRC is the per-hop check that the end-to-end transport checksum complements'
- kind: link
  what: xs105 dram-refresh neighbour head-of-line-blocking
  decision: approved
  note: 'reverse: a request to a refreshing bank waits up to tRFC behind an unrelated operation: the memory''s head-of-line
    stall'
- kind: link
  what: xs106 mac-and-llc-sublayers neighbour serial-link-clocking-and-framing
  decision: approved
  note: 'reverse: medium access on a shared wire is what the embedded buses do by arbitration; the framing question is the
    same'
- kind: link
  what: xs107 sliding-window-flow-control neighbour i2c-clock-stretching-and-arbitration
  decision: approved
  note: 'reverse: clock stretching is a zero-window advertisement with no extra wire'
- kind: link
  what: xs108 sliding-window-flow-control neighbour usb-host-device-and-enumeration
  decision: approved
  note: 'reverse: NAK is the bus''s flow control: the receiver says it has no room and the host retries'
- kind: link
  what: xs109 sliding-window-flow-control neighbour pcie-lanes-links-and-layers
  decision: approved
  note: 'reverse: credit-based flow control per link: the receiver advertises buffer space and the sender stops when credits
    run out'
- kind: link
  what: xs110 end-to-end-vs-hop-by-hop neighbour sequence-numbers-and-acknowledgements
  decision: approved
  note: 'reverse: end-to-end acknowledgement is the transport''s instance of the principle'
- kind: link
  what: xs111 end-to-end-vs-hop-by-hop neighbour can-error-confinement
  decision: approved
  note: 'reverse: CAN''s per-frame rejection by every node is the hop-by-hop instance on a bus'
- kind: link
  what: xs112 service-access-point neighbour socket-interface
  decision: approved
  note: 'reverse: the socket is the SAP the Internet stack actually exposes'
- kind: link
  what: xs113 service-access-point neighbour ports-and-demultiplexing
  decision: approved
  note: 'reverse: a port is a transport SAP address'
- kind: link
  what: xs114 multiplexing-across-layers neighbour ports-and-demultiplexing
  decision: approved
  note: 'reverse: demultiplexing by port is the transport instance of the layer function'
- kind: link
  what: xs115 multiplexing-across-layers neighbour duplexers-and-rf-switches
  decision: approved
  note: 'reverse: two directions on one antenna by frequency or time: multiplexing at the physical layer'
- kind: link
  what: xs116 loop-area-principle neighbour ground-plane-stitching-and-layer-changes
  decision: approved
  note: 'reverse: the solid plane and the stitching via are the rule applied at every layer change'
- kind: link
  what: xs117 loop-area-principle neighbour mixed-signal-grounding
  decision: approved
  note: 'reverse: one plane partitioned by placement is the rule applied to a converter''s return currents'
- kind: link
  what: xs118 loop-area-principle neighbour placement-by-function
  decision: approved
  note: 'reverse: placement fixes the loop areas before any trace exists'
- kind: link
  what: xs119 charge-storage-and-leakage neighbour fuel-gauging
  decision: approved
  note: 'reverse: the battery as a leaky store whose state must be estimated, not read'
- kind: link
  what: xs120 charge-storage-and-leakage neighbour li-ion-cc-cv-charging
  decision: approved
  note: 'reverse: the battery''s charge ceiling and self-discharge are the same leaky-store physics at cell scale'
- kind: link
  what: xs121 maximum-power-transfer neighbour reflections-and-termination-schemes
  decision: approved
  note: 'reverse: the digital board''s termination schemes are the theorem''s wave face applied to edges'
- kind: link
  what: xs122 noise-adds-in-quadrature neighbour jitter-random-and-deterministic
  decision: approved
  note: 'reverse: random jitter sigma combines in quadrature; the rule behind the jitter decomposition'
- kind: link
  what: xs123 termination-as-impedance-matching neighbour transmission-line-critical-length
  decision: approved
  note: 'reverse: the high-speed subject''s rule for when a line is long enough to need the terminator'
- kind: link
  what: xs124 differential-signalling neighbour crosstalk-and-guard-traces
  decision: approved
  note: 'reverse: common-mode rejection is why a differential victim survives coupled noise'
- kind: link
  what: xs125 spi-clock-polarity-and-phase neighbour setup-hold-and-flight-time
  decision: approved
  note: 'reverse: which edge launches and which samples is a setup-and-hold decision'
- kind: link
  what: xs126 ddr-signalling-and-training neighbour skew-and-length-matching
  decision: approved
  note: 'reverse: the board''s matching tolerance is what training does not have to absorb'
- kind: link
  what: xs127 usb-signalling-and-speed-tiers neighbour differential-pair-coupling-and-intra-pair-skew
  decision: approved
  note: 'reverse: the 90 ohm pair and its intra-pair skew limit are the board-level form of the USB signalling rules'
- kind: link
  what: xs128 sdram-command-protocol-and-timing neighbour ddr-fly-by-length-matching-and-odt
  decision: approved
  note: 'reverse: the board design that must leave room for these timing parameters'
- kind: link
  what: xs129 ethernet-magnetics-and-isolation neighbour grounding-and-shielding
  decision: approved
  note: 'reverse: the shielded jack and the cable-side termination network are grounding at a port'
- kind: link
  what: xs130 surge-immunity-iec-61000-4-5 neighbour rs232-and-rs485
  decision: approved
  note: 'reverse: the long RS-485 line is the classic 42 ohm signal-port surge case'
- kind: link
  what: xs131 power-over-ethernet neighbour copper-current-capacity-ipc-2152
  decision: approved
  note: 'reverse: PoE current through pins and traces is sized by the same temperature-rise charts'
- kind: link
  what: xs132 common-mode-and-differential-mode-noise neighbour decoupling-capacitor-impedance-and-connection-inductance
  decision: approved
  note: 'reverse: the filter capacitor stops working at high frequency for the same connection-inductance reason'
- kind: link
  what: xs133 characteristic-impedance-and-stackup neighbour dfm-rules-tolerances-and-fab-documentation
  decision: approved
  note: 'reverse: the fab''s impedance table and its plus or minus 10 percent are where the geometry is actually held'
- kind: link
  what: xs134 grounding-and-shielding neighbour emc-driven-layout-edges-and-20h
  decision: approved
  note: 'reverse: the board-level rules that stop where the enclosure rules begin'
- kind: link
  what: xs135 conducted-vs-radiated-testing neighbour emc-driven-layout-edges-and-20h
  decision: approved
  note: 'reverse: the layout whose result the radiated test measures'
- kind: link
  what: xs136 grounding-and-shielding neighbour ground-plane-stitching-and-layer-changes
  decision: approved
  note: 'reverse: the board-level form of the same rule: every return a short path home'
- kind: link
  what: xs137 adc-basics neighbour guard-rings-and-leakage
  decision: approved
  note: 'reverse: the guarded high-impedance node usually feeds the converter'
- kind: link
  what: xs138 conducted-and-radiated-emissions-limits neighbour io-entry-point-and-cable-as-antenna
  decision: approved
  note: 'reverse: the cable is what makes a board fail these limits'
- kind: link
  what: xs139 ethernet-magnetics-and-isolation neighbour io-entry-point-and-cable-as-antenna
  decision: approved
  note: 'reverse: the Ethernet jack is the entry-point problem solved with magnetics and a choke'
- kind: link
  what: xs140 conductor-and-dielectric-loss neighbour laminate-core-prepreg-and-dielectric
  decision: approved
  note: 'reverse: the laminate whose loss tangent and weave set the dielectric loss'
- kind: link
  what: xs141 buck-converter neighbour pdn-hierarchy-bulk-local-and-plane-capacitance
  decision: approved
  note: 'reverse: the regulator and its output filter are the lowest tier of the network it feeds'
- kind: link
  what: xs142 feedback-control-stability neighbour pdn-hierarchy-bulk-local-and-plane-capacitance
  decision: approved
  note: 'reverse: the bulk capacitance on the rail is inside the regulator''s loop'
- kind: link
  what: xs143 reflections-and-termination-schemes neighbour via-design-anti-pads-and-stubs
  decision: approved
  note: 'reverse: the via''s reflection is one more term in the reflection budget'
- kind: link
  what: xs144 tdr-and-oscilloscope-bandwidth neighbour via-design-anti-pads-and-stubs
  decision: approved
  note: 'reverse: how each via''s discontinuity is seen along the trace'
- kind: link
  what: xs145 transport-layer neighbour ports-and-demultiplexing
  decision: approved
  note: 'reverse: the Internet''s transport addresses: several per network address'
- kind: link
  what: xs146 encapsulation neighbour transport-segment-and-datagram
  decision: approved
  note: 'reverse: the segment is the worked example of a PDU becoming the next layer''s SDU'
- kind: link
  what: xs147 memory-hierarchy neighbour dma
  decision: approved
  note: 'reverse: the mover between peripheral and memory; coherency with the caches is the hierarchy showing through'
- kind: link
  what: xs148 memory-hierarchy neighbour mpu-vs-mcu
  decision: approved
  note: 'reverse: the line between the classes is drawn by where program and data memory sit in the hierarchy'
- kind: link
  what: xs149 return-current-and-reference-plane neighbour pcb-stack-up-selection
  decision: approved
  note: 'reverse: which plane each signal sees is the stack-up decision the principle demands'
- kind: link
  what: xs150 characteristic-impedance-and-stackup neighbour routing-rules-and-their-reasons
  decision: approved
  note: 'reverse: the width and spacing rules that hold the impedance on a real board'
- kind: link
  what: xs151 characteristic-impedance-and-stackup neighbour via-design-anti-pads-and-stubs
  decision: approved
  note: 'reverse: the via as the local departure from the trace impedance'
- kind: link
  what: xs152 layering-and-abstraction neighbour layering-principles
  decision: approved
  note: 'orphan-fix: the criteria for where to cut a stack; the orphan''s only parent'
- kind: link
  what: xs153 osi-as-reference-not-implementation neighbour layering-principles
  decision: approved
  note: 'orphan-fix: X.200''s own admission that no layering can be proved best is why the model is a reference'
- kind: link
  what: xs154 hardware-abstraction-layers neighbour layering-principles
  decision: approved
  note: 'orphan-fix: the same criteria decide where the embedded stack is cut (boot, OS, application) and when it collapses
    to one layer'
- kind: link
  what: xs155 layering-principles neighbour hardware-abstraction-layers
  decision: approved
  note: 'orphan-fix: reverse: the embedded stack as a worked case of the cutting criteria'
- kind: link
  what: xs156 application-layer neighbour socket-interface
  decision: approved
  note: 'orphan-fix: the Internet''s application layer reaches the transport through the socket, in place of the OSI presentation
    and session services'
- kind: link
  what: xs157 dipole-and-monopole neighbour io-entry-point-and-cable-as-antenna
  decision: approved
  note: 'orphan-fix: the cable that leaves a board is a quarter- or half-wave element over most of the emissions band'
- kind: link
  what: xs158 io-entry-point-and-cable-as-antenna neighbour dipole-and-monopole
  decision: approved
  note: 'orphan-fix: reverse: the antenna theory that says why 25 cm of cable radiates at 300 MHz'
- kind: link
  what: xs159 dram-sense-amplifier-and-destructive-read neighbour adc-basics
  decision: approved
  note: 'orphan-fix: charge sharing onto a capacitor and then resolving a few tens of millivolts: the ADC''s sampling capacitor
    does the same'
- kind: link
  what: xs160 adc-basics neighbour dram-sense-amplifier-and-destructive-read
  decision: approved
  note: 'orphan-fix: reverse: the DRAM read as the extreme case of a weak sampled charge'
- kind: link
  what: xs161 eft-burst-iec-61000-4-4 neighbour io-entry-point-and-cable-as-antenna
  decision: approved
  note: 'orphan-fix: the capacitive coupling clamp injects the bursts onto cables; the entry point is where they are filtered'
- kind: link
  what: xs162 io-entry-point-and-cable-as-antenna neighbour eft-burst-iec-61000-4-4
  decision: approved
  note: 'orphan-fix: reverse: the fast common-mode threat that the entry-point filter exists for'
- kind: link
  what: xs163 i2c-stuck-bus neighbour watchdog-timer
  decision: approved
  note: 'orphan-fix: a watchdog reset of the controller mid-byte is the classic cause; the bus-clear routine belongs in the
    startup code the reset runs'
- kind: link
  what: xs164 watchdog-timer neighbour i2c-stuck-bus
  decision: approved
  note: 'orphan-fix: reverse: what the reset leaves behind on the bus'
- kind: link
  what: xs165 i3c-over-i2c neighbour interrupts-and-nvic
  decision: approved
  note: 'orphan-fix: the in-band interrupt replaces the per-device interrupt wire the NVIC would otherwise need a pin for'
- kind: link
  what: xs166 loss-as-congestion-signal neighbour can-error-confinement
  decision: rejected
  note: 'left out: the reviewer itself called it decoration'
- kind: link
  what: xs167 osi-as-reference-not-implementation neighbour hardware-abstraction-layers
  decision: approved
  note: 'orphan-fix: on a microcontroller the stack collapses to one layer: the embedded form of reference-not-implementation'
- kind: link
  what: xs168 hardware-abstraction-layers neighbour osi-as-reference-not-implementation
  decision: approved
  note: 'orphan-fix: reverse: the networking statement of why a layered reference is not a build plan'
- kind: link
  what: xs169 power-domains-and-sleep-modes neighbour dram-refresh
  decision: approved
  note: 'orphan-fix: self-refresh is what lets memory contents survive a sleep mode that stops the clock'
- kind: link
  what: xs170 dram-refresh neighbour power-domains-and-sleep-modes
  decision: approved
  note: 'orphan-fix: reverse: the sleep modes that decide whether the device must refresh itself'
- kind: link
  what: xs171 power-domains-and-sleep-modes neighbour sram-static-noise-margin
  decision: approved
  note: 'orphan-fix: retention in a lowered-supply sleep state is bounded by the weakest cell''s noise margin'
- kind: link
  what: xs172 sram-static-noise-margin neighbour power-domains-and-sleep-modes
  decision: approved
  note: 'orphan-fix: reverse: the retention voltage a sleep mode may drop to'
- kind: link
  what: xs173 spi-chip-select-scaling-and-daisy-chaining neighbour gpio-and-pin-multiplexing
  decision: approved
  note: 'orphan-fix: N selects cost N pins; the pin budget the trade is made against'
- kind: link
  what: xs174 timers-and-pwm neighbour buck-converter
  decision: approved
  note: 'orphan-fix: the buck is a PWM output plus the inductor and capacitor the timer concept says are needed before the
    average exists'
- kind: link
  what: xs175 buck-converter neighbour timers-and-pwm
  decision: approved
  note: 'orphan-fix: reverse: where the duty cycle comes from in a digitally controlled supply'
- kind: link
  what: xs176 cell-protection-and-balancing neighbour watchdog-timer
  decision: rejected
  note: 'left out: the reviewer itself called it decoration'
- kind: link
  what: xs177 watchdog-timer neighbour cell-protection-and-balancing
  decision: rejected
  note: 'left out: the reviewer itself called it decoration'
- kind: link
  what: xs178 mcu-clocks-and-pll neighbour serdes-and-embedded-clock
  decision: approved
  note: 'orphan-fix: clock-data recovery is a PLL steered by the data''s transitions instead of a crystal'
- kind: link
  what: xs179 serdes-and-embedded-clock neighbour mcu-clocks-and-pll
  decision: approved
  note: 'orphan-fix: reverse: the PLL that multiplies a reference is the CDR''s building block'
- kind: link
  what: xs180 pcie-ac-coupling-and-reference-clock neighbour mcu-clocks-and-pll
  decision: approved
  note: 'orphan-fix: the 100 MHz reference, its ppm budget and spread spectrum are clock-tree decisions'
- kind: link
  what: xs181 mcu-clocks-and-pll neighbour pcie-ac-coupling-and-reference-clock
  decision: approved
  note: 'orphan-fix: reverse: the reference clock a PLL-based link needs from the platform'
- kind: link
  what: xs182 jitter-random-and-deterministic neighbour mcu-clocks-and-pll
  decision: approved
  note: 'orphan-fix: periodic jitter is a supply coupling into the PLL; the clock tree is where it is born'
- kind: link
  what: xs183 i2c-bus-capacitance-speed-limit neighbour gpio-and-pin-multiplexing
  decision: approved
  note: 'orphan-fix: an open-drain pad''s rise time from the pull-up and the wire capacitance is the same RC ramp'
- kind: link
  what: xs184 gpio-and-pin-multiplexing neighbour i2c-bus-capacitance-speed-limit
  decision: approved
  note: 'orphan-fix: reverse: the bus that turns the pad''s RC ramp into a speed grade'
- kind: link
  what: xs185 characteristic-impedance-and-stackup neighbour termination-as-impedance-matching
  decision: approved
  note: 'orphan-fix: the Z0 the terminator must equal, and what sets it'
- kind: link
  what: xs186 termination-as-impedance-matching neighbour characteristic-impedance-and-stackup
  decision: approved
  note: 'orphan-fix: reverse: the interfaces subject''s black-box rule and the board''s definition of the number'
- kind: orphan
  what: layering-principles
  decision: approved
  note: no incoming link; xs links from layering-and-abstraction, osi-as-reference-not-implementation and hardware-abstraction-layers
    proposed
- kind: orphan
  what: application-layer (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs156'
- kind: orphan
  what: boost-and-buck-boost-converters (no cross-subject link)
  decision: approved
  note: none justified; its cross-subject neighbours (automotive transients, USB-C power) are already reached through its
    siblings
- kind: orphan
  what: can-fd (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs082'
- kind: orphan
  what: cell-protection-and-balancing (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs176, xs177'
- kind: orphan
  what: dipole-and-monopole (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs157, xs158'
- kind: orphan
  what: dram-1t1c-cell (no cross-subject link)
  decision: approved
  note: none justified; the cell's cross-subject reach runs through charge-storage-and-leakage and the sense amplifier
- kind: orphan
  what: dram-row-and-column-addressing (no cross-subject link)
  decision: approved
  note: none justified; the open-row locality bet is a within-subject link to memory-hierarchy, which exists
- kind: orphan
  what: dram-sense-amplifier-and-destructive-read (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs159, xs160'
- kind: orphan
  what: eft-burst-iec-61000-4-4 (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs161, xs162'
- kind: orphan
  what: end-systems-and-relay-systems (no cross-subject link)
  decision: approved
  note: none justified; an OSI-internal distinction
- kind: orphan
  what: i2c-stuck-bus (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs163, xs164'
- kind: orphan
  what: i3c-over-i2c (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs165'
- kind: orphan
  what: image-rejection-and-selectivity (no cross-subject link)
  decision: approved
  note: none justified; a receiver-internal mechanism
- kind: orphan
  what: loss-as-congestion-signal (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs166'
- kind: orphan
  what: matching-networks (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs008'
- kind: orphan
  what: mixers-and-frequency-conversion (no cross-subject link)
  decision: approved
  note: none justified; reached from other subjects through the spectrum analyser and harmonics
- kind: orphan
  what: osi-as-reference-not-implementation (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs167, xs168'
- kind: orphan
  what: osi-reference-model (no cross-subject link)
  decision: approved
  note: none justified; the model itself is reached through layering-and-abstraction
- kind: orphan
  what: peer-entities (no cross-subject link)
  decision: approved
  note: none justified; an OSI-internal mechanism
- kind: orphan
  what: power-domains-and-sleep-modes (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs169, xs170, xs171, xs172'
- kind: orphan
  what: presentation-layer (no cross-subject link)
  decision: approved
  note: none justified; the Internet suite has no counterpart and no hardware subject touches transfer syntax
- kind: orphan
  what: reverse-polarity-protection (no cross-subject link)
  decision: approved
  note: none justified; its cross-subject reach is through input-protection-front-end
- kind: orphan
  what: row-hammer (no cross-subject link)
  decision: approved
  note: none justified; a memory-internal failure mode
- kind: orphan
  what: smith-chart (no cross-subject link)
  decision: approved
  note: none justified; a tool of one subject, reached from high-speed design through S-parameters and the VNA
- kind: orphan
  what: spi-chip-select-scaling-and-daisy-chaining (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs020, xs173'
- kind: orphan
  what: sram-static-noise-margin (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs171, xs172'
- kind: orphan
  what: timers-and-pwm (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs174, xs175'
- kind: orphan
  what: watchdog-timer (no cross-subject link)
  decision: approved
  note: 'cross-subject link proposed: xs067, xs068, xs163, xs164, xs176, xs177'
added:
- budget-and-margin-principle
- error-check-matched-to-the-error-model
- negotiate-before-committing
- propagation-delay-against-the-unit-time
- timeout-as-the-failure-detector
merged:
- field-containment-principle -> loop-area-principle
relinked:
- l1447
- l1448
- l1449
- l1450
- l1451
- l1452
- l1453
- l1454
- l1455
- l1456
- l1274
- l1275
- l1276
- l1277
- l1278
- l1279
- l1280
- l1281
- l1282
- l1283
- l1284
- l1285
- l1286
- l1287
- l1288
- l1289
- l1290
- l1291
- l1292
- l1293
- l1294
- l1295
- l1296
- l1297
- l1298
- l1299
- l1300
- l1301
- l1302
- l1303
- l1304
- l1305
- l1306
- l1307
- l1308
- l1309
- l1310
- l1311
- l1312
- l1313
- l1314
- l1315
- l1316
- l1317
- l1318
- l1319
- l1320
- l1321
- l1322
- l1323
- l1324
- l1325
- l1326
- l1327
- l1328
- l1329
- l1330
- l1331
- l1332
- l1333
- l1334
- l1335
- l1336
- l1337
- l1338
- l1339
- l1340
- l1341
- l1342
- l1343
- l1344
- l1345
- l1346
- l1347
- l1348
- l1349
- l1350
- l1351
- l1352
- l1353
- l1354
- l1355
- l1356
- l1357
- l1358
- l1359
- l1360
- l1361
- l1362
- l1363
- l1364
- l1365
- l1366
- l1367
- l1368
- l1369
- l1370
- l1371
- l1372
- l1373
- l1374
- l1375
- l1376
- l1377
- l1378
- l1379
- l1380
- l1381
- l1382
- l1383
- l1384
- l1385
- l1386
- l1387
- l1388
- l1389
- l1390
- l1391
- l1392
- l1393
- l1394
- l1395
- l1396
- l1397
- l1398
- l1399
- l1400
- l1401
- l1402
- l1403
- l1404
- l1405
- l1406
- l1407
- l1408
- l1409
- l1410
- l1411
- l1412
- l1413
- l1414
- l1415
- l1416
- l1417
- l1418
- l1419
- l1420
- l1421
- l1422
- l1423
- l1424
- l1425
- l1426
- l1427
- l1428
- l1429
- l1430
- l1431
- l1432
- l1433
- l1434
- l1435
- l1436
- l1437
- l1438
- l1439
- l1440
- l1441
- l1442
- l1443
- l1444
- l1445
- l1446
moved:
- can-fd
- source-synchronous-clocking
- flyback-and-isolated-supplies
cross_topic_links:
- l1447
- l1448
- l1449
- l1451
- l1452
- l1453
- l1454
- l1455
- l1456
- l1274
- l1275
- l1276
- l1277
- l1278
- l1279
- l1280
- l1281
- l1282
- l1283
- l1284
- l1285
- l1286
- l1287
- l1288
- l1289
- l1290
- l1291
- l1292
- l1293
- l1316
- l1330
- l1331
- l1344
- l1345
- l1346
- l1359
- l1366
- l1367
- l1368
- l1369
- l1370
- l1371
- l1372
- l1373
- l1374
- l1375
- l1376
- l1377
- l1378
- l1382
- l1383
- l1384
- l1385
- l1386
- l1387
- l1388
- l1389
- l1390
- l1391
- l1392
- l1393
- l1394
- l1395
- l1396
- l1397
- l1398
- l1399
- l1400
- l1401
- l1402
- l1403
- l1404
- l1405
- l1406
- l1407
- l1408
- l1409
- l1410
- l1411
- l1412
- l1413
- l1414
- l1417
- l1418
- l1419
- l1420
- l1421
- l1422
- l1423
- l1424
- l1425
- l1426
- l1427
- l1428
- l1429
- l1430
- l1431
- l1432
- l1433
- l1434
- l1435
- l1436
- l1437
- l1438
- l1439
- l1440
- l1441
- l1442
- l1443
- l1444
- l1445
- l1446
---

# Graph review: cross-subject (2026-10-12, trigger: review-graph)

Researcher's review over all nine subjects (189 confirmed concepts, 1273 confirmed links) after the subjects were researched in separate waves. Every item is deferred until the user decides; the agent flips the decision fields and fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links` afterwards. Links are in `inbox/links-cross-subject.yaml`, merges in `inbox/merges-cross-subject.yaml`, reclassifications in `inbox/moves-cross-subject.yaml`, new concept files in `inbox/cross-subject/`. Nothing under `concepts/`, `links.yaml`, `schedule.json` or `attempts/` was modified.

Totals: 1 merge, 186 links (65 same_principle, 49 reverse neighbours, 35 orphan and no-cross-subject fixes, 37 from the new principle concepts), 3 reclassifications, 5 new principle concepts, 1 true orphan and 29 concepts without a cross-subject link.

## Merges

1. **keep `loop-area-principle`, drop `field-containment-principle`**, subjects `['power-electronics-and-protection', 'pcb-layout']`. one principle under two names: both are black-box principle nodes stating that the return conductor must stay close to the signal so that the loop, and so the field, stays small; field-containment's own definition reduces to 'return every current locally and compactly, keep one reference plane', which is loop-area's c2 and c4, and the pcb-layout review already offered the merge; relink its three requires (emc-driven-layout, ground-plane-stitching, placement-by-function) and its neighbours to loop-area-principle and fold NXP's three escape routes (dipole, loop, slot) and TI's one-reference-plane rule into loop-area's body with the NXP source kept. Decision: deferred.

Considered and not proposed: `return-current-and-reference-plane` against `loop-area-principle` (a third statement of the same physics, but at the level of one trace and its reference plane with `requires` from four high-speed and layout concepts; kept as the high-speed view and joined to loop-area by same_principle links xs001 and xs002; fold it in later if two nodes still feel like one). `termination-as-impedance-matching` against `reflections-and-termination-schemes` (principle against opened mechanism; the mechanism already requires the principle). `ddr-signalling-and-training` against `ddr-fly-by-length-matching-and-odt` (interface view against board view, already linked both ways). `hardware-abstraction-layers` against `layering-and-abstraction` (the embedded instance, already same_principle). `grounding-and-shielding` against `ground-plane-stitching-and-layer-changes` (system and chassis against board plane). `mac-and-llc-sublayers` against `ethernet-mac-phy-split` (OSI sublayers against silicon split). No ESD, decoupling, DMA or cache duplicates exist: each has one node.

## Same-principle links (grouped by principle)

### The loop-area principle: every current returns (`loop-area-principle`)

- xs001: `return-current-and-reference-plane` -> `loop-area-principle`: the high-speed statement (return under the trace above tens of kilohertz) is the loop-area rule applied to one trace and its plane. Decision: deferred.
- xs002: `loop-area-principle` -> `return-current-and-reference-plane`: the switching-supply statement of the rule the high-speed subject applies trace by trace; reverse of the link above. Decision: deferred.
- xs003: `return-path-discontinuities` -> `loop-area-principle`: a slot, split or layer change enlarges the loop; the failure mode is the principle violated. Decision: deferred.
- xs004: `io-entry-point-and-cable-as-antenna` -> `loop-area-principle`: the common-mode voltage that drives the cable is L di/dt of the ground path between connector and circuit: loop inductance. Decision: deferred.

### Maximum power transfer and the matched termination (`maximum-power-transfer`)

- xs005: `termination-as-impedance-matching` -> `maximum-power-transfer`: the matched terminator of the interfaces subject is the wave face of Jacobi's condition: no reflected wave when Z_L equals Z_0. Decision: deferred.
- xs006: `maximum-power-transfer` -> `termination-as-impedance-matching`: reverse: the RF theorem's practical face on a cable or bus is the terminator. Decision: deferred.
- xs007: `s-parameters-return-loss-and-vswr` -> `reflections-and-termination-schemes`: S11 and the reflection coefficient (Zt - Z0)/(Zt + Z0) are one formula, measured against frequency by the VNA and against time by the TDR. Decision: deferred.

### Termination as impedance matching (`termination-as-impedance-matching`)

- xs008: `matching-networks` -> `termination-as-impedance-matching`: the matching network makes the antenna look like Z0 to the line for the same reason a terminator does: no reflected wave on the line. Decision: deferred.
- xs009: `via-design-anti-pads-and-stubs` -> `termination-as-impedance-matching`: the via is a local departure from Z0 and reflects for the same reason an unterminated end does; the stub is a quarter-wave open. Decision: deferred.
- xs010: `ddr-fly-by-length-matching-and-odt` -> `termination-as-impedance-matching`: on-die termination and the Thevenin and AC terminations at the end of the fly-by chain are the principle applied inside the package and at the line end. Decision: deferred.

### Edge rate against margin: rise time, not clock rate, sets the problem (`edge-rate-versus-margin`)

- xs011: `rs232-and-rs485` -> `transmission-line-critical-length`: the RS-485 stub rule (under a tenth of the driver rise time) is the critical-length rule in cable units. Decision: deferred.
- xs012: `esd-immunity-iec-61000-4-2` -> `edge-rate-versus-margin`: the 0.8 ns rise time puts the strike's energy near 300 MHz, which is why clamp placement is a high-speed layout problem. Decision: deferred.
- xs013: `gpio-and-pin-multiplexing` -> `edge-rate-versus-margin`: drive strength trading edge speed against ringing is the edge-rate-against-margin trade made at the pad. Decision: deferred.

### Layering and abstraction (`layering-and-abstraction`)

- xs014: `rs232-and-rs485` -> `layering-and-abstraction`: the UART fixes logic and timing and the electrical standard beneath it is swappable: the physical/data-link cut inside one device. Decision: deferred.
- xs015: `system-on-module` -> `layering-and-abstraction`: the module hides SoC, DRAM, PMIC and BSP behind a connector contract the carrier designs to: a boundary with a small service description. Decision: deferred.

### End-to-end versus hop-by-hop functions (`end-to-end-vs-hop-by-hop`)

- xs016: `pcie-lanes-links-and-layers` -> `end-to-end-vs-hop-by-hop`: PCIe retries and flow-controls per link, hop by hop, and leaves nothing to the ends; the opposite placement from TCP. Decision: deferred.

### Multiplexing and splitting between layers (`multiplexing-across-layers`)

- xs017: `pcie-lanes-links-and-layers` -> `multiplexing-across-layers`: striping bytes across lanes and de-skewing them is X.200's splitting and recombining. Decision: deferred.
- xs018: `quic` -> `multiplexing-across-layers`: many ordered streams multiplexed on one connection, with loss recovery able to see the stream boundaries. Decision: deferred.
- xs019: `power-over-ethernet` -> `multiplexing-across-layers`: power at DC and data as a differential signal share one pair because the transformer centre tap separates them. Decision: deferred.
- xs020: `spi-chip-select-scaling-and-daisy-chaining` -> `multiplexing-across-layers`: the select wire is the demultiplexing identifier that I2C carries as an address field and TCP as a port. Decision: deferred.

### Memory hierarchy and the density-speed trade-off (`memory-hierarchy`)

- xs021: `pdn-hierarchy-bulk-local-and-plane-capacitance` -> `memory-hierarchy`: tiers ordered by speed and size, each serving the band the next cannot and recharging the one above: the memory hierarchy for charge. Decision: deferred.

### Charge as a leaky store (`charge-storage-and-leakage`)

- xs022: `adc-basics` -> `charge-storage-and-leakage`: the sampling capacitor is charged through the source within a window and then holds its value by leakage alone: the same RC settling and decay as a DRAM cell. Decision: deferred.

### Where the lost power goes: energy conservation in power conversion (`power-loss-and-energy-conservation`)

- xs023: `power-performance-trade-off` -> `power-loss-and-energy-conservation`: every joule the platform does not turn into work is heat the thermal path must carry; the throttling ladder is the energy accounting. Decision: deferred.

### Thermal resistance and junction temperature as the limit (`thermal-resistance-and-junction-temperature`)

- xs024: `jetson-orin-nx-module` -> `thermal-resistance-and-junction-temperature`: the 99 C throttle and 105 C shutdown are the junction limit written into firmware. Decision: deferred.

### Independent noise adds in quadrature (`noise-adds-in-quadrature`)

- xs025: `tdr-and-oscilloscope-bandwidth` -> `noise-adds-in-quadrature`: the displayed rise time is the root sum of squares of the signal's and the scope's: independent terms add in quadrature. Decision: deferred.

### Feedback control stability: phase margin and compensation (`feedback-control-stability`)

- xs026: `charger-ic-and-power-path-management` -> `congestion-control-slow-start-aimd`: VIN-DPM and DPPM back the charge current off when the source sags, as a sender backs off when the path shows strain. Decision: deferred.

### Clocking, framing and addressing on serial links (`serial-link-clocking-and-framing`)

- xs027: `uart` -> `serdes-and-embedded-clock`: both recover the sampling instant from the data itself: the UART resynchronises on each start edge, the CDR tracks every transition. Decision: deferred.
- xs028: `serdes-and-embedded-clock` -> `uart`: reverse: the embedded clock is the asynchronous link's idea taken to gigabit rates with a transition guarantee instead of a start bit. Decision: deferred.
- xs029: `usb-signalling-and-speed-tiers` -> `serdes-and-embedded-clock`: NRZI with bit stuffing guarantees transitions for clock recovery exactly as 8b/10b and scrambling do. Decision: deferred.
- xs030: `can-bus` -> `serdes-and-embedded-clock`: stuffing after five equal bits keeps edges for resynchronisation: the same transition-density guarantee as a line code. Decision: deferred.

### The budget and the margin: subtract every known loss from what is available, and design to what remains (`budget-and-margin-principle`)

- xs031: `link-budget` -> `budget-and-margin-principle`: the radio form of the budget: gains and losses in dB against sensitivity, with the fade margin as the remainder. Decision: deferred.
- xs032: `setup-hold-and-flight-time` -> `budget-and-margin-principle`: the timing form: period minus skew, clock-to-out, flight time, crosstalk and setup is the margin. Decision: deferred.
- xs033: `conductor-and-dielectric-loss` -> `budget-and-margin-principle`: the channel form: total insertion loss at the Nyquist frequency against what the equaliser can recover. Decision: deferred.
- xs034: `pdn-hierarchy-bulk-local-and-plane-capacitance` -> `budget-and-margin-principle`: the power form turned round: a target impedance ceiling V_ripple / I_transient that every tier must stay under. Decision: deferred.
- xs035: `lna-noise-figure-cascade-and-sensitivity` -> `budget-and-margin-principle`: sensitivity is a budget of noise figure against kTB; loss before the LNA is the term that costs dB-for-dB. Decision: deferred.
- xs036: `skew-and-length-matching` -> `budget-and-margin-principle`: the matching tolerance is derived by subtracting chip timing, jitter and training resolution from the bit time. Decision: deferred.

### Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate (`negotiate-before-committing`)

- xs045: `tcp-three-way-handshake` -> `negotiate-before-committing`: SYN carries the sender's limits, the number must come back before data, the third segment rejects stale state. Decision: deferred.
- xs046: `ethernet-auto-negotiation` -> `negotiate-before-committing`: link pulses an old device tolerates carry the ability word; both PHYs apply the same priority table. Decision: deferred.
- xs047: `usb-c-cc-pins-and-power-delivery` -> `negotiate-before-committing`: VBUS stays at 0 V until Rd is seen, 5 V until the PD exchange completes, and only then 9 to 20 V. Decision: deferred.
- xs048: `power-over-ethernet` -> `negotiate-before-committing`: detect the 25 kohm signature, classify, then power: no voltage on an unknown cable. Decision: deferred.
- xs049: `pcie-link-training-and-generations` -> `negotiate-before-committing`: L0 at 2.5 GT/s first, then speed change and equalisation in stages gated by measured BER. Decision: deferred.
- xs050: `usb-host-device-and-enumeration` -> `negotiate-before-committing`: address 0 at 100 mA, read 8 bytes of descriptor before anything can be sized, then SET_ADDRESS and configuration. Decision: deferred.
- xs051: `ddr-signalling-and-training` -> `negotiate-before-committing`: write levelling and read training per lane before a byte is trusted: the analogue setting of the link is negotiated. Decision: deferred.
- xs052: `mss-and-path-mtu` -> `negotiate-before-committing`: the MSS option is the capability advertised in the SYN; the default of 536 is the rule for a partner that sends none. Decision: deferred.

### Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time (`timeout-as-the-failure-detector`)

- xs062: `watchdog-timer` -> `timeout-as-the-failure-detector`: a counter the program cannot stop, restarted by a kick, resets the chip when the kick is late. Decision: deferred.
- xs063: `retransmission-timeout` -> `timeout-as-the-failure-detector`: a timer in the sender, restarted by acknowledgements, retransmits and doubles at expiry; interval estimated from samples. Decision: deferred.
- xs064: `i2c-stuck-bus` -> `timeout-as-the-failure-detector`: silence on SDA after a controller reset is detected by the controller's own timeout and repaired by the nine-clock bus clear. Decision: deferred.
- xs065: `usb-signalling-and-speed-tiers` -> `timeout-as-the-failure-detector`: suspend after 3 ms of bus silence; start-of-frame packets are the evidence that keeps a device awake. Decision: deferred.
- xs066: `tcp-connection-teardown` -> `timeout-as-the-failure-detector`: TIME-WAIT holds a closed connection for two segment lifetimes so that stale evidence cannot be mistaken for new. Decision: deferred.
- xs067: `watchdog-timer` -> `retransmission-timeout`: the hardware and the network form of the same detector: expected evidence late, act, and choose the interval against false alarms. Decision: deferred.
- xs068: `retransmission-timeout` -> `watchdog-timer`: reverse: both back off after repeated expiry and both are defeated by evidence that proves too little. Decision: deferred.

### A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks (`error-check-matched-to-the-error-model`)

- xs075: `transport-checksum` -> `error-check-matched-to-the-error-model`: a ones'-complement sum with a pseudo-header: cheap, catches misdelivery, only a statistical guarantee. Decision: deferred.
- xs076: `can-error-confinement` -> `error-check-matched-to-the-error-model`: five overlapping checks (bit monitor, stuffing, CRC, form, ACK) each built for one way a bit goes wrong on a wire. Decision: deferred.
- xs077: `soft-errors-and-ecc` -> `error-check-matched-to-the-error-model`: SECDED corrects in place because a soft error flips one bit and there is no sender to ask. Decision: deferred.
- xs078: `pcie-lanes-links-and-layers` -> `error-check-matched-to-the-error-model`: a 32-bit LCRC and sequence number on every packet, with replay per link, so corruption never reaches the transaction layer. Decision: deferred.
- xs079: `uart` -> `error-check-matched-to-the-error-model`: the single parity bit catches only an odd number of flips: the weakest check and what it buys. Decision: deferred.
- xs080: `can-fd` -> `error-check-matched-to-the-error-model`: the CRC lengthened to 17 or 21 bits and made to include stuff bits when the frame grew: the check follows the error model. Decision: deferred.
- xs081: `soft-errors-and-ecc` -> `transport-checksum`: the stored-data and the in-flight forms of the same question: how strong a code for the errors this medium actually makes, and correct or retransmit. Decision: deferred.

### Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design (`propagation-delay-against-the-unit-time`)

- xs082: `can-fd` -> `setup-hold-and-flight-time`: both escape the bound that propagation delay sits inside the bit time: CAN FD by switching rate once one node owns the bus, the bus designer by removing flight time from the budget. Decision: deferred.
- xs090: `bus-arbitration-as-distributed-priority` -> `propagation-delay-against-the-unit-time`: every node must see every other's bit within one bit time, so propagation delay bounds the rate times the length. Decision: deferred.
- xs091: `can-fd` -> `propagation-delay-against-the-unit-time`: the escape: switch to the fast rate only after arbitration, when bus-wide agreement is no longer needed. Decision: deferred.
- xs092: `setup-hold-and-flight-time` -> `propagation-delay-against-the-unit-time`: flight time sits inside the clock period, so a common-clock bus's rate falls with length. Decision: deferred.
- xs093: `source-synchronous-clocking` -> `propagation-delay-against-the-unit-time`: the escape for the bus: send the clock with the data so the flight time drops out of the budget. Decision: deferred.
- xs094: `transmission-line-critical-length` -> `propagation-delay-against-the-unit-time`: a trace is a transmission line once the edge is shorter than a fraction of its propagation delay. Decision: deferred.
- xs095: `sliding-window-flow-control` -> `propagation-delay-against-the-unit-time`: the network form: stop-and-wait delivers one frame per round trip, so the window must cover the bandwidth-delay product. Decision: deferred.

## Reverse links

Neighbour links proposed where the existing link runs one way and no link of any type runs back, or where a cross-subject `requires` has no `neighbour` back; limited to the ones that matter for navigation. One-way `requires` and `part_of` are left as they are.

- xs103: `protocol-data-unit` -> `mss-and-path-mtu`: segmenting an SDU to fit a maximum PDU size is the transport's instance of the PDU-size function. Decision: deferred.
- xs104: `data-link-layer` -> `transport-checksum`: the link CRC is the per-hop check that the end-to-end transport checksum complements. Decision: deferred.
- xs105: `dram-refresh` -> `head-of-line-blocking`: a request to a refreshing bank waits up to tRFC behind an unrelated operation: the memory's head-of-line stall. Decision: deferred.
- xs106: `mac-and-llc-sublayers` -> `serial-link-clocking-and-framing`: medium access on a shared wire is what the embedded buses do by arbitration; the framing question is the same. Decision: deferred.
- xs107: `sliding-window-flow-control` -> `i2c-clock-stretching-and-arbitration`: clock stretching is a zero-window advertisement with no extra wire. Decision: deferred.
- xs108: `sliding-window-flow-control` -> `usb-host-device-and-enumeration`: NAK is the bus's flow control: the receiver says it has no room and the host retries. Decision: deferred.
- xs109: `sliding-window-flow-control` -> `pcie-lanes-links-and-layers`: credit-based flow control per link: the receiver advertises buffer space and the sender stops when credits run out. Decision: deferred.
- xs110: `end-to-end-vs-hop-by-hop` -> `sequence-numbers-and-acknowledgements`: end-to-end acknowledgement is the transport's instance of the principle. Decision: deferred.
- xs111: `end-to-end-vs-hop-by-hop` -> `can-error-confinement`: CAN's per-frame rejection by every node is the hop-by-hop instance on a bus. Decision: deferred.
- xs112: `service-access-point` -> `socket-interface`: the socket is the SAP the Internet stack actually exposes. Decision: deferred.
- xs113: `service-access-point` -> `ports-and-demultiplexing`: a port is a transport SAP address. Decision: deferred.
- xs114: `multiplexing-across-layers` -> `ports-and-demultiplexing`: demultiplexing by port is the transport instance of the layer function. Decision: deferred.
- xs115: `multiplexing-across-layers` -> `duplexers-and-rf-switches`: two directions on one antenna by frequency or time: multiplexing at the physical layer. Decision: deferred.
- xs116: `loop-area-principle` -> `ground-plane-stitching-and-layer-changes`: the solid plane and the stitching via are the rule applied at every layer change. Decision: deferred.
- xs117: `loop-area-principle` -> `mixed-signal-grounding`: one plane partitioned by placement is the rule applied to a converter's return currents. Decision: deferred.
- xs118: `loop-area-principle` -> `placement-by-function`: placement fixes the loop areas before any trace exists. Decision: deferred.
- xs119: `charge-storage-and-leakage` -> `fuel-gauging`: the battery as a leaky store whose state must be estimated, not read. Decision: deferred.
- xs120: `charge-storage-and-leakage` -> `li-ion-cc-cv-charging`: the battery's charge ceiling and self-discharge are the same leaky-store physics at cell scale. Decision: deferred.
- xs121: `maximum-power-transfer` -> `reflections-and-termination-schemes`: the digital board's termination schemes are the theorem's wave face applied to edges. Decision: deferred.
- xs122: `noise-adds-in-quadrature` -> `jitter-random-and-deterministic`: random jitter sigma combines in quadrature; the rule behind the jitter decomposition. Decision: deferred.
- xs123: `termination-as-impedance-matching` -> `transmission-line-critical-length`: the high-speed subject's rule for when a line is long enough to need the terminator. Decision: deferred.
- xs124: `differential-signalling` -> `crosstalk-and-guard-traces`: common-mode rejection is why a differential victim survives coupled noise. Decision: deferred.
- xs125: `spi-clock-polarity-and-phase` -> `setup-hold-and-flight-time`: which edge launches and which samples is a setup-and-hold decision. Decision: deferred.
- xs126: `ddr-signalling-and-training` -> `skew-and-length-matching`: the board's matching tolerance is what training does not have to absorb. Decision: deferred.
- xs127: `usb-signalling-and-speed-tiers` -> `differential-pair-coupling-and-intra-pair-skew`: the 90 ohm pair and its intra-pair skew limit are the board-level form of the USB signalling rules. Decision: deferred.
- xs128: `sdram-command-protocol-and-timing` -> `ddr-fly-by-length-matching-and-odt`: the board design that must leave room for these timing parameters. Decision: deferred.
- xs129: `ethernet-magnetics-and-isolation` -> `grounding-and-shielding`: the shielded jack and the cable-side termination network are grounding at a port. Decision: deferred.
- xs130: `surge-immunity-iec-61000-4-5` -> `rs232-and-rs485`: the long RS-485 line is the classic 42 ohm signal-port surge case. Decision: deferred.
- xs131: `power-over-ethernet` -> `copper-current-capacity-ipc-2152`: PoE current through pins and traces is sized by the same temperature-rise charts. Decision: deferred.
- xs132: `common-mode-and-differential-mode-noise` -> `decoupling-capacitor-impedance-and-connection-inductance`: the filter capacitor stops working at high frequency for the same connection-inductance reason. Decision: deferred.
- xs133: `characteristic-impedance-and-stackup` -> `dfm-rules-tolerances-and-fab-documentation`: the fab's impedance table and its plus or minus 10 percent are where the geometry is actually held. Decision: deferred.
- xs134: `grounding-and-shielding` -> `emc-driven-layout-edges-and-20h`: the board-level rules that stop where the enclosure rules begin. Decision: deferred.
- xs135: `conducted-vs-radiated-testing` -> `emc-driven-layout-edges-and-20h`: the layout whose result the radiated test measures. Decision: deferred.
- xs136: `grounding-and-shielding` -> `ground-plane-stitching-and-layer-changes`: the board-level form of the same rule: every return a short path home. Decision: deferred.
- xs137: `adc-basics` -> `guard-rings-and-leakage`: the guarded high-impedance node usually feeds the converter. Decision: deferred.
- xs138: `conducted-and-radiated-emissions-limits` -> `io-entry-point-and-cable-as-antenna`: the cable is what makes a board fail these limits. Decision: deferred.
- xs139: `ethernet-magnetics-and-isolation` -> `io-entry-point-and-cable-as-antenna`: the Ethernet jack is the entry-point problem solved with magnetics and a choke. Decision: deferred.
- xs140: `conductor-and-dielectric-loss` -> `laminate-core-prepreg-and-dielectric`: the laminate whose loss tangent and weave set the dielectric loss. Decision: deferred.
- xs141: `buck-converter` -> `pdn-hierarchy-bulk-local-and-plane-capacitance`: the regulator and its output filter are the lowest tier of the network it feeds. Decision: deferred.
- xs142: `feedback-control-stability` -> `pdn-hierarchy-bulk-local-and-plane-capacitance`: the bulk capacitance on the rail is inside the regulator's loop. Decision: deferred.
- xs143: `reflections-and-termination-schemes` -> `via-design-anti-pads-and-stubs`: the via's reflection is one more term in the reflection budget. Decision: deferred.
- xs144: `tdr-and-oscilloscope-bandwidth` -> `via-design-anti-pads-and-stubs`: how each via's discontinuity is seen along the trace. Decision: deferred.
- xs145: `transport-layer` -> `ports-and-demultiplexing`: the Internet's transport addresses: several per network address. Decision: deferred.
- xs146: `encapsulation` -> `transport-segment-and-datagram`: the segment is the worked example of a PDU becoming the next layer's SDU. Decision: deferred.
- xs147: `memory-hierarchy` -> `dma`: the mover between peripheral and memory; coherency with the caches is the hierarchy showing through. Decision: deferred.
- xs148: `memory-hierarchy` -> `mpu-vs-mcu`: the line between the classes is drawn by where program and data memory sit in the hierarchy. Decision: deferred.
- xs149: `return-current-and-reference-plane` -> `pcb-stack-up-selection`: which plane each signal sees is the stack-up decision the principle demands. Decision: deferred.
- xs150: `characteristic-impedance-and-stackup` -> `routing-rules-and-their-reasons`: the width and spacing rules that hold the impedance on a real board. Decision: deferred.
- xs151: `characteristic-impedance-and-stackup` -> `via-design-anti-pads-and-stubs`: the via as the local departure from the trace impedance. Decision: deferred.

## Reclassifications

- `can-fd`: trade_off -> protocol. CAN FD is a protocol revision (ISO 11898-1:2015) with its own frame fields, CRCs and bit-rate switch; the trade-off (data rate against transceiver loop delay and sample-point tolerance) is one criterion inside it, as with can-bus and pcie-link-training which are filed as protocol. Decision: deferred.
- `source-synchronous-clocking`: principle -> design_pattern. 'send the clock with the data' is a reusable technique applied in DDR strobes, RGMII and SPI, not a law like loop area or energy conservation; the law it answers to is the propagation-delay principle proposed in this review; the same_principle links that name it as principle stay valid. Decision: deferred.
- `flyback-and-isolated-supplies`: component -> mechanism. the file explains how a topology works (a buck-boost with its inductor split into a gapped transformer, energy stored then released through the secondary) and why isolation exists; buck-converter and boost-and-buck-boost-converters, its siblings, are filed as mechanism. Decision: deferred.

Considered and left: `power-performance-trade-off` and `bandwidth-efficiency-trade-off` are named trade-offs but filed as principle; both are used as the principle behind same_principle links and the kinds file lists conservation-style laws under principle, so they stay. `eft-burst-iec-61000-4-4` is a definition while the ESD and surge standards are mechanisms; the difference reflects the files' content (the EFT file defines the test, the other two design the current path) and is left.

## Orphans

- `layering-principles`: the only concept with no incoming link. Proposed: xs links from `layering-and-abstraction`, `osi-as-reference-not-implementation` and `hardware-abstraction-layers` (cross-subject), with a reverse. Decision: deferred.

Concepts with no cross-subject link at all (29), with what is proposed for each:

- `application-layer`: proposed xs156. Decision: deferred.
- `boost-and-buck-boost-converters`: none justified; its cross-subject neighbours (automotive transients, USB-C power) are already reached through its siblings. Decision: deferred.
- `can-fd`: proposed xs082. Decision: deferred.
- `cell-protection-and-balancing`: proposed xs176, xs177. Decision: deferred.
- `dipole-and-monopole`: proposed xs157, xs158. Decision: deferred.
- `dram-1t1c-cell`: none justified; the cell's cross-subject reach runs through charge-storage-and-leakage and the sense amplifier. Decision: deferred.
- `dram-row-and-column-addressing`: none justified; the open-row locality bet is a within-subject link to memory-hierarchy, which exists. Decision: deferred.
- `dram-sense-amplifier-and-destructive-read`: proposed xs159, xs160. Decision: deferred.
- `eft-burst-iec-61000-4-4`: proposed xs161, xs162. Decision: deferred.
- `end-systems-and-relay-systems`: none justified; an OSI-internal distinction. Decision: deferred.
- `i2c-stuck-bus`: proposed xs163, xs164. Decision: deferred.
- `i3c-over-i2c`: proposed xs165. Decision: deferred.
- `image-rejection-and-selectivity`: none justified; a receiver-internal mechanism. Decision: deferred.
- `loss-as-congestion-signal`: proposed xs166. Decision: deferred.
- `matching-networks`: proposed xs008. Decision: deferred.
- `mixers-and-frequency-conversion`: none justified; reached from other subjects through the spectrum analyser and harmonics. Decision: deferred.
- `osi-as-reference-not-implementation`: proposed xs167, xs168. Decision: deferred.
- `osi-reference-model`: none justified; the model itself is reached through layering-and-abstraction. Decision: deferred.
- `peer-entities`: none justified; an OSI-internal mechanism. Decision: deferred.
- `power-domains-and-sleep-modes`: proposed xs169, xs170, xs171, xs172. Decision: deferred.
- `presentation-layer`: none justified; the Internet suite has no counterpart and no hardware subject touches transfer syntax. Decision: deferred.
- `reverse-polarity-protection`: none justified; its cross-subject reach is through input-protection-front-end. Decision: deferred.
- `row-hammer`: none justified; a memory-internal failure mode. Decision: deferred.
- `smith-chart`: none justified; a tool of one subject, reached from high-speed design through S-parameters and the VNA. Decision: deferred.
- `spi-chip-select-scaling-and-daisy-chaining`: proposed xs020, xs173. Decision: deferred.
- `sram-static-noise-margin`: proposed xs171, xs172. Decision: deferred.
- `timers-and-pwm`: proposed xs174, xs175. Decision: deferred.
- `watchdog-timer`: proposed xs067, xs068, xs163, xs164, xs176, xs177. Decision: deferred.

## New principle concepts

Five principles that several subjects already lean on without naming. Each is in `inbox/cross-subject/{slug}.md` with four-slot criteria, two must_not entries, three gated prompts, and sources reused from the cache (no new fetches). Their links are in the links file like any other (same_principle from the instances, `requires` from the new concept to one existing concept, `neighbour` to the instances).

- `budget-and-margin-principle`: The budget and the margin: subtract every known loss from what is available, and design to what remains. Subjects: rf-engineering, high-speed-digital-design, pcb-layout, power-electronics-and-protection. Source confidence: solid. Requires: [[Independent noise adds in quadrature]]. Decision: deferred.
- `negotiate-before-committing`: Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate. Subjects: internet-transport, embedded-interfaces, high-speed-digital-design, memory-technologies. Source confidence: solid. Requires: [[Connection-mode and connectionless-mode service]]. Decision: deferred.
- `timeout-as-the-failure-detector`: Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time. Subjects: embedded-compute-platforms, internet-transport, embedded-interfaces. Source confidence: solid. Requires: [[Timers and PWM]]. Decision: deferred.
- `error-check-matched-to-the-error-model`: A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks. Subjects: internet-transport, embedded-interfaces, memory-technologies, high-speed-digital-design. Source confidence: thin. Requires: [[End-to-end versus hop-by-hop functions]]. Decision: deferred.
- `propagation-delay-against-the-unit-time`: Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design. Subjects: embedded-interfaces, high-speed-digital-design, internet-transport. Source confidence: solid. Requires: [[Physical layer]]. Decision: deferred.

Considered and not written: 'the worst-case member sets the limit' (DRAM retention, SRAM noise margin, the weakest cell in a pack, the slowest line in a bus) and 'an independent last line of defence' (watchdog, pack protector, fuse); both are real but thinner, and the five above already exceed the hardware-to-networking links the review set out to find.

## Sources that could not be fetched

None were attempted; the review reused cached pages. The error-check principle is marked thin because its CAN, ECC and PCIe details rest on secondary pages (Kvaser, Wikipedia); ISO 11898-1 and the JEDEC ECC text would make it solid.

## Decisions (2026-10-12)

All deferred; the agent records the user's decisions here.

## Decisions (2026-10-12)

Applied under the user's blanket approval: every proposed neighbour and same_principle link, every move, every new principle concept, and the merges listed in the frontmatter (dropped files kept in graph-reviews/merged/).
