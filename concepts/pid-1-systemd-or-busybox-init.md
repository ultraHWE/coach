---
slug: pid-1-systemd-or-busybox-init
name: "PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system"
subjects: [embedded-linux]
kind: component
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The initramfs and mounting the root filesystem: the first user space]]"]
causes: []
neighbour: ["[[The watchdog timer]]", "[[A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback]]", "[[Launch: describing a system of processes with namespaces, remapping and events]]"]
same_principle: ["[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]"]
analogy:
  - target: "[[Kubernetes restart policies and liveness probes, or docker-compose depends_on]]"
    breaks_where: "a cluster has other nodes to reschedule onto and a control plane that outlives any pod; on a device PID 1 is the only supervisor and nothing can restart it (the kernel panics if it exits), a service that hits its start limit simply stays failed unless you configure a reboot, and systemd keeps 'also start this' and 'start this first' as two separate settings where depends_on blurs them"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why the first process is special: the kernel starts exactly one program after mounting root, 'An init application, which is the first user space application started by the kernel after' mounting the root filesystem; 'The kernel tries to run the command specified by the init= command line parameter if available.' and 'Otherwise, it tries to run /sbin/init, /etc/init, /bin/init and /bin/sh.', and 'If none of this works, the kernel panics and the boot process is stopped.'; that program 'is responsible for starting all other user space applications and' services, for stopping them in order at shutdown, and for 'acting as a universal parent for processes whose parent terminate before they do', which means reaping them; so whatever runs as PID 1 decides what starts, in what order, and what happens when something dies."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-kernel-boot-and-root-filesystem.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the kernel starts one program, and that program starts and babysits everything else, including the leftovers of programs whose parents have died'"
  - id: c2
    slot: mechanism
    text: "Explains how systemd decides what to start and when: each unit declares requirement dependencies and ordering dependencies separately; Wants= 'Configures (weak) requirement dependencies on other units.', and if a wanted unit fails 'this has no impact on the validity of the transaction as a whole, and this unit will still be started', while Requires= stops or restarts this unit with the other, and 'Often, it is a better choice to use Wants= instead of Requires= in order to achieve a system that is more robust when dealing with failing services.'; but 'Note that requirement dependencies do not influence the order in which services are started or stopped.': without After= or Before= 'then both units will be started simultaneously and without any delay between them', which is how systemd starts things in parallel, and 'It is a common pattern to include a unit name in both the After= and Wants= options'; restarts are rate limited, since 'Units which are started more than burst times within an interval time span are not permitted to start any more.'"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/systemd-unit-man.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains supervision of a service: a service unit 'encodes information about a process controlled and supervised by systemd'; Restart= 'Configures whether the service shall be restarted when the service process exits, is killed, or a timeout is reached.', but 'If set to no (the default), the service will not be restarted.', and 'Setting this to on-failure is the recommended choice for long-running services'; liveness is checked rather than assumed with WatchdogSec=, where 'The service must call sd_notify(3) regularly with' a keep-alive, and if it is late 'then the service is placed in a failed state and it will be terminated with SIGABRT' and restarted if Restart= says so; and readiness is reported the same way with Type=notify, after which 'systemd will proceed with starting follow-up units after this notification message has been sent', so ordering means ready, not merely launched; and 'Note that service restart is subject to unit start rate limiting'."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/systemd-service-man.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the small-system alternative and the trade-off: BusyBox init reads one /etc/inittab of id:runlevels:action:process lines where 'The runlevels field is completely ignored.'; 'sysinit actions are started first, and init waits for them to complete.', then wait actions, then 'once actions are started next (and not waited for).', then 'askfirst and respawn are started next.', with respawn restarting a process whenever it exits, and 'BusyBox init works just fine without an inittab.' (it falls back to running /etc/init.d/rcS and a shell); there is no dependency graph, no readiness and no per-service watchdog, so ordering lives in the rcS shell script; that is right for a single-purpose device on a tiny root filesystem or a non-glibc C library (systemd needs glibc), and wrong once the device runs many services whose failures and start order must be managed."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/busybox-example-inittab.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is started by exec at the end of [[The initramfs and mounting the root filesystem: the first user space]]; as PID 1 systemd can also 'Configure the hardware watchdog at runtime and at reboot.', so that 'the watchdog is opened and pinged in regular intervals' and a hung init resets the board through [[The watchdog timer]], while WatchdogSec= applies [[The watchdog as a software contract: kick only from a health-checking loop]] to each service, both instances of [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]; reaching a healthy set of running services is the evidence that [[A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback]] waits for before marking a new image good; and on a robot the same start-order and supervision questions reappear inside the application in [[Launch: describing a system of processes with namespaces, remapping and events]] and [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/systemd-system-conf-man.md
    source_confidence: solid
  - id: m1
    text: "'if PID 1 crashes, the kernel restarts it like any other process'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-source-exit-kill-init.md
    source_confidence: solid
  - id: m2
    text: "'listing a unit in Requires= also makes systemd wait for that unit to finish starting first'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/systemd-unit-man.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "On a gateway, the MQTT bridge exits whenever the broker is unreachable, and its unit asks to be restarted on failure. After a power cut with the network down for ten minutes, the bridge is found stopped an hour later and never came back on its own. Explain what the init system did during that hour and what you would change."
  - lens: what_if
    text: "If the kernel started your application directly as the first process, with no init system at all, what would you gain, and what would go wrong the first time the application crashed or one of its child processes exited?"
  - lens: why_not
    text: "Why not use BusyBox init on every product, given that it is tiny and has almost nothing to configure?"
---

# PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system

**In one breath.** PID 1 is the one program the kernel starts. It starts everything else, keeps it running, adopts orphaned processes and shuts the system down. On embedded Linux it is usually systemd, or BusyBox init on a very small system.

**Why it exists.** The kernel runs exactly one user program after mounting root. If none can be found, it panics; if that program ever exits, it panics too. Someone has to start the services in a sensible order, restart the ones that die, and reap processes whose parents are gone.

**How it works.** systemd reads unit files. Each declares two separate things: what else it needs (`Wants=`, or the stricter `Requires=`) and what must be up first (`After=`). Without an ordering, things start in parallel. A service can be restarted on failure, with a rate limit so a crash loop stops. It can also report readiness and send keep-alive pings; a missed ping gets it killed and restarted. systemd can ping the hardware watchdog too, so a hung PID 1 resets the board. BusyBox init reads one `inittab`: run the startup script and wait, then start the shells and the respawned daemons, restarting each whenever it exits.

**Where it breaks.** `Requires=` without `After=` gives no ordering, a classic race. The restart default is no restart. Hit the start limit and the service stays down for good unless you say otherwise. BusyBox has no dependencies and no readiness, so ordering lives in a shell script; fine for one job, painful for twenty services. systemd needs glibc and costs flash and boot time.

**Nearest thing you already know.** It is Kubernetes restart policies and liveness probes, with docker-compose `depends_on`. The analogy stops at the edge of the box: there is no other node to reschedule onto, nothing restarts PID 1 itself, and a unit that hits its limit just stays failed.

## Notes

Process supervisors such as runit (in BusyBox as runsv and runsvdir) sit between the two. systemd also brings journald, udevd, networkd and socket activation, which is part of its size. The PID 1 crash action (freeze by default) is set by systemd.crash_action.

## Sources

- [Bootlin, booting the kernel and the root filesystem (init)](sources/embedded-linux/bootlin-el-kernel-boot-and-root-filesystem.md)
- [Bootlin, BusyBox, BusyBox init and systemd](sources/embedded-linux/bootlin-el-busybox-and-systemd.md)
- [systemd.unit(5)](sources/embedded-linux/systemd-unit-man.md)
- [systemd.service(5)](sources/embedded-linux/systemd-service-man.md)
- [systemd(1)](sources/embedded-linux/systemd-man.md)
- [systemd-system.conf(5)](sources/embedded-linux/systemd-system-conf-man.md)
- [BusyBox examples/inittab](sources/embedded-linux/busybox-example-inittab.md)
- [BusyBox command help (init, runsv)](sources/embedded-linux/busybox-command-help.md)
- [Linux kernel source, kernel/exit.c](sources/embedded-linux/kernel-source-exit-kill-init.md)
- [Linux kernel source, init/main.c](sources/embedded-linux/kernel-source-init-main-run-init.md)
