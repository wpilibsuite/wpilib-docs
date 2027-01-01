.. include:: <isonum.txt>

# Status Light Quick Reference

Many of the components of the robot control system have indicator lights that can be used to quickly diagnose problems with your robot. This guide shows each of the hardware components and describes the meaning of the indicators. Photos and information from various sources, including Limelight and Cross the Road Electronics.

A compact and printable `Status Light Quick Reference <https://wpilib.org/s/Status-Light-Reference.pdf>`_ is available.

## Robot Signal Light (RSL)

.. image:: images/status-lights/rsl.svg
  :alt: Robot Signal Light with wiring.
  :width: 400

+----------+-------------------------------------------------------------------------+
| Solid ON | Robot On and Disabled                                                   |
+----------+-------------------------------------------------------------------------+
| Blinking | Robot On and Enabled                                                    |
+----------+-------------------------------------------------------------------------+
| Off      | Robot Off, Systemcore booting or not powered, or RSL not wired properly |
+----------+-------------------------------------------------------------------------+

## Systemcore

.. image:: images/status-lights/systemcore-status-lights.svg
  :alt: Systemcore status lights highlighted.
  :width: 600

Systemcore has three status LEDs next to its display.

+------------+------------------------+------------------------------------------------------------------------------------------------+
| **Power**  | Solid Green            | Power is good                                                                                  |
|            +------------------------+------------------------------------------------------------------------------------------------+
|            | Off                    | No power or reverse polarity                                                                   |
+------------+------------------------+------------------------------------------------------------------------------------------------+
| **Mode**   | Mode LED is same as RSL, see :ref:`RSL info <docs/hardware/hardware-basics/status-lights-ref:Robot Signal Light (RSL)>` |
+------------+------------------------+------------------------------------------------------------------------------------------------+
| **Status** | Solid Red              | Uncleared hardware fault                                                                       |
|            +------------------------+------------------------------------------------------------------------------------------------+
|            | Blinking Red (50 ms)   | Brownout protection tripped (outputs disabled)                                                 |
|            +------------------------+------------------------------------------------------------------------------------------------+
|            | Blinking Red (100 ms)  | CAN bus fault (check CAN bus health on the display)                                            |
|            +------------------------+------------------------------------------------------------------------------------------------+
|            | Red Blinks, 1 s Pauses | Display hardware fault                                                                         |
|            +------------------------+------------------------------------------------------------------------------------------------+
|            | Off                    | No faults                                                                                      |
+------------+------------------------+------------------------------------------------------------------------------------------------+

### Systemcore Display

.. image:: images/status-lights/systemcore-display-wifi-password.svg
  :alt: The Systemcore display showing battery voltage, Wi-Fi password, three IP addresses, CAN status, IO status and three heartbeat squares.
  :width: 408

.. list-table::
   :header-rows: 1
   :widths: 15 85

   * - Line
     - What it shows
   * - ``12.3V``
     - Input voltage
   * - ``P:a1b2c3d4``
     - ``P:`` followed by the Wi-Fi password, ``a1b2c3d4`` in this example. After you set your own Wi-Fi password, this shows the team number instead.
   * - ``WiFi``
     - IP address of Systemcore's own Wi-Fi network
   * - ``Eth``
     - IP address of the Ethernet port, such as ``10.TE.AM.2`` when connected to the robot radio. Shows ``...`` when nothing is connected.
   * - ``USB0``
     - IP addresses of the USB-C LINK port. The display alternates between ``172.26.0.1`` (for Windows) and ``172.27.0.1`` (for Linux and macOS), even when no computer is connected.
   * - ``CAN``
     - ``OK``, or ``X`` if any CAN bus has a fault. The squares are buses S0-S4, from left to right. Each square blinks unless its bus has a fault.
   * - ``IO``
     - ``OK``, or ``X`` if any Smart I/O or I2C port has a fault. The marks are Smart I/O ports 0-5, from left to right, and show the state of each port in real time. A flat line is low (0) and a raised block is high (1).
   * - Right side
     - Three heartbeats, which should blink continuously. If they don't, reboot Systemcore. If it keeps happening, collect a :external+wpilib:ref:`Support Bundle <docs/software/systemcore-info/systemcore-web-dashboard:Support Bundle>` and report it to [Limelight](https://limelightvision.io/pages/contact-us).

