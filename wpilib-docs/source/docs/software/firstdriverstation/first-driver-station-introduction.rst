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
* :kbd:`Space` - Emergency Stop the robot.
* :kbd:`Backspace` - A-Stops the robot. In match mode, this will disable the robot for the rest of autonomous. In auto mode, this will disable the robot.
* :kbd:`Left_Control` - Will refresh the currently connected joystick lists. Newly connected joysticks are not enumerated unless the robot is disabled or the DS is on the gamepad screen. This is because enumerating a newly connected joystick can hang the joystick thread, which we don't want to occur while enabled. This shortcut allows you to force a reenumeration on any screen on the DS. If on the gamepad screen, enumeration will always occur.
* :kbd:`Esc` + :kbd:`I` - When held for 1 second, will reset an E-Stop.

.. note:: Space bar will E-Stop the robot regardless of if the Driver Station window has focus or not

.. warning:: When connected to :term:`FMS` in a match, teams must press the Team Station E-Stop button to emergency stop their robot as the DS enable/disable and E-Stop key shortcuts are ignored.

## Setting Up the Driver Station

Open :guilabel:`Settings` (the gear icon), then select :guilabel:`General`. Enter your team number in :guilabel:`Team Number` and press :kbd:`Enter` or click outside the field. You can also use the drop-down to select a robot the Driver Station has discovered on the network.

.. image:: images/driver-station/ds-setup.png
   :alt: The Settings gear and Team Number field on the General tab, with 1234 as the example team number.
   :width: 480

If the DS cannot connect, check that your network adapter is set to :term:`DHCP`.

## Status Pane

The center pane stays visible when you change tabs.

.. image:: images/driver-station/status-panel.png
   :alt: The center pane with the status indicators (1), battery voltage (2) and robot status (3).
   :width: 480

1. The **status indicators** are arranged in a column. Read them from top to bottom.

   - **FMS** shows the connection to the Field Management System. A build without FMS support displays :guilabel:`No FMS` here.
   - **DS** shows whether a team number is set.
   - **Radio Ping** and **Robot Ping** show whether the DS can reach the radio and robot, respectively.
   - **Connection Status** shows UDP and TCP communication with the Systemcore.
   - **Robot Code** shows whether the robot program has started and is ready.
   - **Gamepad Connection Status** shows the number of connected controllers. The example shows one controller.

2. **Battery voltage** shows the voltage reported by the robot.
3. **Robot status** shows the current mode and enable state, such as :guilabel:`TeleOperated Disabled`, or a condition such as :guilabel:`No Robot Code` or :guilabel:`Voltage Brownout`.

## Operation Tab

Select the rocket icon at the top left to open the Operation tab.

.. image:: images/driver-station/control-tab.png
   :alt: The Operation tab with the OpMode selectors (1), mode buttons (2), timer and team station (3), and enable and disable controls (4).
   :width: 845

1. **OpModes** lets you select the program to run during each period. The available choices come from your robot code.
2. **Robot mode** determines which OpModes run.

   - :guilabel:`Tele` runs the teleoperated OpMode.
   - :guilabel:`Auto` runs the autonomous OpMode.
   - :guilabel:`Util` runs a utility OpMode for testing.
   - :guilabel:`Match` runs autonomous followed by teleop. Configure the delays and durations under :guilabel:`Settings` > :guilabel:`Match & Timing`. The background flashes orange when an automatic enable is pending.

3. The **timer and team station** row shows the time remaining, team number and alliance station. Outside a match controlled by the FMS, use the drop-down to set your alliance and station. The FMS sets the station and disables this control during a match.
4. **Enable and disable controls** start and stop robot operation. See :ref:`docs/software/firstdriverstation/first-driver-station-introduction:Driver Station Key Shortcuts`.

## Gamepad Tab

Select the gamepad icon on the left to view the connected devices.

.. image:: images/driver-station/gamepad-tab.png
   :alt: A gamepad in slot 0 in the device list (1) and its button and axis indicators (2).
   :width: 480

