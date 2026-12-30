# Driver Station Debug Graph

The debug graph shows the timing of the Driver Station control loop and user interface (UI) loop alongside the network ping time.

## Opening Debug Graph

Open :guilabel:`Settings` (the gear icon), select :guilabel:`More` and scroll down to :guilabel:`Show Debug Graph`. Turn it on to replace the standard graph on the Graph tab. Turn it off to return to the battery and connection data.

.. image:: images/debug-graph/show-debug-graph.png
   :alt: Show Debug Graph switched on under Settings, More.
   :width: 480

## Viewing Debug Graph

.. image:: images/debug-graph/debug-graph.png
   :alt: The debug graph with Loop and UI on the left scale and Loop D, UI D and Ping on the right scale.
   :width: 480

All five traces show times in milliseconds. The arrows in the legend indicate which scale to read.

- **Loop** (red) and **UI** (purple) use the left axis. They show how long the control loop and UI loop take to run.
- **Loop D** (orange) and **UI D** (yellow) use the right axis. They show the time between the starts of consecutive iterations of each loop.
- **Ping** (green) also uses the right axis. It shows the round-trip time between the DS and the robot controller.

Look for changes in the spacing between loop iterations or sustained increases in runtime. Occasional spikes can occur during normal operation.
