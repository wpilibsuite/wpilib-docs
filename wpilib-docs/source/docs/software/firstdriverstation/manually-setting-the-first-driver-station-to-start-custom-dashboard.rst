# Manually Setting the Driver Station to Start Custom Dashboard

.. note:: If WPILib is not installed to the default location (such as when files are copied to a PC manually), the dashboard of choice may not launch properly. To have the DS start a custom dashboard when it starts up, you have to manually modify the settings for the default dashboard.

.. warning:: This is not needed for most installations, try using the appropriate :ref:`Dashboard setting <docs/software/firstdriverstation/first-driver-station-introduction:Settings Tab>` for your language first.

## Selecting Driver Station Dashboard from Default Options

.. image:: images/manually-setting-the-first-driver-station-to-start-smartdashboard/select-dashboard.png
   :alt: The Dashboard selector on the General tab below the robot controls.
   :width: 480

Open :guilabel:`Settings` (the gear icon) and select :guilabel:`General`. Choose an installed application from the :guilabel:`Dashboard` drop-down. Select :guilabel:`None` to start the Driver Station without a dashboard.

## Configuring Custom Dashboards

Use ``DriverStationDashboardOverrides.json`` to add custom dashboards or change the WPILib year the DS uses to find dashboard applications.

### File Location

With the DS running, visit ``http://localhost:6768/overrides.html`` and find ``DriverStationDashboardOverrides.json``. Select :guilabel:`Save` after editing the file, then restart the DS for the changes to take effect.

To find the file on disk, open :guilabel:`Settings` > :guilabel:`More` > :guilabel:`Open Logs Folder` and go up one directory. If the file does not exist yet, saving it on the web page creates it.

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

The ``CustomDashboards`` key is an array of custom dashboards to add to the dashboard selector in the DS. Each entry has a ``Name`` field with the display name shown in the DS dashboard selector and an ``Executable`` field with the full path to the dashboard executable to launch.

#### DashboardYearOverrides

The DS defaults to looking for dashboard installed in the WPILib folder for the current year (e.g. ``C:\Users\Public\wpilib\2027``). ``DashboardYearOverrides`` allows you to change which year's WPILib folder the DS is looking for dashboards in. Each entry has two fields, ``DashboardYearToOverride`` which is the WPILib year string the DS would normally use, and ``DashboardOverrideYear`` which is the year string to use instead of the ``DashboardYearToOverride``.
