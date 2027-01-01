# CAN Wiring Basics

:external+wpilib:term:`CAN` is a two wire network that is designed to facilitate communication between multiple devices on your robot. It is recommended that CAN on your robot follow a "daisy-chain" topology. This means that the CAN wiring should usually start at your Systemcore and go into and out of each device successively until finally ending at a terminator. If using the :external+wpilib:term:`PDP` or :external+wpilib:term:`PDH`, one bus can terminate at the PD. Any additional buses would need to be terminated with an explicit 120 :math:`\Omega` terminating resistor.

.. note:: For automatic current logging in the Driver Station, connect the CTRE PDP or REV PDH to Systemcore's S0 bus (``CAN_S0``). If you use another bus, you can still read current in robot code with :external+wpilib:doc:`PowerDistribution <docs/software/can-devices/power-distribution-module>`.

.. image:: images/can-wiring-basics/daisychain.png

## Standard Wiring

CAN is generally wired with yellow and green wire with yellow acting as the CAN-High and green as the CAN-Low signals.  Many devices show this yellow and green color scheme to indicate how the wires should be plugged in. Alternate colors may be used to help keep track of multiple Systemcore buses. A good practice is to generally keep one of the colors (such as green for CAN-Low) constant to be able to easily map to the correct device pins.

CAN wiring from the roboRIO to the PCM.

.. image:: /docs/zero-to-robot/step-1/images/how-to-wire-a-simple-robot/pcm-can.jpg

CAN wiring from the PCM to the PDP.

.. image:: /docs/zero-to-robot/step-1/images/how-to-wire-a-simple-robot/pdp-can.jpg

## Termination

If you only use a single CAN bus, it is recommended that the wiring starts at Systemcore and ends at a PD because the CAN network is required to be terminated by 120 :math:`\Omega` resistors and these are built into these two devices. Systemcore has a built-in terminating resistor on each of its CAN buses.  The PDP and PDH ship with the CAN bus terminating resistor jumper in the "ON" position. It is recommended to leave the jumper in this position and place any additional CAN nodes between Systemcore and the PD (leaving the PD as the end of the bus). If you wish to place the PD in the middle of the bus (utilizing both pairs of PD CAN terminals) move the jumper to the "OFF" position and place your own 120 :math:`\Omega` terminating resistor at the end of your CAN bus chain.

If you use more than one Systemcore CAN bus, only one bus can end at the PDP/PDH. Each other bus needs your own 120 :math:`\Omega` terminating resistor at the far end of its chain.

.. warning:: The CAN pins on Systemcore's PWR/BRIDGE port and the S0 port are the same CAN bus. Use only one of the two for CAN. If you connect devices to both, Systemcore and its built-in terminating resistor are in the middle of the bus instead of at the end.
