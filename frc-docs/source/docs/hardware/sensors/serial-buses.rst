.. include:: <isonum.txt>

# Serial Buses

In addition to the :external+wpilib:doc:`digital <docs/hardware/sensors/digital-inputs-hardware>` and :external+wpilib:doc:`analog <docs/hardware/sensors/analog-inputs-hardware>` inputs, Systemcore also offers several methods of serial communication with peripheral devices.

Both the digital and analog inputs are highly limited in the amount of data that can be sent over them.  Serial buses allow users to make use of far more-robust and higher-bandwidth communications protocols with sensors that collect large amounts of data, such as inertial measurement units (IMUs) or 2D LIDAR sensors.

## Types of supported serial buses

Systemcore supports many basic types of serial communications:

- `I2C`_
- `USB Host`_
- `CAN Bus`_


## I2C

.. image:: images/systemcore/roborio-i2c.svg
   :alt: The I2C port on the roboRIO.

.. image:: images/serial-buses/i2c-pinout.png
   :alt: I2C roboRIO port pin specifications.

Systemcore has two I2C ports.  To communicate to peripheral devices over :term:`I2C`, each pin should be wired to its corresponding pin on the device.  I2C allows users to wire a "chain" of slave devices to a single port, so long as those devices have separate IDs set.

## USB Client

One of the USB ports on Systemcore is a USB-C, or USB client port.  This can be connected to devices, such as a Driver Station computer, with a standard USB cable.

## USB Host

.. image:: images/systemcore/roborio-usb-host.svg
   :alt: Location of the two USB ports on the roboRIO at top center.

Four of the USB ports on Systemcore are USB-A, or USB host ports.  These can be connected to devices, such as cameras, sensors, or flash storage for logging, with a standard USB cable.

## CAN Bus

.. image:: images/systemcore/roborio-can.svg
   :alt: Show the location of the CAN bus terminals in the top left corner of the roboRIO.

Systemcore has five CAN buses (S0-S4).  One of the advantages of using the CAN bus protocol is that devices can be daisy-chained, as shown below. If power is removed from any device in the chain, data signals will still be able to reach all devices in the chain.

.. image:: images/serial-buses/can-bus-talon-srx-chain.png
   :alt: A CAN bus topology between motor controllers.

Many sensors use the CAN bus, including IMUs, encoders, distance sensors, color sensors, and the power monitoring built into power distribution devices.  FIRST-compatible CAN sensors are available from many FIRST vendors; see :doc:`/docs/software/can-devices/third-party-devices` for vendors that make CAN devices.

More information about using devices connected to the CAN bus can be found in the article about :external+wpilib:doc:`using can devices <docs/software/can-devices/using-can-devices>`.
