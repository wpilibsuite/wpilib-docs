.. include:: <isonum.txt>

# Running your Test Program

## Overview

You should create and download a Test Program as described for your programming language:

:doc:`C++/Java/Python </docs/zero-to-robot/step-4/creating-test-drivetrain-program-cpp-java-python>`

## Tethered Operation

Running your test program while tethered to the Driver Station via ethernet or USB cable will confirm the program was successfully deployed and that the driver station and Systemcore are properly configured.

Systemcore should be powered on and connected to the PC over Ethernet or USB.

## Starting the FIRST Driver Station

.. image:: /docs/software/firstdriverstation/images/driver-station/first-ds-icon.png
    :alt: The Driver Station icon found on the desktop.

The FIRST Driver Station can be launched by double-clicking the icon on the Desktop or by selecting Start->All Programs->FIRST Driver Station.

## Setting Up the Driver Station

.. image:: /docs/software/firstdriverstation/images/driver-station/ds-setup.png
   :alt: The gear icon and Team Number field highlighted in the General section of Settings.
   :width: 480

The DS must be set to your team number in order to connect to your robot. Click the :guilabel:`Settings` tab (gear icon), select :guilabel:`General` and enter your team number in the :guilabel:`Team Number` box. Press Enter or click outside the box for the setting to take effect. You can also use the drop-down to select a robot the DS has discovered on the network.

PCs will typically have the correct network settings for the DS to connect to the robot already, but if not, make sure your Network adapter is set to :external+wpilib:term:`DHCP`.


## Confirm Connectivity

.. image:: images/run-test-program/confirm-connectivity.png
    :alt: The Driver Station status pane with the DS, Radio Ping, Robot Ping, Connection Status and Robot Code indicators green.

In the :external+wpilib:doc:`Status Pane <docs/software/firstdriverstation/first-driver-station-introduction>` of the Driver Station, confirm that the Robot Ping and Connection Status indicators (and Radio Ping, if operating wirelessly) are green.

## Operate the Robot

.. image:: images/run-test-program/run-robot.png
   :alt: Battery voltage (1), status indicators (2), Tele mode (3), Enable (4) and the disable control (5) on the Operation tab.
   :width: 845

Click the Operation tab (rocket icon).

1. Confirm that battery voltage is displayed.
2. Check that the Robot Ping, Connection Status, Robot Code, and Gamepad Connection Status indicators are green.
3. Put the robot in Teleop mode by selecting :guilabel:`Tele` and choose your test program from the :guilabel:`TeleOperated` drop-down.
4. Click Enable. Move the joysticks and observe how the robot responds.
5. Click :guilabel:`Tap To Disable`. The button will return to :guilabel:`Disabled` as shown above.

## Wireless Operation

Before attempting wireless operation, tethered operation should have been confirmed as described in `Tethered Operation`_. Running your test program while connected to the Driver Station via WiFi will confirm that the access point is properly configured.

### Configuring the Access Point

See the article :ref:`Programming your radio <docs/zero-to-robot/step-3/radio-programming:Programming your Radio>` for details on configuring the second VH-109 for use as an access point.

After configuring the access point, connect the driver station via Ethernet to the VH-109 AP radio.

You can now confirm wireless operation using the same steps in **Confirm Connectivity** and **Operate the Robot** above.
