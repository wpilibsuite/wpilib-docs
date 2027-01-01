.. include:: <isonum.txt>

# roboRIO to Systemcore Hardware Transition

This article covers the wiring and sensor changes to plan for when you replace a roboRIO with Systemcore. For code changes, see :doc:`roborio-to-systemcore-software`. For complete specifications, see the [Systemcore datasheet](https://downloads.limelightvision.io/documents/systemcore_datasheet.pdf).

The Systemcore drawings on this page are courtesy of FRC\ |reg| Team 3161 and Stefen Acepcion.

## Check Before You Wire

These differences are the most likely to cause problems if you move your existing wiring to Systemcore.

- The `power <Power Connector_>`_ and `CAN <CAN Buses_>`_ connectors are different, so your roboRIO wiring won't plug in.
- `Smart I/O ports <Smart I/O Ports_>`_ supply 3.3V instead of 5V, so servos and some sensors need a separate power source.
- Analog inputs only measure up to 3.3V. Sensors that run on 5V may need a voltage divider, or may only be readable over part of their range.
- There are 6 Smart I/O ports in total for PWM, digital, and analog devices.
- The clock and data pins on the `I2C ports <I2C Ports_>`_ are in a different order.
- Each `CAN bus <CAN Buses_>`_ you use needs a terminating resistor at the far end.
- `Relays, SPI devices, and MXP boards <Hardware Without Systemcore Support_>`_ can't be connected.

.. important:: Limelight and *FIRST* recommend gold terminals for all of the connectors on Systemcore. Check the terminal material when you buy cables or make your own. The [Systemcore datasheet](https://downloads.limelightvision.io/documents/systemcore_datasheet.pdf) lists the connector and terminal part numbers for each port.

## Port Comparison

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Port
     - roboRIO
     - Systemcore
   * - PWM
     - 10
     - 6 Smart I/O ports, shared by all three types
   * - Digital input and output (DIO)
     - 10
     - Uses Smart I/O
   * - Analog input
     - 4, up to 5V
     - Uses Smart I/O, up to 3.3V
   * - CAN
     - 1 CAN 2.0 bus
     - 5 CAN FD buses
   * - I2C
     - 1, plus 1 on the MXP port
     - 2
   * - USB
     - 2 USB-A, 1 USB-B
     - 4 USB-A, 1 USB-C
   * - Robot Signal Light (RSL)
     - 1
     - 1
   * - Relay
     - 4
     - None
   * - SPI, RS-232, MXP
     - 1 of each
     - None
   * - Built-in sensors
     - Accelerometer
     - IMU (accelerometer and gyro)

The MXP port on the roboRIO also had more PWM, digital, and analog pins.

## Power Connector

Power connects to the + and - pins of the port labeled PWR/BRIDGE, which is a Molex Micro-Fit+ connector. Two power cables come in the box:

- **Micro-Fit+ to bare wires:** use this cable to connect Systemcore to your power distribution device.
- **Micro-Fit+ to XT30:** this cable is intended for *FIRST* Tech Challenge. You can cut off the XT30 connector to make a spare.

You can also use the [Motioncore cable harness](https://www.thethriftybot.com/products/systemcore-motioncore-cables) from The Thrifty Bot as a spare power cable. More cables may be available from vendors such as REV Robotics or Limelight.

The H and L pins on this port are for CAN. See the warning in `CAN Buses`_ before you use them.

## Smart I/O Ports

.. image:: /docs/hardware/sensors/images/systemcore/systemcore-smartio.svg
   :alt: The six Smart I/O ports on Systemcore, highlighted.

Each Smart I/O port can be a PWM output, a digital input or output, or an analog input. Your robot code sets the type of each port. The ports are numbered 0 to 5, so devices that were on a higher number, or that shared a number (such as PWM 0 and DIO 0), need a new one.

Each port has a 3-pin Molex SL connector. AndyMark sells [3-pin Molex SL cables and parts](https://andymark.com/pages/search-results-page?q=molex%20sl%203-pin), and The Thrifty Bot sells an [IO cable](https://www.thethriftybot.com/products/systemcore-motioncore-cables) with gold contacts.

Quadrature encoders use two ports, which must be 0 and 1, 2 and 3, or 4 and 5. Connect channel A to the lower number.

If you need more than 6 ports, move some devices to CAN. For example, use CAN motor controllers instead of PWM, use CAN sensors, or connect encoders and limit switches to a motor controller that supports them.

### 3.3V Power and Signals

The roboRIO supplied 5V on its DIO and analog ports and 6V on its PWM ports. Smart I/O ports supply 3.3V. Check the datasheet of each sensor before you connect it.

- **Sensors that need 5V power** won't run from a Smart I/O port. This includes some common :doc:`encoders </docs/hardware/sensors/encoders-hardware>`. Replace them with a sensor that runs on 3.3V or connects by CAN.
- **Analog sensors with a 5V output** can go above the 3.3V that Systemcore can measure. For example, connect the REV Analog Pressure Sensor to the Pneumatic Hub instead.
- **Potentiometers and other analog sensors that run on 3.3V** have a smaller voltage range than they did at 5V. Update any code that converts the voltage to a position or distance. The ``AnalogPotentiometer`` class already does this for you.
- **Servos** can't get power from a Smart I/O port. Use a :ref:`Servo Hub <docs/controls-overviews/control-system-hardware:Servo Hub>` or a separate power source, such as the :ref:`Servo Power Module <docs/controls-overviews/control-system-hardware:Servo Power Module>`.
- **Addressable LEDs** that run on 5V need a separate 5V supply, and may need a level shifter for the signal. See :external+wpilib:doc:`docs/software/hardware-apis/misc/addressable-leds`.

For more information, see :external+wpilib:doc:`docs/hardware/sensors/digital-inputs-hardware` and :external+wpilib:doc:`docs/hardware/sensors/analog-inputs-hardware`.

## I2C Ports

.. image:: /docs/hardware/sensors/images/systemcore/systemcore-i2c.svg
   :alt: The two I2C ports on Systemcore, highlighted.

Each port has a 4-pin Molex SL connector. The Thrifty Bot sells an [I2C cable](https://www.thethriftybot.com/products/systemcore-motioncore-cables) with gold contacts. Check the pin order of your sensor before you connect it.

The clock (SCL) and data (SDA) pins are swapped compared to the roboRIO. A cable made for the roboRIO won't work until you swap those two wires.

.. list-table::
   :header-rows: 1

   * - roboRIO
     - Systemcore
   * - SDA
     - SCL (labeled C)
   * - SCL
     - SDA (labeled D)
   * - 3.3V
     - 3.3V (labeled +)
   * - Ground
     - Ground (labeled -)

The two ports are separate buses, so two devices with the same address can be used if they are on different ports.

## CAN Buses

.. image:: /docs/hardware/sensors/images/systemcore/systemcore-can.svg
   :alt: The five CAN bus connectors (S0-S4) on Systemcore, highlighted.

Systemcore has five CAN buses instead of one. You can keep all of your devices on one bus, or split them between buses. With more than one bus, each bus has less traffic, and a wiring problem on one bus doesn't affect the devices on the others.

Each bus has a 2-pin Molex SL connector, instead of the terminals on the roboRIO that held bare wires.

.. list-table::
   :header-rows: 1

   * - Pin
     - Signal
     - Wire Color
   * - 1 (labeled H/Y)
     - CAN High
     - Yellow
   * - 2 (labeled L/G)
     - CAN Low
     - Green

You can get cables and connector parts from these sources:

- The Molex component kit in the Black Tote of the Kit of Parts
- [AndyMark](https://andymark.com/pages/search-results-page?q=molex%20sl), which sells parts and cables
- [CTR Electronics](https://store.ctr-electronics.com/products/can-bus-power-cable-kit-2-pin-molex%C2%AE-sl%E2%84%A2-12), which sells cables. The linked cable has gold contacts, but some of their other Molex SL cables have tin contacts.
- [The Thrifty Bot](https://www.thethriftybot.com/products/systemcore-motioncore-cables), which sells a CAN cable with gold contacts

.. warning:: The CAN pins on the PWR/BRIDGE port and the S0 port are the same CAN bus. Use only one of the two for CAN. If you connect devices to both, Systemcore and its built-in terminating resistor are in the middle of the bus instead of at the end.

When you wire your CAN buses:

- Systemcore has a terminating resistor built in for each bus. The far end of each bus that you use also needs one.
- Only one bus can end at the PDP or PDH. Add your own 120 :math:`\Omega` resistor to the end of each other bus. See :doc:`/docs/hardware/hardware-basics/can-wiring-basics`.

  You can make your own, or use a product with the resistor built in:

  - [REV CAN Terminator Pack](https://www.revrobotics.com/rev-11-3324/), which has one pin-side and one receptacle-side terminator
  - [SWYFT CANender](https://swyftrobotics.com/electrical/swyft-canender), with a WAGO or Molex SL connector
  - [The Thrifty Bot CAN Termination Board](https://www.thethriftybot.com/products/can-termination-board), with a WAGO connector

- Your code must say which bus each device is on. See :ref:`docs/yearly-overview/roborio-to-systemcore-software:CAN Devices`.

## Robot Signal Light

.. image:: /docs/hardware/sensors/images/systemcore/systemcore-rsl.svg
   :alt: The Robot Signal Light (RSL) port on Systemcore, highlighted.

The RSL port has a 2-pin Molex SL connector, the same type as the CAN ports. You can get cables and parts from the sources listed in `CAN Buses`_. Label the RSL cable so it doesn't get plugged into a CAN port by mistake.

.. list-table::
   :header-rows: 1

   * - Pin
     - Signal
     - Wire Color
   * - 1 (labeled -)
     - Ground
     - Black
   * - 2 (labeled +)
     - 10V output
     - Red

The RSL port on the roboRIO was a generic 2-pin header with 0.1 in. spacing, so some roboRIO cables may fit. Before you reuse one, check that it has gold terminals, latches into the port, and has its wires in this order.

## Hardware Without Systemcore Support

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Not Supported
     - Use Instead
   * - Relay modules, such as the Spike
     - A motor controller. For a small load, you can also use the :external+wpilib:ref:`switchable channel <docs/software/can-devices/power-distribution-module:Using the Switchable Channel (PDH)>` on the PDH.
   * - SPI gyros and IMUs (ADIS16448, ADIS16470, ADXRS450) and analog gyros
     - The IMU built into Systemcore, or a :doc:`CAN gyro </docs/hardware/sensors/gyros-hardware>`
   * - SPI accelerometers (ADXL345, ADXL362)
     - The IMU built into Systemcore. The ADXL345 can also be connected by I2C.
   * - Boards that plug into the MXP port
     - A version of the device that connects by CAN, USB, or I2C. Check with the vendor for Systemcore support.
   * - RS-232 devices
     - A version of the device that connects by CAN, USB, or I2C
   * - Ultrasonic sensors with ping and echo pins
     - A :ref:`time of flight sensor <docs/hardware/sensors/proximity-switches:Time-of-flight Proximity Switches>`, or a distance sensor with an analog output of 3.3V or less
   * - Devices controlled by an analog output
     - No direct replacement

Sensors that send pulses on one wire, such as a Hall effect sensor on a flywheel, still work. Only the class used to read them changed. See :ref:`docs/yearly-overview/removed-features:Counter`.

## Built-in IMU

The :external+wpilib:doc:`IMU in Systemcore <docs/software/hardware-apis/sensors/gyros-software>` can measure your robot's heading without a separate gyro. Your code needs to know how Systemcore is mounted: flat, or standing on its short or long side. Choose the mounting position with this in mind.

## Mounting and Brownouts

- Systemcore is smaller than the roboRIO, so the mounting holes don't line up. See the [Systemcore datasheet](https://downloads.limelightvision.io/documents/systemcore_datasheet.pdf) for dimensions and mounting examples.
- The default brownout voltage is 6.75V, the same as the roboRIO 2. The roboRIO 1 used 6.3V. See :external+wpilib:doc:`docs/controls-overviews/systemcore-info/systemcore-brownouts`.