1. The **connected devices** list shows each controller by slot. Select a device to see its inputs or lock it to a slot.
2. **Gamepad mapping** shows the inputs for the selected device. Press a button or move a stick to see the corresponding indicator change. The DS uses [SDL](https://www.libsdl.org/) mappings for common controllers.

### Re-Arranging and Locking Devices

.. image:: images/driver-station/gamepad-locking.png
   :alt: A controller in slot 1 with the Locked switch on and its name underlined.

Select a device and use the up or down arrow to move it to another slot. Moving a device locks it to that slot. You can also turn on :guilabel:`Locked` to reserve its current slot. The DS underlines locked devices and crosses out disconnected devices. Turn off :guilabel:`Locked` to release the slot and remove a disconnected device from the list.

.. note:: If you have two or more of the same device, they should maintain their position as long as all devices remain plugged into the computer in the same ports they were locked in. If you switch the ports of two identical devices the lock should follow the port, not the device. If you re-arrange the ports (take one device and plug it into a new port instead of swapping) the behavior is not determinate (the devices may swap slots). If you unplug one or more of the set of devices, the positions of the others may move; they should return to the proper locked slots when all devices are reconnected.

## Settings Tab

Select the gear icon on the left. The Settings tab has three sections. Select a section at the top, then scroll within it to see more options.

### General

.. image:: images/driver-station/settings-general.png
   :alt: General settings with Team Number and Game Data above the robot controls and Dashboard selector.
   :width: 480

- :guilabel:`Team Number` identifies the robot to connect to. See `Setting Up the Driver Station`_.
- :guilabel:`Game Data` lets you send test data to your robot when the FMS is not in control. Select the pop-out button next to the field to view the current value in a separate window.
- :guilabel:`Restart Robot Code` and :guilabel:`Stop Robot Code` act on the robot program. :guilabel:`Reboot Systemcore` restarts the controller itself.
- :guilabel:`Dashboard` selects the dashboard application to launch. The default is :guilabel:`None`. See :doc:`manually-setting-the-first-driver-station-to-start-custom-dashboard` for custom options.

### Match & Timing

.. image:: images/driver-station/settings-match.png
   :alt: Match information and timing fields, with Test Event and practice match 1 entered as examples.
   :width: 480

For a local match, enter the :guilabel:`Event Name` and :guilabel:`Match Number`, choose a match type (Practice, Qualification, Playoff or Test), then select :guilabel:`Apply Match Info`. The FMS supplies this information at an event.

The four time fields control the sequence in :guilabel:`Match` mode.

- :guilabel:`Start Delay` sets the wait before autonomous begins.
- :guilabel:`Auto Time` sets the length of autonomous.
- :guilabel:`Tele Delay` sets the wait before teleop when automatic enable is on.
- :guilabel:`Tele Time` sets the length of teleop.

.. image:: images/driver-station/settings-timing.png
   :alt: The two automatic mode switches and the FTC and FRC timing reset buttons at the bottom of Match & Timing.
   :width: 480

- :guilabel:`Automatically Enable Teleop In Match Mode` starts teleop after the teleop delay. When this is off, the robot stays disabled after autonomous until you select :guilabel:`Enable Tele`.
- :guilabel:`Disable Auto When Timer Ends` disables the robot when the timer expires in standalone :guilabel:`Auto` mode.
- :guilabel:`Reset Times To FTC` and :guilabel:`Reset Times To FRC` restore the four timing values for the selected program.

### More

.. image:: images/driver-station/settings-more.png
   :alt: Window Mode at the top of More, with Windowed selected.
   :width: 480

Use :guilabel:`Window Mode` to choose a floating window (:guilabel:`Windowed`), a compact window (:guilabel:`Mini`) or, where supported, a window attached to the screen edge (:guilabel:`Dock`).

.. image:: images/driver-station/settings-inputs.png
   :alt: Team number, joystick, gamepad shortcut and WiFi options under More.
   :width: 480

- :guilabel:`Team Number Required` requires a team number before the DS attempts to connect.
- :guilabel:`Allow Joysticks in Auto` forwards joystick input to the robot during autonomous.
- :guilabel:`Enable Gamepad Slot Shortcuts` lets you assign a gamepad to a slot by holding Start and a D-pad direction for one second. Up selects slot 0, right selects slot 1, down selects slot 2 and left selects slot 3.
- :guilabel:`Use WiFi Static Address` selects the static WiFi address for the robot connection.

.. image:: images/driver-station/settings-sound.png
   :alt: Sound Volume slider and separate font size controls for Display, Console and Alerts.
   :width: 480

Use :guilabel:`Sound Volume` to adjust the DS sounds. The three font size controls change the text size independently for the display, console and alerts.

.. image:: images/driver-station/settings-tools.png
   :alt: About, Keyboard Shortcuts, Show Debug Graph and the two log buttons under More.
   :width: 480

- :guilabel:`About FIRST Driver Station` shows application information. :guilabel:`Keyboard Shortcuts` lists the available shortcuts.
- :guilabel:`Show Debug Graph` switches the Graph tab to the :doc:`timing graph <first-driver-station-debug-graph>`.
- :guilabel:`Open Log Viewer In Browser` launches AdvantageScope Lite. :guilabel:`Open Logs Folder` opens the directory containing the :doc:`DS logs <first-driver-station-log-viewer>`.

Scroll farther down for the DS web server address and API key. To use English regardless of the system language, turn on :guilabel:`Display language (Force English)` and restart the DS.

## Reporting Tab

Select the bug icon on the left to check software versions and connection information.

.. image:: images/driver-station/reporting-tab.png
   :alt: The Reporting tab with CAN and DS statistics, robot address, FMS TCP and UDP status, software versions and the DHCP refresh button.
   :width: 480

- **Versions** lists the Driver Station, WPILib and Systemcore versions.
- The left panel shows CAN utilization, the DS computer's battery, CPU and memory usage, and the robot address. The **FMS** row shows whether TCP is connected and how many UDP packets the DS has received from the FMS.
- On Windows, the refresh button in the lower right renews the DHCP lease.

## Graph Tab

Select the graph icon at the top right to view robot and connection data.

.. image:: images/driver-station/graph-tab.png
   :alt: Graph showing Battery on the left scale and Lost Pkts, Ping, Delay and CPU on the right scale.
   :width: 480

Read the yellow **Battery** trace in volts on the left axis. The other four traces use the right axis.

- **Lost Pkts** (orange) shows lost packets.
- **Ping** (green) shows the round-trip time in milliseconds.
- **Delay** (blue) shows the delay calculated by the robot in milliseconds.
- **CPU** (red) shows robot CPU utilization as a percentage.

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
