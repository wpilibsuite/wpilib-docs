# pyproject.toml usage

.. note:: RobotPy projects are not required to have a ``pyproject.toml``, but when you run ``robotpy sync`` one will automatically be created for you.

``pyproject.toml`` has become a standard way to store build and tooling configuration for Python projects. The ``[tool.XXX]`` section(s) of the [TOML](https://toml.io) file is a place where tools can store their configuration information.

Currently RobotPy only stores deployment related information in ``pyproject.toml``, in the ``[tool.robotpy]`` section. Users can customize the other sections however they want, and ``robotpy`` will ignore them.

The ``pyproject.toml`` file looks something like this:

```toml
#
# Use this configuration file to control what RobotPy packages are installed
# on your Systemcore
#
[tool.robotpy]
# Version of robotpy this project depends on
robotpy_version = "2027.1.0b1"
# Which optional robotpy components should be installed?
# -> equivalent to `pip install robotpy[extra1, ...]
components = [
    # "all",
    # "apriltag",
    # "commands2",
    # "cscore",
    # "romi",
    # "sim",
    # "xrp",
]
# Other pip packages to install, such as vendor packages (each element
# is equivalent to a line in requirements.txt)
requires = []
```

Each of the following will instruct the deploy process to install packages to Systemcore:

``robotpy_version`` is the version of the ``robotpy`` PyPI package that this robot code depends on.

``components`` defines extra RobotPy components that can be installed, as only the core RobotPy libraries are installed by default.

.. note:: ``components`` is equivalent to ``robotpy_extras`` in prior years

``requires`` is a list of strings, and each item is equivalent to a line of a [requirements.txt](https://pip.pypa.io/en/stable/reference/requirements-file-format/) file. You can install any pure python packages on Systemcore and they will likely work, but any packages that have binary dependencies must have wheels built for Systemcore (64-bit ARM Linux, ``linux_aarch64``). For example, if you needed to use ``numpy`` in your robot code:

```toml
[tool.robotpy]
...
requires = ["numpy"]
```

Binary packages are downloaded from [PyPI](https://pypi.org) or the [WPILib Artifactory server](https://wpilib.jfrog.io/ui/native/wpilib-python-release-2027/).
