.. include:: <isonum.txt>

# FIRST Driver Station Introduction

This article describes the use and features of the FIRST\ |reg| Driver Station.

## Starting the FIRST Driver Station

.. image:: images/driver-station/first-ds-icon.png
  :alt: This is the FIRST Driver Station icon.

The FIRST Driver Station can be launched by double-clicking the icon on the Desktop or by selecting Start->All Apps->FIRST Driver Station.

At startup, the FIRST Driver Station will prompt to press Spacebar to test the E-Stop functionality. This is a safety feature to ensure that the E-Stop is functioning properly before enabling the robot. Some software may interfere with the E-Stop functionality. If you identify software that interferes with the E-Stop functionality, please report it to the [FIRST Driver Station GitHub repository](https://github.com/wpilibsuite/FirstDriverStation-Public/issues).

.. note:: By default the FIRST Driver Station does not launch a dashboard, but it can be configured on the :ref:`docs/software/firstdriverstation/first-driver-station-introduction:Settings Tab` to launch a dashboard.

## Driver Station Key Shortcuts

* :kbd:`Spacebar` - E-Stops the robot. This only will take effect if the robot is enabled.
* :kbd:`[` + :kbd:`]` + :kbd:`\\` - Enable the robot (the 3 keys above Enter on most keyboards). In match mode, this will start the match.
* :kbd:`Enter` - Disable the Robot. If in match mode, will stop the match. Otherwise will just disable the robot.
* :kbd:`Backspace` - A-Stops the robot. In match mode, this will disable the robot for the rest of autonomous. In auto mode, this will disable the robot.
* :kbd:`Left_Control` - Will refresh the currently connected joystick lists. Newly connected joysticks are not enumerated unless the robot is disabled or the DS is on the gamepad screen. This is because enumerating a newly connected joystick can hang the joystick thread, which we don't want to occur while enabled. This shortcut allows you to force a reenumeration on any screen on the DS. If on the gamepad screen, enumeration will always occur.
* :kbd:`Esc` + :kbd:`I` - When held for 1 second, will reset an E-Stop.

.. note:: Space bar will E-Stop the robot regardless of if the Driver Station window has focus or not

.. warning:: When connected to :term:`FMS` in a match, teams must press the Team Station E-Stop button to emergency stop their robot as the DS enable/disable and E-Stop key shortcuts are ignored.

## Setting Up the Driver Station

.. image:: images/driver-station/ds-setup.png
   :alt: The Settings gear and Team Number field on the General tab, with 1234 as the example team number.
   :width: 480

The DS should be set to your team number in order to connect to your robot. Click the :guilabel:`Settings` tab (gear icon), select :guilabel:`General` and enter your team number in the :guilabel:`Team Number` box. Press Enter or click outside the box for the setting to take effect. You can also use the drop-down to select a robot the DS has discovered on the network.

PCs will typically have the correct network settings for the DS to connect to the robot already, but if not, make sure your Network adapter is set to :term:`DHCP`.

## Status Pane

.. image:: images/driver-station/status-panel.png
   :alt: The center pane with the status indicators (1), battery voltage (2) and robot status (3).
   :width: 480

The Status Pane of the Driver Station is located in the center of the display and is always visible regardless of the tab selected. It displays a selection of critical information about the state of the DS and robot:

1. Status Indicators

   - The "FMS" indicates whether or not the DS is communicating with the FMS. Builds without FMS support (macOS and Linux) display :guilabel:`No FMS`.
   - The "DS" indicates whether the team number is set in the DS
   - The "Radio Ping" indicates whether or not the DS is communicating with the robot radio.
   - The "Robot Ping" indicator shows whether the DS has found the robot on the network. If it is off, check that the Systemcore is powered on and connected to the same network as the Driver Station PC.
   - The "Connection Status (UDP/TCP)" indicator shows whether the DS is fully communicating with the Systemcore. It is orange when only UDP is connected and green when both UDP and TCP are connected. If "Robot Ping" is on but this indicator is off, check that the DS version matches the Systemcore image version. Also check for IP address conflicts and third-party firewalls that could block the connection.
   - The "Robot Code (Started/Running)" indicator turns orange when your robot code starts and green when it is ready.
   - The "Gamepad Connection Status" indicator shows how many gamepads are plugged in and recognized by the DS.

2. Battery Voltage - If the DS is connected and communicating with the robot, this displays current battery voltage
3. Status String - The Status String provides an overall status message indicating the state of the robot. Some examples are "No Robot Communication", "No Robot Code", "Emergency Stopped", and "TeleOperated Enabled". When the Systemcore brownout is triggered, this will display "Robot Browned Out"

## Operation Tab

.. image:: images/driver-station/control-tab.png
   :alt: The Operation tab with the OpMode selectors (1), mode buttons (2), timer and team station (3), and enable and disable controls (4).
   :width: 845

The Operation tab (rocket icon) is used to control the mode of the robot and provide additional key status indicators while the robot is running.

1. OpMode (operational mode) - This section allows you to select an existing OpMode to run during a specific match period.
2. Robot Mode - Select which robot mode to run when enabled or choose Match to practice a full match.

   - Teleoperated Mode causes the robot to run the code in the Teleoperated portion of the match.
   - Autonomous Mode causes the robot to run the code in the Autonomous portion of the match.
   - Utility Mode is an additional mode where code that doesn't run in a regular match can be tested.
   - Match Mode (formerly called Practice Mode) causes the robot to cycle through the same transitions as an FRC match after the Enable button is pressed (you can configure match timing under :guilabel:`Settings` > :guilabel:`Match & Timing`).

3. Timer & Team Station - Shows the time remaining in the current period. When you are not connected to the FMS, use the drop-down next to your team number to select the alliance and team station to transmit to the robot.
4. Enable/Disable - These controls enable and disable the robot. See also :ref:`docs/software/firstdriverstation/first-driver-station-introduction:Driver Station Key Shortcuts`.

.. note:: When connected to the Field Management System the team station control in Section 3 will be greyed out.

## Gamepad Tab

.. image:: images/driver-station/gamepad-tab.png
   :alt: A gamepad in slot 0 in the device list (1) and its button and axis indicators (2).
   :width: 480

The Gamepad Tab includes information about all of the Gamepads connected to the DS.

1. Connected Devices - Shows the list of connected devices. You can lock a device to a specific slot so the DS remembers the assignment the next time you connect it. See `Re-Arranging and Locking Devices`_.
2. Gamepad Mapping - Built-in button mappings for common controllers using [SDL](https://www.libsdl.org/).

.. note:: The Driver Station and Steam both use SDL for gamepad support. To prevent Steam Input from interfering with your gamepads, **exit Steam completely** before using the Driver Station. On Windows, Steam can keep running after you close its window. Right-click the Steam icon in the system tray and select :guilabel:`Exit Steam`.

### Re-Arranging and Locking Devices

.. image:: images/driver-station/gamepad-locking.png
   :alt: Driver and Operator are underlined in slots 0 and 1. The fingerprint icon next to the Locked switch is highlighted for Operator.
   :width: 480

The Driver Station has the capability of "locking" a USB device into a specific slot. To move a device, select it in the list and click the up or down arrow. This automatically locks the device to its new slot. You can also turn on :guilabel:`Locked` to keep a device in its current slot. "Locked" devices will show up with an underline under the device. A locked device will reserve its slot even when the device is not connected to the computer (shown crossed out). Devices can be unlocked (and unconnected devices removed) by turning off :guilabel:`Locked`.

Select a gamepad and look for the **fingerprint icon** next to :guilabel:`Locked`. It means the DS can read the gamepad's serial number. If you have two gamepads of the same model, hover over each name in the list to compare their serial numbers. When the numbers are different, each gamepad returns to its own locked slot even if you swap USB ports.

To give a gamepad with a fingerprint icon a name such as "Driver" or "Operator", turn on :guilabel:`Locked`, click the pencil icon, enter the name and click the check mark.

.. note:: If identical gamepads have no serial number or report the same one, the DS fills matching locked slots in the order it detects the gamepads. They can swap slots even if you use the same USB ports. After reconnecting, open the Gamepad tab with the robot disabled and press a button on each gamepad in turn. Check that the DS selects the expected slot each time.

## Settings Tab

The Settings tab (gear icon) contains a number of options teams can use to control the operation of the Driver Station. Select one of the three sections at the top, then scroll down to see all of its options.

### General

.. image:: images/driver-station/settings-general.png
   :alt: General settings with Team Number and Game Data above the robot controls and Dashboard selector.
   :width: 480

1. :guilabel:`Team Number` - Enter your team number so the DS can find your robot. See `Setting Up the Driver Station`_.
2. :guilabel:`Game Data` - This box can be used for at-home testing of the Game Data API. Text entered into this box will appear in the Game Data API in your robot code. When connected to FMS, this data will be populated by the field automatically. Click the button next to the text box to display the current game data in a separate window.
3. :guilabel:`Restart Robot Code` - This button attempts to restart the code running on the robot without restarting the OS.
4. :guilabel:`Stop Robot Code` - This button attempts to stop the code running on the robot without restarting the OS.
5. :guilabel:`Reboot Systemcore` - This button attempts to perform a remote reboot of the Systemcore.
6. :guilabel:`Dashboard` - Select the dashboard application to launch alongside the DS. The default is :guilabel:`None`. See :doc:`manually-setting-the-first-driver-station-to-start-custom-dashboard` for custom options.

### Match & Timing

.. image:: images/driver-station/settings-match.png
   :alt: Match information and timing fields, with Test Event and practice match 1 entered as examples.
   :width: 480

Match Information - This section allows you to set the match information for the current match. When connected to FMS, this information will be populated automatically.

1. :guilabel:`Event Name` - The name of the event, e.g. "Test Event".
2. :guilabel:`Match Number` - The number of the match, e.g. "1", "2", "3".
3. :guilabel:`Match Type` - The type of match, e.g. "Practice", "Qualification", "Playoff", or "Test" for at home testing.

Click :guilabel:`Apply Match Info` to use the values you entered.

Match Mode Timing - Set the duration of each match period.

- :guilabel:`Start Delay` - The delay before the match starts after the enable button is pressed.
- :guilabel:`Auto Time` - The duration of the autonomous period.
- :guilabel:`Tele Delay` - The delay between the end of autonomous and the automatic start of teleop.
- :guilabel:`Tele Time` - The duration of the teleop period.

.. image:: images/driver-station/settings-timing.png
   :alt: The two automatic mode switches and the FTC and FRC timing reset buttons at the bottom of Match & Timing.
   :width: 480

1. :guilabel:`Automatically Enable Teleop In Match Mode` - When true, match mode disables the robot at the end of autonomous for :guilabel:`Tele Delay` seconds, then automatically enables the robot for teleop. When false, the robot will remain disabled at the end of autonomous until you click :guilabel:`Enable Tele`.
2. :guilabel:`Disable Auto When Timer Ends` - In :guilabel:`Auto` mode, this setting automatically disables the robot when the timer expires. If you turn it off, the robot remains enabled until you disable it.
3. :guilabel:`Reset Times To FTC` - Resets the four timing values to the FTC defaults.
4. :guilabel:`Reset Times To FRC` - Resets the four timing values to the FRC defaults.

### More

.. image:: images/driver-station/settings-more.png
   :alt: Window Mode at the top of More, with Windowed selected.
   :width: 480

1. :guilabel:`Window Mode` - Controls how the DS window is displayed. Choose :guilabel:`Windowed` for a floating window, :guilabel:`Mini` for a compact window or :guilabel:`Dock` to attach the window to the screen edge where supported.

.. image:: images/driver-station/settings-inputs.png
   :alt: Team number, joystick, gamepad shortcut and WiFi options under More.
   :width: 480

1. :guilabel:`Team Number Required` - When true, the DS requires a team number to be set before it will attempt to connect to the robot.
2. :guilabel:`Allow Joysticks in Auto` - When true, joystick input from the driver station is forwarded to the robot during the autonomous period.
3. :guilabel:`Enable Gamepad Slot Shortcuts` - When true, the DS allows the use of gamepad shortcuts to select gamepad slots. Holding Start + a D-pad direction for one second will select the corresponding gamepad slot. This can be useful for quickly ensuring that a gamepad is in the correct slot before or during a match. The D-pad directions correspond to the following slots:

   - Up = Slot 0
   - Right = Slot 1
   - Down = Slot 2
   - Left = Slot 3

4. :guilabel:`Use WiFi Static Address` - When true, the DS will include the WiFi fixed IP address (172.30.0.1) in the list of addresses to connect to. When false, the DS will include the 10.TE.AM.2 address that is assigned by the robot radio.

.. image:: images/driver-station/settings-sound.png
   :alt: Sound Volume slider and separate font size controls for Display, Console and Alerts.
   :width: 480

1. :guilabel:`Sound Volume` - The volume of the DS sounds, from 0 to 100%.
2. :guilabel:`Display Font Size` - The size of the font used in the DS.
3. :guilabel:`Console Font Size` - The size of the font used in the DS console.
4. :guilabel:`Alerts Font Size` - The size of the font used in the DS alerts.

.. image:: images/driver-station/settings-tools.png
   :alt: About, Keyboard Shortcuts, Show Debug Graph and the two log buttons under More.
   :width: 480

1. :guilabel:`About FIRST Driver Station` - This button launches a window with information about the DS.
2. :guilabel:`Keyboard Shortcuts` - This button launches a window with information about the DS keyboard shortcuts.
3. :guilabel:`Show Debug Graph` - When true, the :doc:`debug graph <first-driver-station-debug-graph>` is visible on the Graph tab, showing debug info like loop times.
4. :guilabel:`Open Log Viewer In Browser` - Opens AdvantageScope Lite DS Log viewer in a browser tab.
5. :guilabel:`Open Logs Folder` - Opens the folder where the :doc:`DS logs <first-driver-station-log-viewer>` are stored.

Additionally, a link to the Driver Station web server and the API key needed for interacting with the DS web server are displayed in this section. To use English regardless of the system language, turn on :guilabel:`Display language (Force English)` and restart the DS.

## Reporting Tab

.. image:: images/driver-station/reporting-tab.png
   :alt: The Reporting tab with CAN and DS statistics, robot address, FMS TCP and UDP status, software versions and the DHCP refresh button.
   :width: 480

1. Versions - Shows versions of the Driver Station, WPILib and Systemcore.
2. Additional reporting information - Displays information about CAN devices and DS resources. The FMS row shows whether TCP is connected and how many UDP packets the DS has received from the FMS.
3. Renew DHCP Lease - On Windows, click the refresh button in the lower right to renew the DHCP lease.

## Graph Tab

.. image:: images/driver-station/graph-tab.png
   :alt: Graph showing Battery on the left scale and Lost Pkts, Ping, Delay and CPU on the right scale.
   :width: 480

The Graph tab plots and displays advanced indicators of robot status to help teams diagnose robot issues. Use the left scale for battery voltage and the right scale for the other lines.

1. The yellow line displays battery voltage.
2. The orange line displays lost packets.
3. The green line displays the round-trip ping time in milliseconds.
4. The blue line displays the delay calculated by the robot in milliseconds.
5. The red line displays robot CPU utilization as a percentage.

## Logs Tab

.. image:: images/driver-station/logs-tab.png
  :alt: This is the second tab from the top on the right hand side.

The Logs tab displays diagnostic messages from the DS, WPILib, User Code, and/or the Systemcore. See :doc:`/docs/software/vscode-overview/viewing-console-output` for more information on the robot's console.

## Display and Alerts Tab

.. image:: images/driver-station/display-alerts-tab.png
  :alt: This is the third tab from the top on the right hand side.

The DS Display and Alerts tab. The Display window shows output from the ``DriverStationDisplay`` class ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.core/org/wpilib/driverstation/DriverStationDisplay.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1_driver_station_display.html), :py:class:`Python <robotpy:wpilib.DriverStationDisplay>`). See :ref:`docs/software/telemetry/persistent-alerts:Recording Faults with Persistent Alerts` for more information on Alerts.

On both the Display and Alert windows, you can press the pop-out button to open the window in a separate window.

.. image:: images/driver-station/alerts-popout.png
  :alt: This is the alerts window popped out into a separate window.

## Camera Tab

.. image:: images/driver-station/camera-tab.png
  :alt: This is the fourth tab from the top on the right hand side.

The Camera tab displays camera images from cameras connected to the robot. Select the camera and choose :guilabel:`View Camera` to view the camera image. The camera image can also be opened in a separate window. Clicking on the camera image will cause a new camera image to be retreived.
