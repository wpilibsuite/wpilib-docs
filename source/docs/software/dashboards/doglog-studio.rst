# DogLog Studio

Use DogLog Studio to review :doc:`WPILib data logs </docs/software/telemetry/datalog>` (``.wpilog``) or view live data from a robot or simulator over :doc:`NetworkTables </docs/software/networktables/networktables-intro>`. Studio opens logs from any WPILib project, with or without the DogLog library.

[Open DogLog Studio in your browser](https://doglog.studio) or [download the desktop app](https://doglog.dev/#studio).

To graph a value, open a log file and select :guilabel:`New dashboard`. Then double-click an entry in the sidebar on the right.

.. note:: Where was the robot when its arm reached its lowest angle? Follow the [DogLog Studio tutorial](https://doglog.dev/studio/getting-started) to find out using a sample match log.

## Examples

- Compare a shooter's target and measured speeds on one graph
- Calculate the speed error by subtracting the measured speed from the target
- Click a point on a graph to see the robot's position and heading at that moment
- Adjust a controller gain over NetworkTables and watch how the mechanism responds
- Share a dashboard so teammates can use the same layout to review different runs

.. image:: images/doglog-studio.jpg
   :alt: DogLog Studio's Match overview shows a 3D field, a graph of target and measured shooter speeds, and a robot model above the playback timeline.
