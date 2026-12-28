# Deploy Python program to Systemcore

.. note:: Before deploying the code to your robot, you must start by installing RobotPy on your computer

          In particular, it is expected that you have run ``robotpy sync`` to download all of the Systemcore python dependencies.

.. tab-set::

   .. tab-item:: Windows
      :sync: windows

      ```sh
      py -3 -m robotpy deploy
      ```

   .. tab-item:: macOS
      :sync: macos

      ```sh
      python3 -m robotpy deploy
      ```

   .. tab-item:: Linux
      :sync: linux

      ```sh
      python3 -m robotpy deploy
      ```

When you execute the ``robotpy deploy`` subcommand, it will do the following:

* Run ``pytest`` tests on your code (will exit if they fail)
* Install Python on Systemcore (if not already present)
* Install python packages on Systemcore as specified by your ``pyproject.toml`` (if not already present)
* Copy the entire robot project directory to Systemcore and execute it

.. warning:: Avoid powering off the robot while deploying robot code. Interrupting the deployment process can corrupt the Systemcore filesystem and prevent your code from working until Systemcore is :doc:`re-imaged </docs/getting-started/zero-to-motion/imaging-your-systemcore>`.

When successful, you will see a ``SUCCESS: Deploy was successful!`` message.

You can watch your robot code's output (and see any problems) with netconsole by using the Driver Station Logs tab or [pynetconsole](https://github.com/robotpy/pynetconsole). You can use netconsole and the normal WPILib tools to interact with the running robot code.

.. seealso:: :doc:`/docs/programming/vscode-overview/viewing-console-output`

**Immediate feedback via Netconsole**

When deploying the code to Systemcore, you can have immediate feedback by adding the option :guilabel:`--nc`. This will cause the deploy command to show your program's console output, by launching a netconsole listener.

.. tab-set::

   .. tab-item:: Windows
      :sync: windows

      ```sh
      py -3 -m robotpy deploy --nc
      ```

   .. tab-item:: macOS
      :sync: macos

      ```sh
      python3 -m robotpy deploy --nc
      ```

   .. tab-item:: Linux
      :sync: linux

      ```sh
      python3 -m robotpy deploy --nc
      ```

.. note:: Viewing netconsole output requires the driver station software to be connected to your robot

**Skipping Tests**

In the event that the tests are failing but you want to upload the code anyway, you can skip them by adding the option :guilabel:`--skip-tests`.

.. tab-set::

   .. tab-item:: Windows
      :sync: windows

      ```sh
      py -3 -m robotpy deploy --skip-tests
      ```

   .. tab-item:: macOS
      :sync: macos

      ```sh
      python3 -m robotpy deploy --skip-tests
      ```

   .. tab-item:: Linux
      :sync: linux

      ```sh
      python3 -m robotpy deploy --skip-tests
      ```