These examples show how the display changes:

.. list-table::
   :widths: 45 55

   * - .. image:: images/status-lights/systemcore-display.svg
          :alt: The Systemcore display with a team number in place of the Wi-Fi password.
          :width: 272
     - **Wi-Fi password set:** The top line shows the team number, ``01234`` in this example.
   * - .. image:: images/status-lights/systemcore-display-can-fault.svg
          :alt: The Systemcore display with an X on the CAN line and the second CAN square different from the others.
          :width: 272
     - **CAN bus fault:** ``CAN`` shows ``X``, and the square for bus S1 has stopped blinking.
   * - .. image:: images/status-lights/systemcore-display-io-fault.svg
          :alt: The Systemcore display with an X on the IO line.
          :width: 272
     - **IO fault:** ``IO`` shows ``X``. The marks still show whether each port is low or high, not which port has the fault.
   * - .. image:: images/status-lights/systemcore-display-io-high.svg
          :alt: The Systemcore display with OK on the IO line and the fourth IO mark raised.
          :width: 272
     - **IO port high:** Smart I/O port 3 is high and the other ports are low.

## Vivid-Hosting VH-109 Radio

.. image:: images/status-lights/radio-lights.png
  :alt: The 5 lights positioned on the top side of the radio.
  :width: 600

