# Connecting to the XRP

Your computer connects to the XRP with Bluetooth. You choose which XRP to use in the simulation GUI, so you don't need to pair the XRP in your computer's Bluetooth settings.

.. note:: This needs version 3.0.0 or later of the XRP firmware. See :ref:`docs/xrp-robot/hardware-and-imaging:Imaging your XRP`.

## Connecting

1. Place the XRP on a flat surface and turn it on. Wait for the green LED to stop blinking.

2. :ref:`Run your XRP program <docs/xrp-robot/programming-xrp:Running an XRP Program>` to open the simulation GUI. Leave the robot disabled.

3. Find the :guilabel:`XRP Bluetooth` window. If it isn't open, click the Bluetooth icon at the right end of the menu bar.

.. image:: images/connecting-to-xrp/xrp-bluetooth-window.png
   :alt: The XRP Bluetooth window in the simulation GUI.

4. Click :guilabel:`Scan`, then select your XRP from the :guilabel:`Device` list. The name starts with ``WPIXRP-``.

5. Click :guilabel:`Connect`. The dot in the menu bar turns from red to green when the XRP is connected.

6. Click :guilabel:`Identify` to check that you connected to the right XRP. Its green LED will flash for 5 seconds.

You can now enable the robot. The simulation GUI remembers your XRP, and connects to it the next time you run a program.

.. note:: If you reconnect while the robot is enabled, the XRP won't move until you disable the robot and enable it again.

## Using More Than One XRP

By default, each XRP has a different name, such as ``WPIXRP-1234-ABCD``. To find the name of an XRP, connect it to a computer with a USB cable, open the ``PICODISK`` drive that appears, and open the ``XRP-Status.txt`` file.

.. warning:: Any computer nearby can connect to an XRP that isn't in use. Check that you selected the right XRP before you enable the robot.

These options help when there are several XRPs in the same room:

- Click :guilabel:`Rename` while connected to give your XRP a name that is easier to recognize. The XRP will restart to apply it.
- Enter a name in :guilabel:`Computer label`, such as ``Table 07``. Other computers that scan will see that your XRP is in use by ``Table 07``.

Only one computer can connect to an XRP at a time. To switch to a different computer, click :guilabel:`Disconnect` on the first one.
