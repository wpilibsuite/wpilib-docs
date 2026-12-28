# Download RobotPy for Systemcore

After installing the ``robotpy`` project on your computer, there are a variety of commands available that can be run from the command line via the ``robotpy`` module.

.. seealso:: :doc:`Documentation for RobotPy subcommands </docs/programming/python/subcommands/index>`

If you already have a RobotPy robot project, you can use that to download the pieces needed to run on the Systemcore. If you don't have a project, running this command in an empty directory will initialize a new robot project:

.. tab-set::

   .. tab-item:: Windows
      :sync: windows

      ```sh
      py -3 -m robotpy init
      ```

   .. tab-item:: macOS
      :sync: macos

      ```sh
      python3 -m robotpy init
      ```

   .. tab-item:: Linux
      :sync: linux

      ```sh
      python3 -m robotpy init
      ```

This will create a ``robot.py`` and ``pyproject.toml`` file. The ``robot.py`` file contains a skeleton structure to help you get started writing your robot code. The ``pyproject.toml`` file should be customized and details the requirements needed to run your robot code, among other things.

.. important:: The ``robotpy deploy`` command requires that you have written working robot code. The generated ``robot.py`` is just a starting point - you cannot deploy to the Systemcore until you have implemented your robot-specific code. See the :doc:`RobotPy Programming Guide </docs/programming/python/index>` for information on writing robot code.

.. seealso:: The default ``pyproject.toml`` created for you only contains the version of RobotPy installed on your computer. If you want to enable vendor packages or install other python packages from PyPI, see our :doc:`pyproject.toml documentation </docs/programming/python/pyproject_toml>`

Next run the ``robotpy sync`` subcommand, which will:

* Download Python compiled for Systemcore, if it is not already installed
* Download Systemcore compatible python packages as specified by your ``pyproject.toml``
* Install the packages specified by your ``pyproject.toml`` into your local environment

.. note:: If you aren't using a virtualenv and don't have administrative privileges, the ``robotpy sync`` command accepts a ``--user`` argument to install to the user-specific site-packages directory.

.. tab-set::

   .. tab-item:: Windows
      :sync: windows

      ```sh
      py -3 -m robotpy sync
      ```

   .. tab-item:: macOS
      :sync: macos

      ```sh
      python3 -m robotpy sync
      ```

   .. tab-item:: Linux
      :sync: linux

      ```sh
      python3 -m robotpy sync
      ```

When you deploy your code to the Systemcore, :doc:`the deploy subcommand </docs/programming/python/subcommands/deploy>` will automatically install Python (if needed) and your robot project requirements on the Systemcore as part of the deploy process.
