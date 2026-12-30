# Driver Station Debug Graph

The FIRST Driver Station has a debug graph to help diagnose robot control issues.

## Opening Debug Graph

To show the debug graph, select the gear icon for the Settings tab, click :guilabel:`More` and turn on :guilabel:`Show Debug Graph`. The debug graph will replace the default graph on the Graph tab.

.. image:: images/debug-graph/show-debug-graph.png
   :alt: Show Debug Graph switched on under Settings, More.
   :width: 480

## Viewing Debug Graph

The Debug Graph shows the timing of the driver station control-loops, UI loops, and ping, as shown below. When the Driver Station and Robot Controller are operating as expected, the graph should show generally low and consistent values, potentially with occasional spikes.

.. image:: images/debug-graph/debug-graph.png
   :alt: The debug graph with Loop and UI on the left scale and Loop D, UI D and Ping on the right scale.
   :width: 480

All times are shown in milliseconds. The arrows in the legend indicate which axis to read for each line.

1. Control-loop runtime (red, **Loop**) - displays the time each control loop takes.
2. UI loop runtime (purple, **UI**) - displays the time each UI loop takes.
3. Control-loop period (orange, **Loop D**) - displays the time between the starts of consecutive control loops.
4. UI loop period (yellow, **UI D**) - displays the time between the starts of consecutive UI loops.
5. Ping (green) - displays the round-trip time between the Driver Station and Robot Controller.
