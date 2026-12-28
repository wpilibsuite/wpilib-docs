# Writing a Simple NetworkTables Robot Program

In a robot program, a NetworkTables server is automatically started on the default instance. So it's only necessary to get the default instance to start publishing or subscribing and have it visible over the network.

The example robot program below publishes incrementing X and Y values to a table named ``datatable``. The values for X and Y can be easily viewed using the OutlineViewer program that shows the NetworkTables hierarchy and all the values associated with each topic.

.. tab-set-code::

    ```java
    import org.wpilib.framework.TimedRobot;
    import org.wpilib.networktables.DoublePublisher;
    import org.wpilib.networktables.NetworkTable;
    import org.wpilib.networktables.NetworkTableInstance;
    public class Robot extends TimedRobot {
      DoublePublisher xPub;
      DoublePublisher yPub;

      public Robot() {
        // Get the default instance of NetworkTables that was created automatically
        // when the robot program starts
        NetworkTableInstance inst = NetworkTableInstance.getDefault();
        // Get the table within that instance that contains the data. There can
        // be as many tables as you like and exist to make it easier to organize
        // your data. In this case, it's a table called datatable.
        NetworkTable table = inst.getTable("datatable");
        // Start publishing topics within that table that correspond to the X and Y values
        // for some operation in your program.
        // The topic names are actually "/datatable/x" and "/datatable/y".
        xPub = table.getDoubleTopic("x").publish();
        yPub = table.getDoubleTopic("y").publish();
      }

      double x = 0;
      double y = 0;
      public void teleopPeriodic() {
        // Publish values that are constantly increasing.
        xPub.set(x);
        yPub.set(y);
        x += 0.05;
        y += 1.0;
      }
    }
    ```

    ```c++
    #include <wpi/framework/TimedRobot.hpp>
    #include <wpi/nt/DoubleTopic.hpp>
    #include <wpi/nt/NetworkTable.hpp>
    #include <wpi/nt/NetworkTableInstance.hpp>
    class Robot : public wpi::TimedRobot {
     public:
      wpi::nt::DoublePublisher xPub;
      wpi::nt::DoublePublisher yPub;
      Robot() {
        // Get the default instance of NetworkTables that was created automatically
        // when the robot program starts
        auto inst = wpi::nt::NetworkTableInstance::GetDefault();
        // Get the table within that instance that contains the data. There can
        // be as many tables as you like and exist to make it easier to organize
        // your data. In this case, it's a table called datatable.
        auto table = inst.GetTable("datatable");
        // Start publishing topics within that table that correspond to the X and Y values
        // for some operation in your program.
        // The topic names are actually "/datatable/x" and "/datatable/y".
        xPub = table->GetDoubleTopic("x").Publish();
        yPub = table->GetDoubleTopic("y").Publish();
      }
      double x = 0;
      double y = 0;
      void TeleopPeriodic() override {
        // Publish values that are constantly increasing.
        xPub.Set(x);
        yPub.Set(y);
        x += 0.05;
        y += 1.0;
      }
    };
    int main() {
      return wpi::StartRobot<Robot>();
    }
    ```

    ```python
    import ntcore
    import wpilib
    class EasyNetworkTableExample(wpilib.TimedRobot):
        def __init__(self) -> None:
            super().__init__()
            # Get the default instance of NetworkTables that was created automatically
            # when the robot program starts
            inst = ntcore.NetworkTableInstance.get_default()
            # Get the table within that instance that contains the data. There can
            # be as many tables as you like and exist to make it easier to organize
            # your data. In this case, it's a table called datatable.
            table = inst.get_table("datatable")
            # Start publishing topics within that table that correspond to the X and Y values
            # for some operation in your program.
            # The topic names are actually "/datatable/x" and "/datatable/y".
            self.xPub = table.get_double_topic("x").publish()
            self.yPub = table.get_double_topic("y").publish()
            self.x = 0
            self.y = 0
        def teleop_periodic(self) -> None:
            # Publish values that are constantly increasing.
            self.xPub.set(self.x)
            self.yPub.set(self.y)
            self.x += 0.05
            self.y += 1.0
    ```

