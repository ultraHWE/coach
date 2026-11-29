---
slug: hardware-from-user-space
name: "Talking to hardware from user space: the GPIO character device, i2c-dev, spidev and IIO"
subjects: [embedded-linux]
kind: interface
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The Linux driver model: buses, devices, drivers and probe matched by compatible string]]", "[[User space and kernel space: the MMU boundary and system calls]]"]
causes: []
neighbour: ["[[GPIO and pin multiplexing]]", "[[I2C: the open-drain two-wire bus]]", "[[SPI: the four-wire synchronous bus]]", "[[ADC basics]]"]
same_principle: []
analogy:
  - target: "[[A lock or lease tied to a database session, released when the connection closes]]"
    breaks_where: "a released lock leaves the data as it was, but a released GPIO line leaves the pin electrically undefined from the program's point of view, so a value set by a tool that has exited is not held; and i2c-dev and spidev are closer to a raw socket than a lease: the kernel moves bytes and refuses an address a driver already owns, but it does not know the chip's protocol and will not stop you misprogramming it"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States when and why user-space hardware access exists: a one-off board signal, a prototype sensor or a microcontroller with a custom protocol may not justify a kernel driver, so the kernel offers generic character devices, 'SPI devices with spidev', 'I2C devices with i2cdev', 'GPIOs with libgpiod' and UIO for memory-mapped devices; the gain is that 'Driver code can be killed and debugged. Cannot crash the kernel.' and can be written in any language; but 'These solutions can only be used if' no kernel subsystem (networking, filesystems, input) is needed and 'only one application accesses the device', and otherwise 'Kernel drivers should always be preferred!'."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-intro-and-constraints.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'for quick jobs the kernel gives you a generic file per GPIO chip or bus, and your program pokes the chip through it; for anything real you want a proper driver'"
  - id: c2
    slot: mechanism
    text: "Explains the GPIO character device: each GPIO controller appears as /dev/gpiochipN, and a process asks for one or more lines with an ioctl ('Request a line or lines from the kernel.') that returns a new file descriptor through which it sets direction, bias, values and edge detection and reads edge events; 'the requesting process is granted exclusive access to the line value' and 'Requesting a line already in use is an error', so ownership is enforced; the line belongs to the request for exactly as long as the descriptor is open, and 'Once the file descriptor is closed, the state of the line becomes uncontrolled from the userspace perspective'; edge detection needs interrupt support from the controller, and libgpiod wraps the ioctls; the older /sys/class/gpio interface is obsolete."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-gpio-v2-get-line-ioctl.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains raw bus access: i2c-dev exposes each I2C adapter as /dev/i2c-N, where 'Adapter numbers are assigned somewhat dynamically, so you can not assume much about them.', the program selects the target with the I2C_SLAVE ioctl and then uses read() and write() or SMBus helpers ('SMBus commands are preferred if the device supports them.'), with I2C_RDWR to 'Do combined read/write transaction without stop in between.' as a register read needs; spidev likewise gives /dev/spidevB.C, half-duplex through read() and write() and full-duplex transfers through an ioctl; in both cases the kernel's bus controller driver does the electrical work and the program owns the chip's protocol, register map and timing."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-i2c-dev-interface.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where user-space bus access stops working: spidev is meant for 'Prototyping in an environment that’s not crash-prone' and simple protocols, and is wrong when a device needs 'kernel interfaces (such as IRQ handlers or other layers of the driver stack)'; 'everything is purely synchronous', and 'Because SPI has no low-level transfer acknowledgement, you usually won’t see any I/O errors', so a missing chip reads as garbage rather than failing; binding spidev needs a real compatible string or driver_override, since a bare 'spidev' compatible 'is no longer supported by the Linux kernel'; interrupts arrive later and with more jitter than in a kernel driver, a second program or a kernel driver on the same chip conflicts, and the code is tied to one board's bus numbers."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-spidev.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: when a kernel driver exists the better interface is a framework such as IIO, where 'There are two ways for a user space application to interact with an IIO driver.' (sysfs channel attributes such as in_voltage0_raw for one reading, and a character device 'used for buffered data transfer and for events information retrieval'), so the program reads values while the driver owns the bus; the generic devices themselves are drivers bound by [[The Linux driver model: buses, devices, drivers and probe matched by compatible string]] and reached across [[User space and kernel space: the MMU boundary and system calls]]; the lines and buses underneath are [[GPIO and pin multiplexing]] (pin muxing must already route the pin), [[I2C: the open-drain two-wire bus]] and [[SPI: the four-wire synchronous bus]]; and IIO is how [[ADC basics]] converters and IMUs appear to applications."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-iio-core.md
    source_confidence: solid
  - id: m1
    text: "'writing to /sys/class/gpio is the current, recommended way to drive a GPIO from user space'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-gpio-sysfs-obsolete.md
    source_confidence: solid
  - id: m2
    text: "'a GPIO value set by a command-line tool stays set after the tool exits'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-gpio-v2-get-line-ioctl.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A shell script drives a target's reset line low with a command-line GPIO tool, then starts a second program that reflashes the target over SPI. Intermittently the target is not held in reset while it is being flashed. What is the likely cause?"
  - lens: what_if
    text: "If the board's IMU gains a mainline kernel driver, what changes for the application compared with reading the chip's registers itself over /dev/i2c-1?"
  - lens: why_not
    text: "Why not write the touchscreen controller's whole driver as a user-space program over i2c-dev, since that avoids kernel programming entirely?"
