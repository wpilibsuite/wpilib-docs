.. include:: <isonum.txt>

# Simulation Specific User Interface Elements

WPILib has extended robot simulation to introduce a graphical user interface (GUI) component. This allows teams to easily visualize their robot's inputs and outputs.

.. note:: The Simulation GUI is very similar in many ways to :ref:`Glass <docs/software/dashboards/glass/introduction:Introduction to Glass>`.  Some of the following pages will link to Glass sections that describe elements common to both GUIs.

## Running the GUI

.. image:: images/vscode-run-simulation.png
   :alt: Running simulation via VS Code

You can simply launch the GUI via the :guilabel:`Simulate Robot Code` command palette option.

.. image:: images/vscode-pick-extension.png
   :alt: Picking Sim GUI simulation extension

And the :guilabel:`Sim GUI` option should popup in a new dialog and will be selected by default. Press :guilabel:`Ok`. This will now launch the Simulation GUI.

.. image:: images/sim-gui.png
   :alt: The simulation graphical user interface

.. warning:: You may see a run button next to the WPILib button. This button does not set up simulation appropriately and should not be used. Instead, the menu item shown above :guilabel:`WPILib: Simulate Robot Code` should be used.

   .. image:: images/vscode-run-bad.png
      :alt: Run button to the left of the WPIlib Button

## Using the GUI

### Learning the Layout

.. image:: images/sim-gui-with-labels.png
   :alt: Simulation graphical user interface but with labels

The following items are shown on the simulation GUI by default:

1. **Robot State** - This is the robot's current state or "mode". You can click on the labels to change mode as you would on the normal Driver Station.
2. **Timing** - Shows the values of the Robot's timers and allows the timing to be manipulated.
3. **System Joysticks** - This is a list of joysticks connected to your system currently.
4. **DS** - This is used for simulating information from the Driver Station and the :term:`FMS`, such as whether the FMS is attached, the alliance station, the match time, and game data.
5. **NetworkTables** - This shows the data that has been published to NetworkTables.
6. **Joysticks** - This is joysticks that the robot code can directly pull from.
7. **Other Devices** - This includes devices that do not fall into any of the other categories, such as third party devices that support simulation.
8. **Display** - This shows the text that the robot program writes to the Driver Station display.

The following items can be added from the Hardware menu, but are not shown by default.

1. **Addressable LEDs** - This shows LEDs controlled by the ``AddressableLED`` Class.
2. **Analog Inputs** - This includes any devices that use a Systemcore Smart I/O port as an analog input.
3. **DIO** - (Digital Input Output) This includes any devices that use a Systemcore Smart I/O port as a digital input or output.
4. **Onboard IMU** - This shows the angles, rates, and accelerations from Systemcore's built-in IMU.
5. **Quadrature Encoders** - This will show any instantiated devices that extend or use the ``QuadratureEncoder`` class.
6. **PowerDistributions** - This shows Power Distribution objects.
7. **PWM Outputs** - This is a list of instantiated :term:`PWM` devices. This will appear as many devices as you instantiate in robot code, as well as their outputs.
8. **Solenoids** - This is a list of "connected" solenoids. When you create a solenoid object and push outputs, these are shown here.

### Adding a System Joystick to Joysticks

To add a joystick from the list of system joysticks, simply click and drag a shown joystick under the "System Joysticks" menu to the "Joysticks" menu.

.. image:: images/sim-gui-dragging-joysticks.png
   :alt: Dragging a joystick from System Joysticks to Joysticks

.. note:: Like the FIRST Driver Station, the WPILib simulator automatically maps recognized gamepads to the standard gamepad layout, using the same mappings as the Driver Station, so a gamepad's buttons and axes match between simulation and the robot. Joysticks that were mapped show ``Gamepad: Yes`` in the "Joysticks" menu.

### Using the Keyboard as a Joystick

You add a keyboard to the list of system joysticks by clicking and dragging one of the keyboard items (e.g. Keyboard 0) just like a joystick above.  To edit the settings of the keyboard go to the :guilabel:`DS` item in the menu bar then choose :guilabel:`Keyboard 0 Settings`.  This allows you to control which keyboard buttons control which axis.  This is a common example of how to make the keyboard similar to a split sticks arcade drive on an Xbox controller (uses axis 1 & 4):

.. image:: images/xboxkeyboard.png
   :alt: How to configure the keyboard so it acts similar to an Xbox controller.

### Modifying Other Devices Inputs

Devices that support simulation, such as many third party devices, show up in the "Other Devices" menu. A drop down menu is then exposed for each device that shows its simulated values. Many of these values can be changed, and your robot code can use them on-the-fly.

## Determining Simulation from Robot Code

In cases where vendor libraries do not compile when running the robot simulation, you can wrap their content with ``RobotBase.isReal()`` which returns a ``boolean``.

.. tab-set-code::

   ```java
   TalonSRX motorLeft;
   TalonSRX motorRight;
   public Robot() {
    if (RobotBase.isReal()) {
      motorLeft = new TalonSRX(0);
      motorRight = new TalonSRX(1);
    }
   }
   ```

.. note:: Reassigning value types in C++ requires move or copy assignment; vendors classes that both do not support the SIM and lack a move or copy assignment operator cannot be worked around with conditional allocation unless a pointer is used, instead of a value type.

## Changing View Settings

The :guilabel:`View` menu item contains :guilabel:`Zoom` and :guilabel:`Style` settings that can be customized. The :guilabel:`Zoom` option dictates the size of the text in the application whereas the :guilabel:`Style` option allows you to select between the ``Classic``, ``Light``, and ``Dark`` modes.

An example of the ``Dark`` style setting is below:

.. image:: /docs/software/dashboards/glass/images/glass-dark-mode.png

## Clearing Application Data

Application data for the Simulation GUI, including widget sizes and positions as well as other custom information for widgets is stored in the ``simgui.json``, ``simgui-window.json``, and ``simgui-ds.json`` files. These files are stored in the root of the project directory that the simulation is run from.

These configuration files can simply be deleted to restore the Simulation GUI to a "clean slate".
