# Using CAN Devices

:term:`CAN` has many advantages over other methods of connection between the robot controller and peripheral devices.

- CAN connections are daisy-chained from device to device, which often results in much shorter wire runs than having to wire each device to Systemcore itself.

- Much more data can be sent over a CAN connection than over a :term:`PWM` connection - thus, CAN motor controllers are capable of a much more expansive feature-set than are PWM motor controllers.

- CAN is bi-directional, so CAN motor controllers can send data back to Systemcore, again facilitating a more expansive feature-set than can be offered by PWM Controllers.

## Choosing a CAN Bus

Systemcore has five separate CAN buses, labeled S0 through S4. When you create a CAN device in code, use the ``CANPort`` enum to say which bus it's connected to: ``CAN_S0`` through ``CAN_S4`` match the labels on Systemcore. ``CAN_D0`` through ``CAN_D19`` are the buses on Motioncore.

This example uses a REV Power Distribution Hub connected to S0 and a Pneumatic Hub connected to S1:

.. tab-set-code::

   ```java
   PowerDistribution powerDistribution = new PowerDistribution(CANPort.CAN_S0, 1, ModuleType.REV);
   PneumaticHub pneumaticHub = new PneumaticHub(CANPort.CAN_S1);
   ```

   ```c++
   wpi::PowerDistribution powerDistribution{wpi::CANPort::CAN_S0, 1, wpi::PowerDistribution::ModuleType::REV};
   wpi::PneumaticHub pneumaticHub{wpi::CANPort::CAN_S1};
   ```

   ```python
   from wpilib import CANPort, PneumaticHub, PowerDistribution
   power_distribution = PowerDistribution(CANPort.CAN_S0, 1, PowerDistribution.ModuleType.REV)
   pneumatic_hub = PneumaticHub(CANPort.CAN_S1)
   ```

- If the code can't find a device, check that the bus in your code matches the port the device is plugged into.
- Put a motor controller on the same bus as any device it relies on, such as a remote sensor or a motor controller that it follows.
- Give every device of the same type its own CAN ID, even if they are on different buses. Many vendor libraries don't require this, but it's good practice in case you move a device to another bus later. WPILib currently reports an error if two pneumatics or power distribution devices of the same type use the same ID.
- CAN FD is a faster version of CAN. For 2027, CTR Electronics' [experimental CAN FD support](https://v6.docs.ctr-electronics.com/en/latest/docs/installation/installation-frc.html) only works on S2. The other buses support CAN FD at 5 Mbit/s, but vendor support may be very limited for 2027.
- Vendor libraries have their own way to choose the bus. See your vendor's documentation.
- Each bus needs a terminating resistor at the far end. See :external+frc:doc:`CAN Wiring Basics <docs/hardware/hardware-basics/can-wiring-basics>`.

## CAN Device Classes

CAN devices generally have their own WPILib classes.  The following sections will describe the use of several of these classes.