---

# Talking to hardware from user space: the GPIO character device, i2c-dev, spidev and IIO

**In one breath.** Linux lets a normal program drive a GPIO line, an I2C chip or an SPI chip through generic device files, with no kernel driver of its own. It is the quick path for prototypes and one-off signals; for anything a framework already handles, a kernel driver is the right answer.

**Why it exists.** Not every board signal deserves a kernel driver. A reset line, a status LED or a microcontroller with a custom protocol is easier in a program you can kill, rerun and debug, in any language. The kernel offers a generic file per GPIO chip and per bus for exactly that.

**How it works.** For GPIO you open /dev/gpiochipN and request lines. The kernel hands back a new file descriptor, and that request owns the lines. A second request for the same line fails. You set values, or wait for edges, through that descriptor. Close it and the lines are no longer yours. For I2C you open /dev/i2c-N, pick the chip's address, then read and write bytes; spidev does the same for SPI. The bus controller driver moves the bits; your program owns the chip's register map. When a real driver exists, IIO gives you sensor channels as files and a buffered stream instead.

```mermaid
flowchart LR
  P[your program] -->|line request| G["/dev/gpiochipN"]
  P -->|address, read, write| I["/dev/i2c-N, /dev/spidevB.C"]
  P -->|read channels| IIO["/sys/bus/iio, /dev/iio:deviceX"]
  G -->|gpiolib| C[controller drivers]
  I -->|bus core| C
  IIO -->|sensor driver| C
  C -->|registers| H[pins and buses]
```

**Where it breaks.** A value set by a tool that exits is not held; the line is released with its descriptor. SPI has no acknowledge, so a missing chip reads as garbage, not an error. Everything is synchronous, interrupts arrive late, and nothing stops two programs or a kernel driver fighting over one chip. The old /sys/class/gpio interface is obsolete.

**Nearest thing you already know.** A GPIO request is like a lock tied to a database session, released when the connection closes. The analogy stops there: a released lock leaves the data intact, while a released pin is undefined from your side, and the bus devices are raw sockets that will happily let you misprogram a chip.

## Notes

The GPIO character device has been in mainline since 4.8 (libgpiod docs); its v2 ioctls are current. i2cget refuses an address already owned by a kernel driver unless forced. The i2c-dev page says the plain read()/write() interface is almost never used by programs because it covers only a subset of the protocols; the ioctls are what real code uses.

## Sources

- [Bootlin, Linux kernel training: user space device drivers](sources/embedded-linux/bootlin-kernel-intro-and-constraints.md)
- [Linux kernel documentation: GPIO character device](sources/embedded-linux/kernel-gpio-chardev.md)
- [Linux kernel documentation: GPIO_V2_GET_LINE_IOCTL](sources/embedded-linux/kernel-gpio-v2-get-line-ioctl.md)
- [Linux kernel documentation: GPIO sysfs (obsolete)](sources/embedded-linux/kernel-gpio-sysfs-obsolete.md)
- [libgpiod documentation](sources/embedded-linux/libgpiod-docs.md)
- [Linux kernel documentation: i2c-dev](sources/embedded-linux/kernel-i2c-dev-interface.md)
- [i2cget(8)](sources/embedded-linux/man-i2cget.md)
- [Linux kernel documentation: spidev](sources/embedded-linux/kernel-spidev.md)
- [Linux kernel documentation: IIO introduction](sources/embedded-linux/kernel-iio-intro.md)
- [Linux kernel documentation: IIO core](sources/embedded-linux/kernel-iio-core.md)
- [Linux kernel documentation: IIO buffers](sources/embedded-linux/kernel-iio-buffers.md)
- [Bootlin, Embedded Linux training: user-space interfaces to devices](sources/embedded-linux/bootlin-el-bsp-drivers-and-user-space-interfaces.md)
