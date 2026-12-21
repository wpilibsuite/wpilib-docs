# Python Installation Guide

This guide is intended for Python teams. Java and C++ teams can skip to :doc:`wpilib-setup`.

## Prerequisites

You must install a supported version of Python on a supported operating system. Every year we upgrade RobotPy to the latest available version of Python. In 2027 we support Python 3.12/3.13/3.14/3.15, but only 3.15 is available for the Systemcore.

Supported Operating Systems and Architectures:
 * Windows 11, 64 bit only. Arm-based Windows 11 is unsupported.
 * Debian 13 'Trixie', 64 bit only.
 * Ubuntu 26.04, 64 bit only.
 * macOS 15 or higher, both Intel and Arm.

.. note:: Linux distributions other than those mentioned above that contain glibc >= 2.41 may work, but are unsupported.

.. warning:: [Windows 10 support from Microsoft ended in October 2025](https://www.microsoft.com/en-us/windows/end-of-support). While we will not explicitly block Windows 10 from being used, future releases may inadvertently break compatibility with Windows 10. We will not postpone these changes in order to maintain Windows 10 compatibility, and Windows 10 support may break as a result.

On Windows and macOS, we recommend using the official Python installers distributed by python.org.

* [Python for Windows](https://www.python.org/downloads/windows/)
* [Python for macOS](https://www.python.org/downloads/mac-osx/)

## Install RobotPy

Once you have installed Python, you can use pip to install RobotPy on your development computer.

.. tab-set::

   .. tab-item:: Windows
      :sync: windows

      .. note:: If you previously installed a pre-2024 or 2024 beta version of RobotPy, you should first uninstall RobotPy via ``py -m pip uninstall robotpy`` before upgrading.

      .. warning:: On Windows, the [Visual Studio 2026 redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170#latest-supported-redistributable-version) package is required to be installed.

      Run the following command from cmd or PowerShell to install the core RobotPy packages:

      ```sh
      py -3 -m pip install robotpy
      ```

      To upgrade, you can run this:

      ```sh
      py -3 -m pip install --upgrade robotpy
      ```

      If you don't have administrative rights on your computer, either use [virtualenv/virtualenvwrapper-win](https://docs.python-guide.org/en/latest/dev/virtualenvs/), or you can install to the user site-packages directory:

      ```sh
      py -3 -m pip install --user robotpy
      ```

   .. tab-item:: macOS
      :sync: macos

      .. note:: If you previously installed a pre-2024 or 2024 beta version of RobotPy, you should first uninstall RobotPy via ``python3 -m pip uninstall robotpy`` before upgrading.

      On a macOS system that has pip installed, just run the following command from the Terminal application (may require admin rights):

      ```sh
      python3 -m pip install robotpy
      ```

      To upgrade, you can run this:

      ```sh
      python3 -m pip install --upgrade robotpy
      ```

      If you don't have administrative rights on your computer, either use `virtualenv/virtualenvwrapper <http://docs.python-guide.org/en/latest/dev/virtualenvs/>`_, or you can install to the user site-packages directory:

      ```sh
      python3 -m pip install --user robotpy
      ```

   .. tab-item:: Linux
      :sync: linux

      .. note:: If you previously installed a pre-2024 or 2024 beta version of RobotPy, you should first uninstall RobotPy via ``python3 -m pip uninstall robotpy`` before upgrading.

      RobotPy distributes manylinux binary wheels on PyPI. However, installing these requires a distro that has glibc 2.35 or newer, and an installer that implements :pep:`600`, such as pip 20.3 or newer. You can check your version of pip with the following command:

      ```sh
      python3 -m pip --version
      ```

      If you need to upgrade your version of pip, it is highly recommended to use a [virtual environment](https://packaging.python.org/guides/installing-using-pip-and-virtual-environments/).

      If you have a compatible version of pip, you can simply run:

      ```sh
      python3 -m pip install robotpy
      ```

      To upgrade, you can run this:

      ```sh
      python3 -m pip install --upgrade robotpy
      ```

      If you manage to install the packages and get the following error or something similar, your system is most likely not compatible with RobotPy::

         OSError: /usr/lib/x86_64-linux-gnu/libstdc++.so.6: version `GLIBCXX_3.4.22' not found (required by /usr/local/lib/python3.7/dist-packages/wpiutil/lib/libwpiutil.so)

   .. tab-item:: Linux ARM Coprocessor
      :sync: linux-arm

      We publish prebuilt wheels on artifactory, which can be downloaded by giving the ``--extra-index-url`` option to pip:

      ```sh
      python3 -m pip install --extra-index-url=https://wpilib.jfrog.io/artifactory/api/pypi/wpilib-python-release-2025/simple robotpy
      ```

      **source install**

      Alternatively, if you have a C++23 compiler installed, you may be able to use pip to install RobotPy from source.

      .. warning:: It may take a very long time to install!

      .. warning:: Mixing our pre-built wheels with source installs may cause runtime errors. This is due to internal ABI incompatibility between compiler versions.

         Our ARM wheels are built for Debian 13 (Trixie) with GCC 14.

      If you need to build with a specific compiler version, you can specify them using the ``CC`` and ``CXX`` environment variables:

      ```sh
      export CC=gcc-14 CXX=g++-14
      ```
