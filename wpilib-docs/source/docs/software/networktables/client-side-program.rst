:orphan:

.. include:: <isonum.txt>

# Creating a Client-side Program

.. todo:: This page is hidden from the navigation until there is an updated way to build a client-side program for 2027. The build files in the StandaloneAppSamples repository no longer work.

If all you need to do is have your robot program communicate with a :term:`COTS` coprocessor or a dashboard running on the Driver Station laptop, then the previous examples of writing robot programs are sufficient. But if you would like to write some custom client code that would run on the driver station or on a coprocessor then you need to know how to build :term:`NetworkTables` programs for those (non-Systemcore) platforms.

A basic client program looks like the following example.

.. tab-set::

    .. tab-item:: Java
        :sync: Java

        ```java
        import org.wpilib.networktables.DoubleSubscriber;
        import org.wpilib.networktables.NetworkTable;
        import org.wpilib.networktables.NetworkTableInstance;
        public class Program {
            public static void main(String[] args) {
                // the NetworkTables native library is loaded automatically; it must be
                // on the java.library.path
                new Program().run();
            }
            public void run() {
                NetworkTableInstance inst = NetworkTableInstance.getDefault();
                NetworkTable table = inst.getTable("datatable");
                DoubleSubscriber xSub = table.getDoubleTopic("x").subscribe(0.0);
                DoubleSubscriber ySub = table.getDoubleTopic("y").subscribe(0.0);
                inst.startClient("example client");
                inst.setServerTeam(TEAM); // where TEAM="190", "294", etc, or use inst.setServer("hostname") or similar
                inst.startDSClient(); // recommended if running on DS computer; this gets the robot IP from the DS
                while (true) {
                    try {
                        Thread.sleep(1000);
                    } catch (InterruptedException ex) {
                        System.out.println("interrupted");
                        return;
                    }
                    double x = xSub.get();
                    double y = ySub.get();
                    System.out.println("X: " + x + " Y: " + y);
                }
            }
        }
        ```

    .. tab-item:: C++
        :sync: C++

        ```c++
        #include <chrono>
        #include <thread>
        #include <wpi/nt/NetworkTableInstance.hpp>
        #include <wpi/nt/NetworkTable.hpp>
        #include <wpi/nt/DoubleTopic.hpp>
        #include <wpi/util/print.hpp>
        int main() {
          auto inst = wpi::nt::NetworkTableInstance::GetDefault();
          auto table = inst.GetTable("datatable");
          auto xSub = table->GetDoubleTopic("x").Subscribe(0.0);
          auto ySub = table->GetDoubleTopic("y").Subscribe(0.0);
          inst.StartClient("example client");
          inst.SetServerTeam(TEAM);  // where TEAM="190", "294", etc, or use inst.SetServer("hostname") or similar
          inst.StartDSClient();  // recommended if running on DS computer; this gets the robot IP from the DS
          while (true) {
            using namespace std::chrono_literals;
            std::this_thread::sleep_for(1s);
            double x = xSub.Get();
            double y = ySub.Get();
            wpi::util::print("X: {} Y: {}\n", x, y);
          }
        }
        ```

    .. tab-item:: C++ (Handle-based)
        :sync: C++ (Handle-based)

        ```c++
        #include <chrono>
        #include <thread>
        #include <wpi/nt/ntcore_cpp.hpp>
        #include <wpi/util/print.hpp>
        int main() {
          NT_Inst inst = wpi::nt::GetDefaultInstance();
          NT_Subscriber xSub =
              wpi::nt::Subscribe(wpi::nt::GetTopic(inst, "/datatable/x"), NT_DOUBLE, "double");
          NT_Subscriber ySub =
              wpi::nt::Subscribe(wpi::nt::GetTopic(inst, "/datatable/y"), NT_DOUBLE, "double");
          wpi::nt::StartClient(inst, "example client");
          wpi::nt::SetServerTeam(inst, TEAM, 0);  // where TEAM="190", "294", etc, or use wpi::nt::SetServer(inst, "hostname", 0) or similar
          wpi::nt::StartDSClient(inst, 0);  // recommended if running on DS computer; this gets the robot IP from the DS
          while (true) {
            using namespace std::chrono_literals;
            std::this_thread::sleep_for(1s);
            double x = wpi::nt::GetDouble(xSub, 0.0);
            double y = wpi::nt::GetDouble(ySub, 0.0);
            wpi::util::print("X: {} Y: {}\n", x, y);
          }
        }
        ```

    .. tab-item:: Python
        :sync: Python


        ```python
        #!/usr/bin/env python3
        import ntcore
        import time
        if __name__ == "__main__":
            inst = ntcore.NetworkTableInstance.get_default()
            table = inst.get_table("datatable")
            x_sub = table.get_double_topic("x").subscribe(0)
            y_sub = table.get_double_topic("y").subscribe(0)
            inst.start_client("example client")
            inst.set_server_team(TEAM) # where TEAM="190", "294", etc, or use inst.set_server("hostname") or similar
            inst.start_ds_client() # recommended if running on DS computer; this gets the robot IP from the DS
            while True:
                time.sleep(1)
                x = x_sub.get()
                y = y_sub.get()
                print(f"X: {x} Y: {y}")
        ```

In this example an instance of NetworkTables is created and subscribers are created to reference the values of "x" and "y" from a table called "datatable".

Then this instance is started as a NetworkTables client with the team number (Systemcore is always the server). Additionally, if the program is running on the Driver Station computer, by using the startDSClient() method, NetworkTables will get the robot IP address from the Driver Station.

Then this sample program simply loops once a second and gets the values for x and y and prints them on the console. In a more realistic program, the client might be processing or generating values for the robot to consume.

### Building using Gradle

Example build.gradle files are provided in the [StandaloneAppSamples Repository](https://github.com/wpilibsuite/StandaloneAppSamples). Update the GradleRIO version to correspond to the desired WPILib version.

.. tab-set::

    .. tab-item:: Java
        :sync: Java

        .. rli:: https://raw.githubusercontent.com/wpilibsuite/StandaloneAppSamples/9020718b022ba220a2c5cc04ad12714d06e7a141/Java/build.gradle
            :language: groovy
            :linenos:
            :emphasize-lines: 5

    .. tab-item:: C++
        :sync: C++

        Uncomment the appropriate platform as highlighted.

        .. rli:: https://raw.githubusercontent.com/wpilibsuite/StandaloneAppSamples/9020718b022ba220a2c5cc04ad12714d06e7a141/Cpp/build.gradle
            :language: groovy
            :linenos:
            :emphasize-lines: 3, 14-15, 20-22

### Building Python

For Python, refer to the RobotPy install documentation.
