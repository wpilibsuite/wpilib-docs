# Systemcore Web Dashboard

Systemcore hosts a web dashboard for checking its status and changing its settings. To open it, connect to Systemcore over USB or Wi-Fi and browse to ``http://robot.local``. If that doesn't load, use Systemcore's IP address instead: ``172.26.0.1`` over USB on Windows, ``172.27.0.1`` over USB on Mac and Linux, or ``172.30.0.1`` over Systemcore's Wi-Fi.

.. note:: **FRC only:** You can also open the dashboard over Ethernet, either directly or through the robot radio. Through the radio, Systemcore's IP address is ``10.TE.AM.2`` (:ref:`TE.AM IP Notation <docs/systemcore/networking/networking-introduction/ip-configurations:TE.AM IP Address Notation>`).

The bar at the top of every page shows the battery voltage, CPU and RAM use, storage use and temperature. Use the icons on the left to switch pages.

## Home

.. image:: images/systemcore-web-dashboard/home.png
   :alt: The Home page with tiles for Blocks, AdvantageScope Lite, Elastic, REV Hardware Client 2, Terminal and Add Package.

The Home page has tiles that open the tools running on Systemcore, such as Blocks, AdvantageScope Lite and Elastic. :guilabel:`Add Package` installs additional tools packaged as IPKs, such as those provided by hardware vendors.

.. caution:: The Terminal provides unrestricted access to the Systemcore file system, services, etc. Improper use of the Terminal may result in Systemcore requiring recovery imaging. To show the :guilabel:`Terminal` tile, which opens a command line on Systemcore in the browser, hold the :kbd:`D` key on the Home page.

## System

.. image:: images/systemcore-web-dashboard/system.png
   :alt: The System page showing CAN bus utilization, the IMU, I/O, USB, PCIe and I2C devices, connectivity and the robot program log.

The System page defaults to the System Snapshot view, which shows:

- **CAN Bus Utilization** for each CAN bus (S0-S4)
- **IMU** orientation from the built-in IMU, with a :guilabel:`Mount` setting
- **I/O**: the current type and value of each Smart I/O port. :guilabel:`Edit I/O Types` changes the port types (Note: this temporarily halts robot code; it is intended for wiring validation or other quick tests only).
- **USB Devices**, **PCIe Devices** and **I2C / QWIIC Devices** that Systemcore detects
- **Connectivity**: the hostname and the IP address of each network interface
- **Robot Program Log**: output from the robot program, including messages when it fails to start. Double-click the log to view it full screen.

Additional System Information is available by using the dropdown at the top of the page. Most of this information is advanced detail likely only useful to those familiar with the internals of Linux.

## Motioncore

.. image:: images/systemcore-web-dashboard/motioncore.png
   :alt: The Motioncore page showing metrics, encoder values, D0-D19 ports, battery voltage and board temperature.

The Motioncore page shows Motioncore metrics (performance, CAN frame rates, latencies and faults), the state of each port and encoder, battery voltage and board temperature.

## Cameras

.. image:: images/systemcore-web-dashboard/cameras.png
   :alt: The Cameras page showing a camera stream and its USB port, pipeline and stream addresses.

The Cameras page shows a live stream from each camera plugged into Systemcore and any reachable Limelight cameras, along with its location, the pipeline it's running and the addresses the stream is available at. :guilabel:`Open Full-Screen Stream Viewer` shows the streams full screen. Clicking on any camera brings you to its detailed configuration page.

## Configure & Update

The Configure & Update page holds Systemcore's settings.

.. image:: images/systemcore-web-dashboard/team-wifi.png
   :alt: Team number and Wi-Fi access point settings.

- **ID / Team Number**: set your team number, then click :guilabel:`Change Team Number`.
- **Wi-Fi AP**: the name (SSID), password, country code, frequency band and channel of Systemcore's Wi-Fi network. Click :guilabel:`Update Wi-Fi Settings` to save. The SSID suffix is not editable in order to ensure all Systemcore wireless networks remain unique to prevent accidental attempts to access the wrong network. The checkboxes show additional settings of the Systemcore Wi-Fi but are not currently configurable.

.. image:: images/systemcore-web-dashboard/network.png
   :alt: Network interface settings for eth0 and the wlan0 access point.

- **Network Interface Configuration**: DHCP or static addressing for Ethernet (``eth0``) and Systemcore's Wi-Fi access point (``wlan0``). The Wi-Fi access point can also be turned off here. For teams using Ethernet, it is generally recommended to leave the Ethernet addressing as DHCP with the IP provided by an external source such as a VH-109 radio. The Wi-Fi IP settings are shown here for awareness; they cannot currently be modified.

.. image:: images/systemcore-web-dashboard/os-update.png
   :alt: The OS Update section with retain options and the active OS release.

- **OS Update**: flash a new Systemcore OS (see :doc:`/docs/getting-started/zero-to-motion/imaging-your-systemcore`). Choose which settings, code and logs to keep. This section also shows the active OS release.

.. image:: images/systemcore-web-dashboard/vision-instances.png
   :alt: Buttons to reset the vision pipelines and disable the vision instance for each USB port.

- **Reset Vision Pipelines** and **Enable / Disable Vision Instances** for each USB port. Disable the corresponding vision instance if you wish to interact with a camera with your own code such as with WPILib's cscore and/or OpenCV.

## Support Bundle

.. image:: images/systemcore-web-dashboard/support-bundle.png
   :alt: The Support Bundle page with a problem description, system log options and a list of robot logs to include.

If something goes wrong, the Support Bundle page builds a file with system logs, system state and up to five robot logs. Describe what happened, pick the logs to include, then click :guilabel:`Generate & Download Bundle`. Wi-Fi names and passwords are removed from the bundle. Your robot program, which likely includes your code, is included by default; select :guilabel:`Do not include robot program` to leave it out. The downloaded bundle can be uploaded to the Ghost CSA tool at `tools.limelightvision.io <https://tools.limelightvision.io>`__ or sent to the Limelight support team via e-mail.
