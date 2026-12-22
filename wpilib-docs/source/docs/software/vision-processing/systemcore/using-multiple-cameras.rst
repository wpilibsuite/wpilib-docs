# Using Multiple Cameras

## Switching the Driver Views

If you're interested in just switching what the driver sees, you can change the camera used by the camera server dynamically. If you open a stream viewer nominally to camera1, the robot code will change the stream contents to either camera1 or camera2 based on the joystick trigger.

.. tab-set-code::

    ```java
    UsbCamera camera1;
    UsbCamera camera2;
    VideoSink server;
    Joystick joy1 = new Joystick(0);

    public Robot() {
        CameraServer.initialize();
        camera1 = CameraServer.startAutomaticCapture(0);
        camera2 = CameraServer.startAutomaticCapture(1);
        server = CameraServer.getServer();
    }
    @Override
    public void teleopPeriodic() {
        if (joy1.getTriggerPressed()) {
            System.out.println("Setting camera 2");
            server.setSource(camera2);
        } else if (joy1.getTriggerReleased()) {
            System.out.println("Setting camera 1");
            server.setSource(camera1);
        }
    }
    ```

    ```c++
    wpi::cs::UsbCamera camera1;
    wpi::cs::UsbCamera camera2;
    wpi::cs::VideoSink server;
    wpi::Joystick joy1{0};
    bool prevTrigger = false;
    Robot() {
      wpi::CameraServer::Initialize();
      camera1 = wpi::CameraServer::StartAutomaticCapture(0);
      camera2 = wpi::CameraServer::StartAutomaticCapture(1);
      server = wpi::CameraServer::GetServer();
    }
    void TeleopPeriodic() override {
      if (joy1.GetTrigger() && !prevTrigger) {
        std::cout << "Setting Camera 2" << std::endl;
        server.SetSource(camera2);
      } else if (!joy1.GetTrigger() && prevTrigger) {
        std::cout << "Setting Camera 1" << std::endl;
        server.SetSource(camera1);
      }
      prevTrigger = joy1.GetTrigger();
    }
    ```

    ```python
    # Switching the source from robot code isn't possible in Python, because
    # CameraServer runs in a separate process from the robot code
    ```

## Keeping Streams Open

By default, the cscore library is pretty aggressive in turning off cameras not in use. What this means is that when you switch cameras, it may disconnect from the camera not in use, so switching back will have some delay as it reconnects to the camera. To keep both camera connections open, use the ``SetConnectionStrategy()`` method to tell the library to keep the streams open, even if you aren't using them.

.. tab-set::

  .. tab-item:: Java
    :sync: tabcode-java

    ```java
    UsbCamera camera1;
    UsbCamera camera2;
    VideoSink server;
    Joystick joy1 = new Joystick(0);

    public Robot() {
        CameraServer.initialize();
        camera1 = CameraServer.startAutomaticCapture(0);
        camera2 = CameraServer.startAutomaticCapture(1);
        server = CameraServer.getServer();
        camera1.setConnectionStrategy(ConnectionStrategy.KEEP_OPEN);
        camera2.setConnectionStrategy(ConnectionStrategy.KEEP_OPEN);
    }
    @Override
    public void teleopPeriodic() {
        if (joy1.getTriggerPressed()) {
            System.out.println("Setting camera 2");
            server.setSource(camera2);
        } else if (joy1.getTriggerReleased()) {
            System.out.println("Setting camera 1");
            server.setSource(camera1);
        }
    }
    ```

  .. tab-item:: C++
    :sync: tabcode-c++

    ```c++
    wpi::cs::UsbCamera camera1;
    wpi::cs::UsbCamera camera2;
    wpi::cs::VideoSink server;
    wpi::Joystick joy1{0};
    bool prevTrigger = false;
    Robot() {
      wpi::CameraServer::Initialize();
      camera1 = wpi::CameraServer::StartAutomaticCapture(0);
      camera2 = wpi::CameraServer::StartAutomaticCapture(1);
      server = wpi::CameraServer::GetServer();
      camera1.SetConnectionStrategy(wpi::cs::VideoSource::ConnectionStrategy::CONNECTION_KEEP_OPEN);
      camera2.SetConnectionStrategy(wpi::cs::VideoSource::ConnectionStrategy::CONNECTION_KEEP_OPEN);
    }
    void TeleopPeriodic() override {
      if (joy1.GetTrigger() && !prevTrigger) {
        std::cout << "Setting Camera 2" << std::endl;
        server.SetSource(camera2);
      } else if (!joy1.GetTrigger() && prevTrigger) {
        std::cout << "Setting Camera 1" << std::endl;
        server.SetSource(camera1);
      }
      prevTrigger = joy1.GetTrigger();
    }
    ```

  .. tab-item:: PYTHON
    :sync: tabcode-python

    .. note:: Python requires you to place your image processing code in a separate file from your robot code. You can create ``robot.py`` and ``vision.py`` in the same directory.

    ``robot.py`` contents:

    ```python
    import wpilib
    class MyRobot(wpilib.TimedRobot):
        def __init__(self):
            super().__init__()
            wpilib.CameraServer.launch("vision.py:main")
    ```

    ``vision.py`` contents:

    ```python
    from cscore import CameraServer, VideoSource
    def main():
        CameraServer.enable_logging()
        camera1 = CameraServer.start_automatic_capture(0)
        camera2 = CameraServer.start_automatic_capture(1)
        camera1.set_connection_strategy(VideoSource.ConnectionStrategy.CONNECTION_KEEP_OPEN)
        camera2.set_connection_strategy(VideoSource.ConnectionStrategy.CONNECTION_KEEP_OPEN)
        CameraServer.wait_forever()
    ```

    ``pyproject.toml`` contents (this only shows the portions you need to update):

    ```toml
    [tool.robotpy]
    ...
    # Add cscore to the components list
    components = ["cscore"]
    ```

.. note::
    If both cameras are USB, you may run into USB bandwidth limitations with higher resolutions, as in both of these cases Systemcore is going to be streaming data from both cameras simultaneously (for a short period when switching, and continuously when keeping streams open). It is theoretically possible for the library to avoid this simultaneity when switching, but this is not currently implemented.

    Different cameras report bandwidth usage differently. The library will tell you if you're hitting the limit; you'll get this error message:

    ```text
    could not start streaming due to USB bandwidth limitations;
    try a lower resolution or a different pixel format
    (VIDIOC_STREAMON: No space left on device)
    ```

    If you're keeping streams open, it will give you this error during the ``Robot`` constructor. Thus you should just try your desired resolution and adjust as necessary until you both don't get that error and don't exceed the radio bandwidth limitations.
