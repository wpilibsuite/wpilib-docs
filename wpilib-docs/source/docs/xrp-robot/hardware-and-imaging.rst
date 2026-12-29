#  XRP Hardware, Assembly, and Imaging

To get started with the XRP, you will need to have the necessary hardware.

1. XRP Kit [from SparkFun](https://www.sparkfun.com/experiential-robotics-platform-xrp-kit.html) or [from DigiKey](https://www.digikey.com/en/products/detail/sparkfun-electronics/28009/26266382) - Available at a discount for educational institutions or FIRST teams. See individual vendors for details.
2. [USB-C cable](https://www.amazon.com/dp/B01GGKYN0A). Beta versions of XRP use a [Micro-USB cable](https://www.amazon.com/dp/B07232M876) - Ensure that this is a data cable
3. [4 AA batteries](https://www.amazon.com/gp/product/B07TW9T8JW/) - Rechargeable ([example](https://www.amazon.com/AmazonBasics-AA-High-Capacity-Rechargeable-4-Pack/dp/B081FF82RK)) is best (don't forget the charger)

## Assembly

.. note::

   See the assembly instructions on the [XRP User Guide](https://xrpusersguide.readthedocs.io/en/latest/course/building.html).

   You should follow the instructions up to and including the point where the XRP arm is mounted to the servo.

## Imaging your XRP

The XRP uses a Raspberry Pi Pico W as its main processor. A special firmware will need to be installed so that the robot operates properly.

### Download

There are different firmware versions for each version of the XRP robot. Use [this link](https://docs.sparkfun.com/SparkFun_XRP_Controller/introduction/) to identify which one you have.

.. important:: WPILib 2027 needs version 3.0.0 or later of the XRP firmware, which connects to your computer with Bluetooth. Earlier versions connect with WiFi and don't work with WPILib 2027.

The XRP firmware must be downloaded and written to the Pico W. Click on ``Assets`` at the bottom of the description to see the available image files:

[XRP-WPILib Firmware](https://github.com/wpilibsuite/xrp-wpilib-firmware/releases)

Beta versions of the XRP have 'Beta' in the name of the file. V1 releases do not. If you choose the wrong one it will simply not be installed, just return and download the correct one.

If the file you downloaded is a ``.zip`` file, extract the ``.uf2`` file from it.

### Imaging

To image the XRP, perform the following steps:

1. Plug the XRP into your computer with a USB cable. You should see a red power LED that lights up.

2. While holding the ``BOOTSEL`` button (the white button on the green Pico W, near the USB connector), quickly press the reset button (circled below), and then release the ``BOOTSEL`` button.

.. image:: images/hardware-and-imaging/xrp-reset-button.png
   :alt: XRP Reset button

3. The board will temporarily disconnect from your computer, and then reconnect as a USB storage device named ``RPI-RP2``.

4. Drag the ``.uf2`` firmware file into the ``RPI-RP2`` drive, and it will automatically update the firmware.

5. Once complete, the ``RPI-RP2`` USB storage device will disconnect. At this point, you can disconnect the XRP board from your computer and run it off battery power.

### First Boot

Perform the following steps to get your XRP ready for use:

1. Ensure that you have 4 AA batteries installed

2. Turn the XRP on by sliding the power switch (circled below) on the XRP board to the on position. A red power LED will turn on.

.. image:: images/hardware-and-imaging/xrp-power-switch.png
   :alt: XRP Power switch

3. Wait for the green LED to stop blinking. The XRP is now ready for a computer to connect.

To check that your computer can connect to the XRP, create and run an :doc:`XRP program <programming-xrp>`, then follow the steps in :doc:`connecting-to-xrp`.