[VH-109 Status Lights](https://frc-radio.vivid-hosting.net/overview/led-status-indications)

+----------+----------------+------------------------------+
| Power    | Green          | On or Powering up            |
|          +----------------+------------------------------+
|          | Off            | No Power                     |
+----------+----------------+------------------------------+
| System   | Solid Green    | Able to ping the field       |
| Status   +----------------+------------------------------+
|          | Blinking (1Hz) | Unable to ping the field     |
|          +----------------+------------------------------+
|          | Blinking (20Hz)| Firmware being flashed       |
|          +----------------+------------------------------+
|          | Blinking (50Hz)| Performing "first boot"      |
|          +----------------+------------------------------+
|          | Off            | Booting Up                   |
+----------+----------------+------------------------------+
| 2.4 GHz  | Solid Green    | Wifi available               |
|          +----------------+------------------------------+
|          | Blinking (20Hz)| Battery detected,            |
|          | Sys Blinking   | Wireless is disabled         |
+----------+----------------+------------------------------+
| 6 GHz    | Solid Blue     | 6 GHz connection made        |
|          +----------------+------------------------------+
|          | Blinking (20Hz)| Battery detected,            |
|          | Sys Blinking   | Wireless is disabled         |
+----------+----------------+------------------------------+

## Power Distribution Panel

.. image:: images/status-lights/pdp-status-lights.svg
  :alt: The location of the "STAT" and "COMM" lights on the PDP.
  :width: 600

### PDP Status/Comm LEDs

+--------+--------------------------+---------------------------+
| LED    | Strobe                   | Slow                      |
+========+==========================+===========================+
| Green  | No Fault - Robot Enabled | No Fault - Robot Disabled |
+--------+--------------------------+---------------------------+
| Orange | NA                       | Sticky Fault              |
+--------+--------------------------+---------------------------+
| Red    | NA                       | No CAN Comm               |
+--------+--------------------------+---------------------------+

.. tip:: If a PDP LED is showing more than one color, see the PDP LED special states table below. For more information on resolving PDP faults see the PDP User Manual.

.. note:: Note that the No :external+wpilib:term:`CAN` Comm fault will occur if the PDP cannot communicate with Systemcore via CAN Bus.

### PDP Special States

+--------------+------------------------------+
| LED Colors   | Problem                      |
+==============+==============================+
| Red/Orange   | Damaged Hardware             |
+--------------+------------------------------+
| Green/Orange | In Bootloader                |
+--------------+------------------------------+
| No LED       | No Power/ Incorrect Polarity |
+--------------+------------------------------+

## Power Distribution Hub

.. image:: images/status-lights/power-distribution-hub.png
  :alt: REV Power Distribution Hub with Status LED, and Channel LEDs Highlighted
  :width: 400

.. note:: These led patterns only apply to firmware version 21.1.7 and later

## PDH Status LED

+-------------------------+--------------------------------------------------------+
| LED Color               | Status                                                 |
+=========================+========================================================+
| Blue Solid              | Device on but no communication established             |
+-------------------------+--------------------------------------------------------+
| Green Solid             | Main Communication with Systemcore established         |
+-------------------------+--------------------------------------------------------+
| Magenta Blinking        | Keep Alive Timeout                                     |
+-------------------------+--------------------------------------------------------+
| Solid Cyan              | Secondary Heartbeat (Connected to REV Hardware Client) |
+-------------------------+--------------------------------------------------------+
| Orange/Blue Blinking    | Low Battery                                            |
+-------------------------+--------------------------------------------------------+
| Orange/Yellow Blinking  | CAN Fault                                              |
+-------------------------+--------------------------------------------------------+
| Orange/Cyan Blinking    | Hardware Fault                                         |
+-------------------------+--------------------------------------------------------+
| Orange/Red Blinking     | Fail Safe                                              |
+-------------------------+--------------------------------------------------------+
| Orange/Magenta Blinking | Device Over Current                                    |
+-------------------------+--------------------------------------------------------+

### Channel LEDs

+--------------+----------------------------------------------------------------------------------------------------------+
| LED Color    | Status                                                                                                   |
+==============+==========================================================================================================+
| Off          | Channel has voltage and is operating as expected                                                         |
+--------------+----------------------------------------------------------------------------------------------------------+
| Red Solid    | Channel has NO voltage and there is an active fault. Check for tripped or missing circuit breaker / fuse |
+--------------+----------------------------------------------------------------------------------------------------------+
| Red Blinking | Sticky fault on the channel. Check for tripped circuit breaker / fuse.                                   |
+--------------+----------------------------------------------------------------------------------------------------------+

## Voltage Regulator Module

.. image:: images/status-lights/vrm-status-lights.svg
  :alt: Highlights the position of the 12V and 5V status lights.
  :width: 400

The status LEDs on the VRM indicate the state of the two power supplies. If the supply is functioning properly the LED should be lit bright green. If the LED is not lit or is dim, the output may be shorted or drawing too much current.

## Pneumatics Control Module (PCM)

.. image:: images/status-lights/pcm-status-lights.svg
  :alt: Highlights both the "Status" and "Comp" lights in the middle and the individual channel lights on the sides.
  :width: 400

### PCM Status LED

+--------+---------------+-------------------------------+------------------+
| LED    | Strobe        | Slow                          | Long             |
+========+===============+===============================+==================+
| Green  | No Fault      | Sticky Fault                  | NA               |
|        | Robot Enabled |                               |                  |
+--------+---------------+-------------------------------+------------------+
| Orange | NA            | Sticky Fault                  | NA               |
+--------+---------------+-------------------------------+------------------+
| Red    | NA            | No CAN Comm or Solenoid Fault | Compressor Fault |
|        |               | (Blinks Solenoid Index)       |                  |
+--------+---------------+-------------------------------+------------------+

.. tip:: If a PCM LED is showing more than one color, see the PCM LED special states table below. For more information on resolving PCM faults see the PCM User Manual.

.. note:: Note that the No CAN Comm fault will occur if the device cannot communicate with any other device, if the PCM and PDP can communicate with each other, but not Systemcore.

### PCM LED Special States Table

+--------------+-----------------------------+
| LED          | Problems                    |
+==============+=============================+
| Red/Orange   | Damaged Hardware            |
+--------------+-----------------------------+
| Green/Orange | In Bootloader               |
+--------------+-----------------------------+
| No LED       | No Power/Incorrect Polarity |
+--------------+-----------------------------+

### PCM Comp LED

This is the Compressor LED. This LED is green when the compressor output is active (compressor is currently on) and off when the compressor output is not active.

### PCM Solenoid Channel LEDs

These LEDs are lit red if the Solenoid channel is enabled and not lit if it is disabled.

## Pneumatic Hub

.. image:: images/status-lights/pneumatic-hub.png
  :alt: REV Pneumatic Hub with Status LED, Compressor LED, and Solenoid LEDs highlighted
  :width: 400

.. note:: These led patterns only apply to firmware version 21.1.7 and later

### Pneumatic Hub Status LED

+-------------------------+--------------------------------------------------+
| LED Color               | Status                                           |
+=========================+==================================================+
| Blue Solid              | Device on but no communication established       |
+-------------------------+--------------------------------------------------+
| Green Solid             | Main Communication established                   |
+-------------------------+--------------------------------------------------+
| Magenta Blinking        | Keep Alive Timeout                               |
+-------------------------+--------------------------------------------------+
| Solid Cyan              | Secondary Heartbeat (connected to REV HW Client) |
+-------------------------+--------------------------------------------------+
| Orange/Blue Blinking    | Hardware Fault                                   |
+-------------------------+--------------------------------------------------+
| Orange/Yellow Blinking  | CAN Fault                                        |
+-------------------------+--------------------------------------------------+
| Orange/Red Blinking     | Fail Safe                                        |
+-------------------------+--------------------------------------------------+
| Orange/Magenta Blinking | Device Over Current                              |
+-------------------------+--------------------------------------------------+
| Orange/Green Blinking   | Compressor Over Current                          |
+-------------------------+--------------------------------------------------+

### Compressor LED

+-------------+----------------+
| LED Color   | Status         |
+=============+================+
| Green Solid | Compressor On  |
+-------------+----------------+
| Black Solid | Compressor Off |
+-------------+----------------+

### Solenoid LEDs

+-------------+--------------+
| LED Color   | Status       |
+=============+==============+
| Green Solid | Solenoid On  |
+-------------+--------------+
| Black Solid | Solenoid Off |
+-------------+--------------+

## Talon SRX & Victor SPX Motor Controllers

.. image:: images/status-lights/talon-srx-status-lights.png
  :alt: Status LEDs on either side of the center of the Talon SRX.
  :width: 600

These motor controllers use Phoenix 5. For the most up-to-date information, see the `CTRE Phoenix 5 Documentation <https://v5.docs.ctr-electronics.com/en/stable/ch13_MC.html>`__.


### Talon SRX/Victor SPX Status LEDs During Normal Operation

+------------------------------+----------------+--------------------------------------------+
| LEDs                         | Colors         | Device State                               |
+==============================+================+============================================+
| Both                         | Blinking Green | Forward throttle is applied.               |
|                              |                | Blink rate is proportional to Duty Cycle.  |
+------------------------------+----------------+--------------------------------------------+
| Both                         | Blinking Red   | Reverse throttle is applied.               |
|                              |                | Blink rate is proportional to Duty Cycle.  |
+------------------------------+----------------+--------------------------------------------+
| None                         | None           | No power is being applied                  |
+------------------------------+----------------+--------------------------------------------+
| LEDs Alternate               | Off/Orange     | CAN bus detected, robot disabled           |
+------------------------------+----------------+--------------------------------------------+
| LEDs Alternate               | Off/Slow Red   | CAN bus/PWM is not detected                |
+------------------------------+----------------+--------------------------------------------+
| LEDs Alternate               | Off/Fast Red   | Fault Detected                             |
+------------------------------+----------------+--------------------------------------------+
| LEDs Alternate               | Red/Orange     | Damaged Hardware                           |
+------------------------------+----------------+--------------------------------------------+
| LEDs Strobe towards (M-)     | Off/Red        | Forward Limit Switch or Forward Soft Limit |
+------------------------------+----------------+--------------------------------------------+
| LEDs Strobe towards (M+)     | Off/Red        | Reverse Limit Switch or Reverse Soft Limit |
+------------------------------+----------------+--------------------------------------------+
| LED1 Only (closest to M+/V+) | Green/Orange   | In Boot-loader                             |
+------------------------------+----------------+--------------------------------------------+

### Talon SRX/Victor SPX Status LEDs During Calibration

+------------------------+------------------------+
| Status LEDs Blink Code | Device State           |
+========================+========================+
| Flashing Red/Green     | Calibration Mode       |
+------------------------+------------------------+
| Blinking Green         | Successful Calibration |
+------------------------+------------------------+
| Blinking Red           | Failed Calibration     |
+------------------------+------------------------+

### Talon SRX/Victor SPX B/C CAL Blink Codes

+----------------------+--------------+
| B/C CAL Button Color | Device State |
+======================+==============+
| Solid Red            | Brake Mode   |
+----------------------+--------------+
| Off                  | Coast Mode   |
+----------------------+--------------+

## Talon FX and Talon FXS Motor Controllers

The Talon FX and Talon FXS use Phoenix 6 and share the same status LEDs, except where noted. For the most up-to-date information, see the CTRE Phoenix 6 Documentation for the `Talon FX <https://v6.docs.ctr-electronics.com/en/stable/docs/hardware-reference/talonfx/index.html#status-light-reference>`__ and `Talon FXS <https://v6.docs.ctr-electronics.com/en/stable/docs/hardware-reference/talonfxs/index.html#status-light-reference>`__.


### Talon FX/FXS Status LEDs

+------------------------------+---------------------------------------------------------+
| LED State                    | Meaning                                                 |
+==============================+=========================================================+
| LEDs Off                     | No Power                                                |
+------------------------------+---------------------------------------------------------+
| Blinking Alternating Red     | No valid CAN/PWM signal                                 |
+------------------------------+---------------------------------------------------------+
| Blinking Alternating Orange  | CAN detected but no Phoenix running                     |
+------------------------------+---------------------------------------------------------+
| Blinking Simultaneous Orange | Valid CAN signal, device disabled                       |
+------------------------------+---------------------------------------------------------+
| Both Solid Orange            | Enabled with neutral output                             |
+------------------------------+---------------------------------------------------------+
| Blinking Simultaneous Red    | Driving in reverse                                      |
+------------------------------+---------------------------------------------------------+
| Blinking Simultaneous Green  | Driving forward                                         |
+------------------------------+---------------------------------------------------------+
| Offset Alternating Red/Off   | Device limit reached                                    |
+------------------------------+---------------------------------------------------------+
| Offset Orange/Off            | Thermal cutoff                                          |
+------------------------------+---------------------------------------------------------+
| Alternate Red/Green          | Pro-only command while unlicensed                       |
+------------------------------+---------------------------------------------------------+
| Alternate Orange/Green       | No motor selected in motor arrangement (Talon FXS only) |
+------------------------------+---------------------------------------------------------+
| Alternate Red/Orange         | Damaged Hardware                                        |
+------------------------------+---------------------------------------------------------+
| Single LED alternates        | Device in bootloader                                    |
| Green/Orange                 |                                                         |
+------------------------------+---------------------------------------------------------+

### Talon FX B/C CAL Blink Codes

+----------------------+--------------+
| B/C CAL Button Color | Device State |
+======================+==============+
| Solid Red            | Brake Mode   |
+----------------------+--------------+
| Off                  | Coast Mode   |
+----------------------+--------------+

## SPARK-MAX Motor Controller

.. image:: images/status-lights/sparkMAXLight.png
  :alt: Table listing the SPARKMAX blink codes.

## SPARK Flex Motor Controller

The SPARK Flex status LED is visible through the frosted plastic near the USB port. For the most up-to-date information, see the [SPARK Flex Status LED Patterns](https://docs.revrobotics.com/brushless/spark-flex/status-led).

+--------------------------------------------+---------------------------+
| State                                      | Color/Pattern             |
+============================================+===========================+
| Brushed, Brake, No Signal                  | Blue Blink                |
+--------------------------------------------+---------------------------+
| Brushed, Brake, Valid Signal               | Blue Solid                |
+--------------------------------------------+---------------------------+
| Brushed, Coast, No Signal                  | Yellow Blink              |
+--------------------------------------------+---------------------------+
| Brushed, Coast, Valid Signal               | Yellow Solid              |
+--------------------------------------------+---------------------------+
| Brushless, Brake, No Signal                | Cyan Blink                |
+--------------------------------------------+---------------------------+
| Brushless, Brake, Valid Signal             | Cyan Solid                |
+--------------------------------------------+---------------------------+
| Brushless, Coast, No Signal                | Magenta Blink             |
+--------------------------------------------+---------------------------+
| Brushless, Coast, Valid Signal             | Magenta Solid             |
+--------------------------------------------+---------------------------+
| Partial Forward                            | Green Blink               |
+--------------------------------------------+---------------------------+
| Full Forward                               | Green Solid               |
+--------------------------------------------+---------------------------+
| Partial Reverse                            | Red Blink                 |
+--------------------------------------------+---------------------------+
| Full Reverse                               | Red Solid                 |
+--------------------------------------------+---------------------------+
| Forward Limit                              | Green/White Blink         |
+--------------------------------------------+---------------------------+
| Reverse Limit                              | Red/White Blink           |
+--------------------------------------------+---------------------------+
| Device Identify                            | White/Magenta Fast Blink  |
+--------------------------------------------+---------------------------+
| CAN Bootloader Firmware Updating           | White/Yellow Blink        |
+--------------------------------------------+---------------------------+
| CAN Bootloader Firmware Retry              | White/Blue Blink          |
+--------------------------------------------+---------------------------+
| USB DFU, Recovery Mode or Corrupt Firmware | Dark (LED off)            |
+--------------------------------------------+---------------------------+
| 12V Missing (powered only by USB)          | Orange/Blue Slow Blink    |
+--------------------------------------------+---------------------------+
| Sensor Fault                               | Orange/Magenta Slow Blink |
+--------------------------------------------+---------------------------+
| Gate Driver Fault                          | Orange/Cyan Slow Blink    |
+--------------------------------------------+---------------------------+
| CAN Fault                                  | Orange/Yellow Slow Blink  |
+--------------------------------------------+---------------------------+
| Temperature Cutoff Fault                   | Orange/Green Slow Blink   |
+--------------------------------------------+---------------------------+

## REV Robotics SPARK

.. image:: images/status-lights/sparkLight.png
  :alt: Table of the SPARK blink codes.

## SPARK Lite Motor Controller

.. todo:: Verify the SPARK Lite status LED patterns once REV publishes them.

The SPARK Lite is expected to use the same status LED patterns as the SPARK MAX.

.. image:: images/status-lights/sparkMAXLight.png
  :alt: Table listing the SPARKMAX blink codes.

## Venom Motor Controller

.. image:: images/status-lights/venom.png
  :alt: The LED blink codes for the Venom.

## Koors40 Motor Controller

.. todo:: Verify the Koors40 CAN status LEDs once AndyMark documents them.

The table below is for the PWM-only Koors40. The Koors40 CAN is expected to use the same status LEDs. For the most up-to-date information, see the LED Status Indicators section of the [Koors40 documentation](https://docs.andymark.com/frc-electronics/koors40-brushed-speed-controller/pwm-only-am-5600).

+---------------------------+-----------------------------------------------------------+
| LED State                 | Meaning                                                   |
+===========================+===========================================================+
| Blinking Blue             | Brake mode, no valid signal                               |
+---------------------------+-----------------------------------------------------------+
| Solid Blue                | Brake mode, valid neutral signal                          |
+---------------------------+-----------------------------------------------------------+
| Blinking Yellow           | Coast mode, no valid signal                               |
+---------------------------+-----------------------------------------------------------+
| Solid Yellow              | Coast mode, valid neutral signal                          |
+---------------------------+-----------------------------------------------------------+
| Blinking Green            | Partial forward                                           |
+---------------------------+-----------------------------------------------------------+
| Fast Blinking Green       | Full forward                                              |
+---------------------------+-----------------------------------------------------------+
| Blinking Red              | Partial reverse                                           |
+---------------------------+-----------------------------------------------------------+
| Fast Blinking Red         | Full reverse                                              |
+---------------------------+-----------------------------------------------------------+
| Slow Blinking Orange/Cyan | Gate driver fault, no power, or thermal shutdown (100 °C) |
+---------------------------+-----------------------------------------------------------+
| Blinking Red/Orange       | Overcurrent fault (over 65 A for 3 s)                     |
+---------------------------+-----------------------------------------------------------+

## Thrifty Nova and Thrifty Power Hub

The Thrifty Nova and Thrifty Power Hub use the same status LEDs. For the most up-to-date information, see the [Thrifty Nova LED Color Codes](https://docs.thethriftybot.com/thrifty-nova/electrical-resources/led-color-codes).

+------------+--------------------------------+-------------------------------------------------------------------------------+
| Color      | Pattern                        | Meaning                                                                       |
+============+================================+===============================================================================+
| Red        | Alternating sides, 1 Hz        | Fatal fault: hardware fault detected                                          |
+------------+--------------------------------+-------------------------------------------------------------------------------+
| Blue       | Synchronous flashing, 5 Hz     | Safety fault: missing or disconnected encoder                                 |
+------------+--------------------------------+-------------------------------------------------------------------------------+
| Red/Yellow | Alternating sides, 1 Hz        | Comms fault: no CAN data detected                                             |
+------------+--------------------------------+-------------------------------------------------------------------------------+
| Yellow     | Solid                          | Idle: CAN detected but no active control                                      |
+------------+--------------------------------+-------------------------------------------------------------------------------+
| Yellow     | Alternating sides, 1 Hz        | Idle: active control but 0% power, or invalid control type                    |
+------------+--------------------------------+-------------------------------------------------------------------------------+
| Green      | Synchronous flashing, variable | Running forward (flashes faster as power increases; solid near full speed)    |
+------------+--------------------------------+-------------------------------------------------------------------------------+
| Red        | Synchronous flashing, variable | Running in reverse (flashes faster as power increases; solid near full speed) |
+------------+--------------------------------+-------------------------------------------------------------------------------+
| Orange     | Synchronous flashing, 5 Hz     | Severe over-temperature: above 90 °C                                          |
+------------+--------------------------------+-------------------------------------------------------------------------------+
| Orange     | Synchronous flashing, 20 Hz    | Moderate over-temperature: above 75 °C                                        |
+------------+--------------------------------+-------------------------------------------------------------------------------+

## REV Robotics Servo Power Module

.. image:: images/status-lights/rev-robotics-servo-power-module.png
  :alt: One power LED and a status LED for each channel all down the center.
  :width: 400

### Status LEDs

Each channel has a corresponding status LED that will indicate the sensed state of the connected :external+wpilib:term:`PWM` signal. The table below describes each state's corresponding LED pattern.

+-----------------------+----------------+
| State                 | Pattern        |
+=======================+================+
| No Signal             | Blinking Amber |
+-----------------------+----------------+
| Left/Reverse Signal   | Solid Red      |
+-----------------------+----------------+
| Center/Neutral Signal | Solid Amber    |
+-----------------------+----------------+
| Right/Forward Signal  | Solid Green    |
+-----------------------+----------------+

- 6V Power LED off, dim, or flickering with power applied = Over-current shutdown

## REV Robotics Servo Hub

[REV Servo Hub Status LED Patterns](https://docs.revrobotics.com/rev-crossover-products/servo/servo-hub/servo-hub-status-led-patterns)

### General Status LED

+-------------------------+----------------------------------------------------------------+
| LED Color               | Status                                                         |
+=========================+================================================================+
| Magenta Blinking        | Powered on but not connected to a controller or                |
|                         | the REV Hardware Client                                        |
+-------------------------+----------------------------------------------------------------+
| Blue Solid              | Connected to REV Hardware Client                               |
+-------------------------+----------------------------------------------------------------+
| Solid Cyan              | Connected to Systemcore or CAN controller                      |
+-------------------------+----------------------------------------------------------------+
| Green Solid             | Connected to a Control Hub or RS-485 controller                |
+-------------------------+----------------------------------------------------------------+
| Orange/Cyan Blinking    | Battery voltage is lower than 5.5V                             |
+-------------------------+----------------------------------------------------------------+
| Orange/Yellow Blinking  | CAN fault detected                                             |
+-------------------------+----------------------------------------------------------------+
| Orange/Magenta Blinking | Overcurrent fault                                              |
+-------------------------+----------------------------------------------------------------+

## CANCoder Encoder

.. image:: images/status-lights/cancoder-status-lights.png
  :alt: LED at the top of the encoder.
  :width: 400

+---------------------+-----------------+------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+
| LED Color           | LED Brightness  | CAN Bus detection                  | Magnet Field Strength                                                 | Description                                                     |
+=====================+=================+====================================+=======================================================================+=================================================================+
| Off                 | Off             |                                    |                                                                       | CANCoder is not powered                                         |
+---------------------+-----------------+------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+
| Yellow/Green        | Bright          |                                    |                                                                       | Device is in boot-loader. See user manual for more information. |
+---------------------+-----------------+------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+
| Slow Red Blink      | Bright          | CAN bus has been lost              |                                                                       |                                                                 |
+---------------------+-----------------+------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+
| Rapid Red Blink     | Dim             | CAN bus never detected since boot  | Magnet is out of range (<25mT or >135mT)                              |                                                                 |
+---------------------+                 +                                    +-----------------------------------------------------------------------+-----------------------------------------------------------------+
| Rapid Yellow Blink  |                 |                                    | Magnet in range with slightly reduced accuracy (25-45mT or 75-135mT)  |                                                                 |
+---------------------+                 +                                    +-----------------------------------------------------------------------+-----------------------------------------------------------------+
| Rapid Green Blink   |                 |                                    | Magnet in range (between 45mT - 75mT)                                 |                                                                 |
+---------------------+-----------------+------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+
| Rapid Red Blink     | Bright          | CAN bus present                    | Magnet is out of range (<25mT or >135mT)                              |                                                                 |
+---------------------+                 +                                    +-----------------------------------------------------------------------+-----------------------------------------------------------------+
| Rapid Yellow Blink  |                 |                                    | Magnet in range with slightly reduced accuracy (25-45mT or 75-135mT)  |                                                                 |
+---------------------+                 +                                    +-----------------------------------------------------------------------+-----------------------------------------------------------------+
| Rapid Green Blink   |                 |                                    | Magnet in range (between 45mT - 75mT)                                 |                                                                 |
+---------------------+-----------------+------------------------------------+-----------------------------------------------------------------------+-----------------------------------------------------------------+

## CANivore

.. image:: images/status-lights/canivore-status-light.png
  :alt: Table showing canivore status lights
