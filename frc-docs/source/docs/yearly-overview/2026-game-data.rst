.. include:: <isonum.txt>

# 2026 Game Data Details

In the 2026 *FIRST*\ |reg| Robotics Competition game, the first goal to go inactive is determined by the alliance that scores more Fuel in Auto. The field will transmit the alliance to all 6 teams using Game Data. This page details the timing and structure of the sent data and provides examples of how to access it in the three supported programming languages.

## The Data

### Timing

Data is sent to both alliances simultaneously after Fuel scored in Auto is finished being assessed, approximately 3 seconds after the end of Auto. Between the beginning of the match and this point, the Game Data will be an empty string.

### Data format

The alliance will be provided as a single character representing the color of the alliance whose goal will go inactive first (i.e. 'R' = red, 'B' = blue). This alliance's goal will be active in Shifts 2 and 4.

## Testing Game Specific Data

You can test your Game Specific Data code without :external+wpilib:term:`FMS` by using the Driver Station. Open :guilabel:`Settings` > :guilabel:`General` and enter the desired test string in the :guilabel:`Game Data` text field. For example, enter ``R`` to test what happens when the red alliance's goal goes inactive first, or ``B`` for the blue alliance. In :guilabel:`Tele` mode, the Driver Station sends the data to the robot as you enter it.

.. image:: images/2020-Game-Data/ds-game-data.png
   :alt: The Game Data field on the General tab containing the example value R.
   :width: 480

We recommend running at least one full match to verify that your code handles both the start of the match, when no data is available, and the arrival of game data after Auto.

1. Clear the :guilabel:`Game Data` field. Under :guilabel:`Settings` > :guilabel:`Match & Timing`, turn off :guilabel:`Automatically Enable Teleop In Match Mode` so you have time to enter the data after Auto.
2. On the Operation tab, select :guilabel:`Match`, choose your autonomous and teleoperated OpModes and click :guilabel:`Enable`. Check that your code handles the absence of game data during Auto.
3. When Auto ends and the robot is disabled, return to :guilabel:`Settings` > :guilabel:`General` and enter ``R`` or ``B`` in :guilabel:`Game Data`.
4. On the Operation tab, click :guilabel:`Enable Tele`. The Driver Station sends the new value when Teleop begins. Check that your code identifies the correct alliance.

After the match, clear the test data and restore your original automatic Teleop setting.

## Accessing the Data

The data is accessed using the Game Data methods in each language. Below are descriptions and examples of how to access the data from each of the three languages. As the data is provided to the Robot during the Teleop period, teams will likely want to query the data in Teleop periodic code.

### C++/Java/Python

In C++, Java, and Python the Game Data is accessed by using the ``GetGameData`` method of the MatchState class  ([Java](https://github.wpilib.org/allwpilib/docs/2027/java/wpilib.core/org/wpilib/driverstation/MatchState.html), [C++](https://github.wpilib.org/allwpilib/docs/2027/cpp/classwpi_1_1_match_state.html), :py:class:`Python <robotpy:wpilib.MatchState>`). ``GetGameData`` returns an ``Optional`` type so Teams know that Game Data has been received. Teams likely want to query the data in a Teleop method such as Teleop Periodic in order to receive the data after it is sent during the match. Make sure to handle the case where the data has not been received.

.. tab-set-code::

  .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/gamedata2026/Robot.java
    :language: java
    :lines: 99-114
    :lineno-match:

  .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/GameData2026/cpp/Robot.cpp
    :language: c++
    :lines: 99-114
    :lineno-match:

  .. remoteliteralinclude:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/snippets/robot/GameData2026/robot.py
    :language: python
    :lines: 84-89,91-92,94-95,97-98
    :lineno-start: 84

You can combine the Game Data with the current match time to determine whether your own alliance's hub is currently active. Note however the FMS doesn't send an official match time to robots, only an approximate match time.

For example:

.. tab-set-code::

  .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibjExamples/src/main/java/org/wpilib/snippets/gamedata2026/Robot.java
    :language: java
    :lines: 28-87
    :lineno-match:

  .. remoteliteralinclude:: https://raw.githubusercontent.com/wpilibsuite/allwpilib/v2027.1-1.0-beta/wpilibcExamples/src/main/cpp/snippets/GameData2026/cpp/Robot.cpp
    :language: c++
    :lines: 19-75
    :lineno-match:

  .. remoteliteralinclude:: https://raw.githubusercontent.com/robotpy/mostrobotpy/2027.1.0b1/snippets/robot/GameData2026/robot.py
    :language: python
    :lines: 20-69
    :lineno-match:

