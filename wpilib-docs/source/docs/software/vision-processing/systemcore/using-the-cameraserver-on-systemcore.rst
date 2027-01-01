# Using the CameraServer on Systemcore

.. note:: CameraServer is provided as a WPILib vendordep. In Java and C++, install the ``CameraServer`` vendordep with the :doc:`Dependency Manager </docs/software/vscode-overview/3rd-party-libraries>`, then call ``CameraServer.initialize()`` (Java) / ``wpi::CameraServer::Initialize()`` (C++) once in the ``Robot`` constructor before using CameraServer. In Python, add ``cscore`` to the ``components`` list in ``pyproject.toml``.

.. important:: Systemcore runs Limelight vision on USB cameras by default. Before you use a camera with CameraServer, disable the vision instance for its USB port on the :ref:`Configure & Update <docs/controls-overviews/systemcore-info/systemcore-web-dashboard:Configure & Update>` page of the web dashboard.

## Simple CameraServer Program

The following program starts automatic capture of a USB camera like the Microsoft LifeCam that is connected to Systemcore. In this mode, the camera will capture frames and send them to the dashboard. To view the images in :doc:`Elastic </docs/software/dashboards/elastic>`, click :guilabel:`Add Widget`, open the :guilabel:`Cameras` tab, and drag the camera onto the dashboard. The images are unprocessed and just forwarded from the camera to the dashboard.

.. tab-set-code::

   .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/quickvision/Robot.java
      :language: java
      :lines: 7-20
      :lineno-match:

   .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/QuickVision/cpp/Robot.cpp
      :language: c++
      :lines: 7-8, 16-19, 21, 26-33

   ```python
   import wpilib


   class MyRobot(wpilib.TimedRobot):
       def __init__(self):
           super().__init__()
           wpilib.CameraServer.launch()
   ```

.. todo:: update RLIs

## Advanced Camera Server Program

In the following example a thread created in ``Robot`` constructor gets the Camera Server instance. Each frame of the video is individually processed, in this case drawing a rectangle on the image using the OpenCV ``rectangle()`` method. The resultant images are then passed to the output stream and sent to the dashboard. You can replace the ``rectangle`` operation with any image processing code that is necessary for your application. You can even annotate the image using OpenCV methods to write targeting information onto the image being sent to the dashboard.

.. tab-set::

   .. tab-item:: Java
      :sync: tabcode-java

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/intermediatevision/Robot.java
         :language: java
         :lines: 7-66
         :lineno-match:

   .. tab-item:: c++
      :sync: tabcode-c++

      .. rli:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/IntermediateVision/cpp/Robot.cpp
         :language: c++
         :lines: 5-26, 28-29, 34, 38-71, 73-79

   .. tab-item:: PYTHON
      :sync: tabcode-python

      Image processing on Systemcore when using Python is slightly different from C++/Java. Instead of using a separate thread, we need to launch the image processing code in a completely separate process.

      .. warning:: Image processing is a CPU intensive task, and because of the Python Global Interpreter Lock (GIL) **we do NOT recommend using cscore directly in your robot process**. Don't do it. Really.

                   For more information on the GIL and its effects, you may wish to read the following resources:

                   * [Python Wiki: Global Interpreter Lock](https://wiki.python.org/moin/GlobalInterpreterLock)
                   * [Efficiently Exploiting Multiple Cores with Python](http://python-notes.curiousefficiency.org/en/latest/python3/multicore_python.html)

      This introduces a number of rules that your image processing code must follow to efficiently and safely run on Systemcore:

      * Your image processing code must be in its own file. It's easiest to just place it next to your ``robot.py``
      * Never import the ``cscore`` package from your robot code, it will just waste memory
      * Never import the ``wpilib`` or ``hal`` packages from your image processing file
      * The camera code will be killed when the ``robot.py`` program exits. If you wish to perform cleanup, you should register an atexit handler.
      * ``robotpy-cscore`` is not installed on Systemcore by default, you need to update your ``pyproject.toml`` file to install it

      .. warning:: ``wpilib`` may not be imported from two programs on Systemcore. If this happens, the second program will attempt to kill the first program.

      Here's what your ``robot.py`` needs to contain to launch the image processing process:

      ```python
      import wpilib


      class MyRobot(wpilib.TimedRobot):
          def __init__(self):
              super().__init__()
              wpilib.CameraServer.launch("vision.py:main")
      ```

      The ``launch("vision.py:main")`` function says to launch ``vision.py`` and call the ``main`` function in that file. Here's what is in ``vision.py``:

      .. rli:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/examples/cscore/intermediate_cameraserver.py
         :language: python
         :lines: 12-48
         :linenos:

      You need to update ``pyproject.toml`` contents to include cscore in the components list (this only shows the portions you need to update):

      ```toml
      [tool.robotpy]
      ...
      # Add cscore to the components list
      components = ["cscore"]
      ```

Notice that in these examples, the ``putVideo()`` (Java) / ``PutVideo()`` (C++) / ``put_video()`` (Python) method writes the video to a named stream. To view that stream in Elastic, drag the stream with that name from the :guilabel:`Cameras` tab. In this case that is "Rectangle".
