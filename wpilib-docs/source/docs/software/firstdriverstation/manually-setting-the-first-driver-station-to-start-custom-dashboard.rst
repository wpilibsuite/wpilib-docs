# Manually Setting the Driver Station to Start Custom Dashboard

.. note:: If WPILib is not installed to the default location (such as when files are copied to a PC manually), the dashboard of choice may not launch properly. To have the DS start a custom dashboard when it starts up, you have to manually modify the settings for the default dashboard.

.. warning:: This is not needed for most installations, try using the appropriate :ref:`Dashboard setting <docs/software/firstdriverstation/first-driver-station-introduction:Settings Tab>` for your language first.

## Selecting Driver Station Dashboard from Default Options

.. image:: images/manually-setting-the-first-driver-station-to-start-smartdashboard/select-dashboard.png
   :alt: The Dashboard selector on the General tab below the robot controls.
   :width: 480

Open the FIRST Driver Station, click on the :guilabel:`Settings` tab, then select :guilabel:`General`. Choose the dashboard you want to launch from the :guilabel:`Dashboard` drop-down.

## Configuring Custom Dashboards

The FIRST Driver Station allows users to configure custom dashboards or change the default WPILib year used for dashboard lookups. These changes can be made in ``DriverStationDashboardOverrides.json``.

### File location

On Windows, the default location is ``C:\Users\Public\Documents\FIRSTDriverStation\DriverStationDashboardOverrides.json``. On any desktop platform, you can find the configuration directory by clicking :guilabel:`Settings` > :guilabel:`More` > :guilabel:`Open Logs Folder` and going up one directory. If the file does not already exist, you can create it there.

.. note:: While the DS is running, you can also access and change this file through the web server at ``http://localhost:6768/overrides.html``. Select :guilabel:`Save` to create or update the file, then restart the DS for the changes to take effect.

### Configuration

The configuration file has two top-level optional keys, ``CustomDashboards`` and ``DashboardYearOverrides``.

```json
{
   "CustomDashboards": [
      { "Name": "CoolDash1", "Executable": "C:\\Dashboards\\CoolDash1.exe" },
      { "Name": "ExtraDash", "Executable": "C:\\Dashboards\\ExtraDash.exe" }
   ],
   "DashboardYearOverrides": [
      { "DashboardYearToOverride": "2027_alpha5", "DashboardOverrideYear": "2027_alpha6" }
   ]
}
```

#### CustomDashboards

Each entry in ``CustomDashboards`` adds a dashboard to the DS dashboard selector.

* ``Name`` is the name shown in the selector.
* ``Executable`` is the full path to the program the DS starts.
* ``Arguments`` is an optional array of strings. Put each command-line argument in its own string. Keep a path with spaces in a single string without adding extra quotes.

You can use ``{WPILibDirectory}`` in ``Executable`` and in any argument. The DS replaces it with the WPILib installation folder for the selected year, including any year override.

#### DashboardYearOverrides

By default, the DS looks for dashboards in the WPILib folder for the current year (e.g. ``C:\Users\Public\wpilib\2027``). Each entry in ``DashboardYearOverrides`` maps the year the DS would normally use (``DashboardYearToOverride``) to the year to use instead (``DashboardOverrideYear``).

### Launching a Java Dashboard

To launch a runnable JAR with the Java runtime included with WPILib, set ``Executable`` to the Java launcher and pass ``-jar`` and the path to the JAR as two separate arguments.

These examples use JDK 25 from WPILib 2027 and assume ``My Dashboard.jar`` is in the WPILib year folder next to the ``jdk`` directory. If you keep the JAR elsewhere, replace the second argument with its full path.

.. tab-set::

   .. tab-item:: Windows
      :sync: windows

      The default WPILib folder for 2027 is ``C:\Users\Public\wpilib\2027``. Use ``javaw.exe`` to run the dashboard without a console window.

      ```json
      {
         "CustomDashboards": [
            {
               "Name": "My Dashboard",
               "Executable": "{WPILibDirectory}\\jdk\\25\\bin\\javaw.exe",
               "Arguments": ["-jar", "{WPILibDirectory}\\My Dashboard.jar"]
            }
         ]
      }
      ```

   .. tab-item:: macOS
      :sync: macos

      The default WPILib folder for 2027 is ``~/wpilib/2027``.

      ```json
      {
         "CustomDashboards": [
            {
               "Name": "My Dashboard",
               "Executable": "{WPILibDirectory}/jdk/25/bin/java",
               "Arguments": ["-jar", "{WPILibDirectory}/My Dashboard.jar"]
            }
         ]
      }
      ```

   .. tab-item:: Linux
      :sync: linux

      The default WPILib folder for 2027 is ``~/.local/share/wpilib/2027``. If ``XDG_DATA_HOME`` is set to an absolute path, the DS uses ``$XDG_DATA_HOME/wpilib/2027``.

      ```json
      {
         "CustomDashboards": [
            {
               "Name": "My Dashboard",
               "Executable": "{WPILibDirectory}/jdk/25/bin/java",
               "Arguments": ["-jar", "{WPILibDirectory}/My Dashboard.jar"]
            }
         ]
      }
      ```

Save ``DriverStationDashboardOverrides.json`` and restart the DS. Go to :guilabel:`Settings` > :guilabel:`General` and select :guilabel:`My Dashboard` from the :guilabel:`Dashboard` drop-down.
