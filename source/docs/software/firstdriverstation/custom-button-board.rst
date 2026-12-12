# Build a USB Button Board

The DsButtonBoard firmware turns a Raspberry Pi Pico or Pico 2 into a USB joystick with up to 23 buttons and an analog trigger. Use the prebuilt firmware to make a control panel with your own switches and labels. This board replaces the TI LaunchPad used for custom controls with the legacy NI Driver Station.

## Wire the Board

Use a Raspberry Pi Pico (RP2040) or Pico 2 (RP2350), a USB data cable, and one or more normally open switches. The firmware targets the non-wireless versions of these boards.

### Switch Inputs

With the board unplugged, connect one terminal of each switch to a GPIO from the table and the other terminal to GND. For example, connect a switch between GP2 (header pin 4) and GND (header pin 3). The firmware enables an internal pull-up on each input, so closing the switch registers a press. You can share a GND connection among the switches and leave unused inputs open. The header pin numbers are the same on both boards. [Raspberry Pi pinout](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html#non-wireless-board-layout)

The prebuilt firmware numbers buttons from 0 to 22 in the Driver Station and WPILib. For example, read the switch on GP2 with ``getRawButton(0)`` in Java or ``GetRawButton(0)`` in C++.

.. list-table::
   :header-rows: 1

   * - GPIO
     - Header Pin
     - Raw Button Index
     - Default Control
   * - GP2
     - 4
     - 0
     - South (A)
   * - GP3
     - 5
     - 1
     - East (B)
   * - GP4
     - 6
     - 2
     - West (X)
   * - GP5
     - 7
     - 3
     - North (Y)
   * - GP6
     - 9
     - 4
     - Left stick click
   * - GP7
     - 10
     - 5
     - Right stick click
   * - GP8
     - 11
     - 6
     - Left bumper
   * - GP9
     - 12
     - 7
     - Right bumper
   * - GP10
     - 14
     - 8
     - Left digital trigger
   * - GP11
     - 15
     - 9
     - Right digital trigger
   * - GP12
     - 16
     - 10
     - Left upper paddle
   * - GP13
     - 17
     - 11
     - Right upper paddle
   * - GP14
     - 19
     - 12
     - Start
   * - GP15
     - 20
     - 13
     - Back
   * - GP16
     - 21
     - 14
     - Guide
   * - GP17
     - 22
     - 15
     - Share
   * - GP18
     - 24
     - 16
     - Left lower paddle
   * - GP19
     - 25
     - 17
     - Right lower paddle
   * - GP20
     - 26
     - 18
     - Left touchpad click
   * - GP21
     - 27
     - 19
     - Right touchpad click
   * - GP22
     - 29
     - 20
     - Power
   * - GP27
     - 32
     - 21
     - Misc 1
   * - GP28
     - 34
     - 22
     - Misc 2

### Optional Analog Trigger

With the board unplugged, connect the outer terminals of a 10 kΩ linear potentiometer to **3V3(OUT)** (pin 36) and **AGND** (pin 33). Connect the wiper to **GP26** (pin 31). The firmware reports 0 V as released and 3.3 V as fully pressed on the left analog trigger. Leave GP26 open if you only need switch inputs. The internal pull-down keeps the trigger released.

### Optional Status LEDs

- **GP0 (pin 1)** drives the correct-slot LED at 3.3 V when lit. Connect GP0 to the LED's anode through a series resistor (for example, 470 ohms) and connect the cathode to GND.
- **GP1 (pin 2)** sends data to a WS2812 RGB LED in GRB order. Connect it to the LED's ``DIN`` input. Power the LED from a supply rated for it and connect the LED's ground, the supply ground, and the Pico's GND together. For a 5 V LED, use a 3.3 V to 5 V logic level shifter on the data line. The LED shows the joystick color sent by the Driver Station. [Level-shifting wiring example](https://learn.adafruit.com/neopixel-levelshifter/shifting-levels)

The Pico's onboard LED stays on for five seconds and off for one second while the firmware is running.

## Install or Update the Firmware

Download the ``.uf2`` file for your board from the **Assets** section of the [latest button board release](https://github.com/wpilibsuite/DsButtonBoard/releases/latest).

.. list-table::
   :header-rows: 1

   * - Board
     - Firmware File
     - BOOTSEL Drive
   * - Raspberry Pi Pico (RP2040)
     - ``pico-controller-pico1.uf2``
     - ``RPI-RP2``
   * - Raspberry Pi Pico 2 (RP2350)
     - ``pico-controller-pico2.uf2``
     - ``RP2350``

1. Unplug the board. Hold down :guilabel:`BOOTSEL` while connecting it to the Driver Station computer over USB.
2. Release :guilabel:`BOOTSEL` when the drive for your board appears.
3. Copy the matching ``.uf2`` file to the drive. The drive ejects and the board reboots into the firmware. Check the onboard LED for the heartbeat. Repeat these steps to update the board or restore an earlier UF2.

## Assign and Test the Joystick

The prebuilt UF2 files use joystick mode, which exposes raw buttons and axes in the Gamepad Tab. The stock firmware leaves the stick axes and any displayed POV indicator centered.

1. With the robot disabled, open the :ref:`docs/software/firstdriverstation/first-driver-station-introduction:Gamepad Tab` and select **Button Board** from the connected devices.
2. Drag the board to Driver Station slot 2, the third slot, and check that :guilabel:`Locked` is enabled. Use slot 2 as the board's joystick port in your robot code.
3. Press and release each switch and watch the button indicators. Check that the displayed button indices match the table above. See :doc:`/docs/software/basic-programming/joystick` for using the slot number and button or axis indices with ``Joystick`` or ``GenericHID``.
4. If you wired the analog trigger, turn the potentiometer and check that raw axis 4 moves in the Gamepad Tab. In robot code, read it with ``getRawAxis(4)`` in Java or ``GetRawAxis(4)`` in C++. The axis ranges from about -1 at release to +1 at full travel.

If **Button Board** does not appear, check the onboard LED for a heartbeat and try a USB data cable. On Linux, check that your user has access to the board's ``hidraw`` device.

### Check the Slot LED

The correct-slot LED on GP0 lights when the Driver Station assigns the board to its configured slot. The stock firmware expects slot 2. The LED stays off at startup, while unassigned, and when the board is in a different slot. The Driver Station forwards input on whichever slot the board is assigned to.

With the robot disabled, verify that GP0 lights in slot 2. If another slot is available, move the board there and check that GP0 goes out, then return it to slot 2 and check that it is locked.

## Customize the Firmware

Use the [DsButtonBoard README](https://github.com/wpilibsuite/DsButtonBoard#build-from-source) to build a custom UF2. It includes examples for changing the expected slot, swapping button assignments, adding analog inputs on GP27 and GP28, and controlling custom outputs.

- To make the correct-slot LED match another slot, set ``CORRECT_PLAYER_SLOT`` in ``src/lib.rs`` to the number shown in the Driver Station. Use ``0`` for slot 0, ``1`` for slot 1, and so on.
- To use gamepad mapping, set ``SUB_PRODUCT`` to ``0x00`` in ``src/lib.rs``. The stock setting, ``0x1F``, selects joystick mode. In gamepad mode, GP21 reports D-pad Down so all 23 switches work. Use the gamepad controls shown in the Gamepad Tab in place of the raw button indices above.

In gamepad mode, holding GP14 (Start) and GP21 (D-pad Down) together can move the board to slot 2. Turn off :guilabel:`Enable Gamepad Slot Shortcuts` in the Driver Station settings if you need to hold those switches together without changing slots.

Rebuild, flash the new UF2 using the steps in :ref:`docs/software/firstdriverstation/custom-button-board:Install or Update the Firmware`, and verify the LED behavior and input assignments in the Gamepad Tab.
