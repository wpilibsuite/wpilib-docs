# Reading Stacktraces

``An unexpected error has occurred.``

When your robot code hits an unexpected error, you will see this message show up in some console output (Driver Station or RioLog). You'll probably also notice your robot abruptly stop, or possibly never move. These unexpected errors are called *unhandled exceptions*.

When an unhandled exception occurs, it means that your code has one or more bugs which need to be fixed.

This article will explore some of the tools and techniques involved in finding and fixing those bugs.

## What's a "Stack Trace"?

The ``unexpected error has occurred`` message is a signal that a *stack trace* has been printed out.

In Java and C++, the :term:`call stack` data structure is used to store information about which function or method is currently being executed.

A *stack trace* prints information about what was on this stack when the unhandled exception occurred. This points you to the lines of code which were running just before the problem happened. While it doesn't always point you to the exact *root cause* of your issue, it's usually the best place to start looking.

## What's an "Unhandled Exception"?

An unrecoverable error is any condition which arises where the processor cannot continue executing code. It almost always implies that, even though the code compiled and started running, it no longer makes sense for execution to continue.

In almost all cases, the root cause of an unhandled exception is code that isn't correctly implemented. It almost never implies that any hardware has malfunctioned.

## So How Do I Fix My Issue?

### Read the Stack Trace

To start, search above the ``unexpected error has occurred`` for the stack trace.

.. tab-set::

   .. tab-item:: Java


      In Java, it should look something like this:

      ```text
      Error at first.robot.Robot.<init>(Robot.java:14): Unhandled exception instantiating robot first.robot.Robot java.lang.NullPointerException: Cannot invoke "org.wpilib.drivers.motor.PWMSparkMax.setInverted(boolean)" because "this.armMotorCtrl" is null
              at first.robot.Robot.<init>(Robot.java:14)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)
      ```

      There's a few important things to pick out of here:

      * There was an ``Error``

      * The error was due to an ``Unhandled exception``

      * The exception was a ``java.lang.NullPointerException``

      * The error happened while running line ``14`` inside of ``Robot.java``
         * ``<init>`` means the ``Robot`` constructor was executing when the error happened.

      * The ``Robot`` constructor is in the ``first.robot.Robot`` class (AKA, your team's code)

      * The ``Robot`` constructor was called from a number of functions from the ``org.wpilib.framework`` package (AKA, the WPILib libraries)

      The list of indented lines starting with the word ``at`` represent the state of the *stack* at the time the error happened. Each line represents one method, which was *called by* the method right below it.

      For example, If the error happened deep inside your codebase, you might see more entries on the stack:

      ```text
      Error at first.robot.Robot.buggyMethod(Robot.java:26): Unhandled exception instantiating robot first.robot.Robot java.lang.NullPointerException: Cannot invoke "org.wpilib.drivers.motor.PWMSparkMax.setInverted(boolean)" because "this.armMotorCtrl" is null
              at first.robot.Robot.buggyMethod(Robot.java:26)
              at first.robot.Robot.barInit(Robot.java:22)
              at first.robot.Robot.fooInit(Robot.java:18)
              at first.robot.Robot.<init>(Robot.java:14)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)
      ```

      In this case: the ``Robot`` constructor called ``fooInit``, which in turn called ``barInit``, which in turn called ``buggyMethod``. Then, during the execution of ``buggyMethod``, the ``NullPointerException`` occurred.

   .. tab-item:: C++

      Java will usually produce stack traces automatically when programs run into issues. C++ will require more digging to extract the same info. Usually, a single-step debugger will need to be hooked up to the executing robot program.

      Stack traces can be found in the debugger tab of VS Code:

      .. image:: images/reading-stacktraces/cpp_vscode_dbg_tab.png
         :alt: VS Code Stack Trace location

      Stack traces in C++ will generally look similar to this:

      .. image:: images/reading-stacktraces/cpp_null_stacktrace.png
         :alt: Stack Trace associated with a null-related error

      There's a few important things to pick out of here:


      * The code execution is currently paused.

      * The reason it paused was one thread having an ``exception``

      * The error happened while running line ``20`` inside of ``Robot.cpp``
         * The ``Robot`` constructor was executing when the error happened.

      * The ``Robot`` constructor is in the ``Robot`` class (AKA, your team's code)

      * The ``Robot`` constructor was called from a number of functions from the ``wpi::`` namespace (AKA, the WPILib libraries)


      This "call stack" window represents the state of the *stack* at the time the error happened. Each line represents one method, which was *called by* the method right below it.

      The examples in this page assume you are running code examples in simulation, with the debugger connected and watching for unexpected errors. Similar techniques should apply while running on a real robot.


### Perform Code Analysis

Once you've found the stack trace, and found the lines of code which are triggering the unhandled exception, you can start the process of determining root cause.

Often, just looking in (or near) the problematic location in code will be fruitful. You may notice things you forgot, or lines which don't match an example you're referencing.

.. note:: Developers who have lots of experience working with code will often have more luck looking at code than newer folks. That's ok, don't be discouraged! The experience will come with time.

A key strategy for analyzing code is to ask the following questions:

* When was the last time the code "worked" (I.e., didn't have this particular error)?
* What has changed in the code between the last working version, and now?

Frequent testing and careful code changes help make this particular strategy more effective.

### Run the Single Step Debugger

Sometimes, just looking at code isn't enough to spot the issue. The :ref:`single-step debugger <docs/programming/vscode-overview/debugging-robot-program:Debugging a Robot Program>` is a great option in this case - it allows you to inspect the series of events leading up to the unhandled exception.

### Search for More Information

[Google](https://www.google.com/) is a phenomenal resource for understanding the root cause of errors. Searches involving the programming language and the name of the exception will often yield good results on more explanations for what the error means, how it comes about, and potential fixes.

### Seeking Outside Help

If all else fails, you can seek out advice and help from others (both in-person and online). When working with folks who aren't familiar with your codebase, it's very important to provide the following information:

* Access to your source code, (EX: :ref:`on github.com <docs/programming/basic-programming/git-getting-started:Git Version Control Introduction>`)
* The **full text** of the error, including the full stack trace.

## Common Examples & Patterns

There are a number of common issues which result in runtime exceptions.

### Null Pointers and References

Both C++ and Java have the concept of "null" - they use it to indicate something which has not yet been initialized, and does not refer to anything meaningful.

Manipulating a "null" reference will produce a runtime error.

For example, consider the following code:

.. tab-set-code::


   ```Java
   :lineno-start: 11
   PWMSparkMax armMotorCtrl;

   public Robot() {
      armMotorCtrl.setInverted(true);
   }
   ```

   ```C++
   :lineno-start: 17
   class Robot : public wpi::TimedRobot {
    public:
     Robot() {
        motorRef->SetInverted(false);
     }
    private:
     wpi::PWMVictorSPX m_armMotor{0};
     wpi::PWMVictorSPX* motorRef;
   };
   ```

When run, you'll see output that looks like this:

.. tab-set::

   .. tab-item:: Java
      :sync: tabcode-java

      ```text
      ********** Robot program starting **********
      Error at first.robot.Robot.<init>(Robot.java:14): Unhandled exception instantiating robot first.robot.Robot java.lang.NullPointerException: Cannot invoke "org.wpilib.drivers.motor.PWMSparkMax.setInverted(boolean)" because "this.armMotorCtrl" is null
              at first.robot.Robot.<init>(Robot.java:14)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)

      Error at org.wpilib.driverstation.DriverStationErrors.reportError(DriverStationErrors.java:20): The robot program quit unexpectedly. This is usually due to a code error.
        The above stacktrace can help determine where the error occurred.
        See https://wpilib.org/stacktrace for more information.

      Error at org.wpilib.driverstation.DriverStationErrors.reportError(DriverStationErrors.java:20): Could not instantiate robot first.robot.Robot!
      Program Crash: Could not instantiate robot first.robot.Robot!
      Location: first.robot.Robot.<init>(Robot.java:14)
      Call Stack:
              at first.robot.Robot.<init>(Robot.java:14)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)
      ```

      Reading the stack trace, you can see that the issue happened inside of the ``Robot`` constructor (``<init>``), on line 14, and the exception involved "Null Pointer".

      By going to line 14, you can see there is only one thing which could be null - ``armMotorCtrl``. Looking further up, you can see that the ``armMotorCtrl`` object is declared, but never instantiated.

      Alternatively, you can step through lines of code with the single step debugger, and stop when you hit line 14. Inspecting the ``armMotorCtrl`` object at that point would show that it is null.

   .. tab-item:: C++
      :sync: tabcode-c++

      ```text
      Exception has occurred: W32/0xc0000005
      Unhandled exception thrown: read access violation.
      this->motorRef was nullptr.
      ```

      In Simulation, this will show up in a debugger window that points to line 20 in the above buggy code.

      You can view the full stack trace by clicking the debugger tab in VS Code:

      .. image:: images/reading-stacktraces/cpp_null_stacktrace.png
         :alt: Stack Trace associated with a null-related error

      The error is specific - our member variable ``motorRef`` was declared, but never assigned a value. Therefore, when we attempt to use it to call a method using the ``->`` operator, the exception occurs.

      The exception states its type was ``nullptr``.

#### Fixing Null Object Issues

Generally, you will want to ensure each reference has been initialized before using it. In this case, there is a missing line of code to instantiate the ``armMotorCtrl`` before calling the ``setInverted()`` method.

A functional implementation could look like this:

.. tab-set-code::


   ```Java
   :lineno-start: 11
   PWMSparkMax armMotorCtrl;

   public Robot() {
      armMotorCtrl = new PWMSparkMax(0);
      armMotorCtrl.setInverted(true);
   }
   ```

   ```C++
   :lineno-start: 17
   class Robot : public wpi::TimedRobot {
    public:
     Robot() {
        motorRef = &m_armMotor;
        motorRef->SetInverted(false);
     }
    private:
     wpi::PWMVictorSPX m_armMotor{0};
     wpi::PWMVictorSPX* motorRef;
   };
   ```

### Divide by Zero

It is not generally possible to divide an integer by zero, and expect reasonable results. Most processors (including Systemcore's) will raise an Unhandled Exception.

For example, consider the following code:

.. tab-set-code::


   ```Java
   :lineno-start: 10
   int armLengthRatio;
   int elbowToWrist_in = 39;
   int shoulderToElbow_in = 0; // TODO

   public Robot() {
      armLengthRatio = elbowToWrist_in / shoulderToElbow_in;
   }
   ```

   ```C++
   :lineno-start: 17
   class Robot : public wpi::TimedRobot {
    public:
     Robot() {
        armLengthRatio = elbowToWrist_in / shoulderToElbow_in;
     }
    private:
     int armLengthRatio;
     int elbowToWrist_in = 39;
     int shoulderToElbow_in = 0; // TODO
   };
   ```

When run, you'll see output that looks like this:

.. tab-set::

   .. tab-item:: Java
      :sync: tabcode-java

      ```text
      ********** Robot program starting **********
      Error at first.robot.Robot.<init>(Robot.java:15): Unhandled exception instantiating robot first.robot.Robot java.lang.ArithmeticException: / by zero
              at first.robot.Robot.<init>(Robot.java:15)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)

      Error at org.wpilib.driverstation.DriverStationErrors.reportError(DriverStationErrors.java:20): The robot program quit unexpectedly. This is usually due to a code error.
        The above stacktrace can help determine where the error occurred.
        See https://wpilib.org/stacktrace for more information.

      Error at org.wpilib.driverstation.DriverStationErrors.reportError(DriverStationErrors.java:20): Could not instantiate robot first.robot.Robot!
      Program Crash: Could not instantiate robot first.robot.Robot!
      Location: first.robot.Robot.<init>(Robot.java:15)
      Call Stack:
              at first.robot.Robot.<init>(Robot.java:15)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)
      ```

      Looking at the stack trace, we can see a ``java.lang.ArithmeticException: / by zero`` exception has occurred on line 15. If you look at the two variables which are used on the right-hand side of the ``=`` operator, you might notice one of them has been initialized to zero. Looks like someone forgot to update it! Furthermore, the zero-value variable is used in the denominator of a division operation. Hence, the divide by zero error happens.

      Alternatively, by running the single-step debugger and stopping on line 15, you could inspect the value of all variables to discover ``shoulderToElbow_in`` has a value of ``0``.

   .. tab-item:: C++
      :sync: tabcode-c++

      ```text
      Exception has occurred: W32/0xc0000094
      Unhandled exception at 0x00007FF71B223CD6 in frcUserProgram.exe: 0xC0000094: Integer division by zero.
      ```

      In Simulation, this will show up in a debugger window that points to line 20 in the above buggy code.

      You can view the full stack trace by clicking the debugger tab in VS Code:

      .. image:: images/reading-stacktraces/cpp_div_zero_stacktrace.png
         :alt: Stack Trace associated with a divide by zero error

      Looking at the message, we see the error is described as ``Integer division by zero``. If you look at the two variables which are used on the right-hand side of the ``=`` operator on line 20, you might notice one of them has been initialized to zero. Looks like someone forgot to update it! Furthermore,  the zero-value variable is used in the denominator of a division operation. Hence, the divide by zero error happens.

      Note that the error messages might look slightly different on Systemcore, or on an operating system other than Windows.



#### Fixing Divide By Zero Issues

Divide By Zero issues can be fixed in a number of ways. It's important to start by thinking about what a zero in the denominator of your calculation *means*. Is it plausible? Why did it happen in the particular case you saw?

Sometimes, you just need to use a different number other than 0.

A functional implementation could look like this:

.. tab-set-code::

   ```Java
   :lineno-start: 10
   int armLengthRatio;
   int elbowToWrist_in = 39;
   int shoulderToElbow_in = 3;

   public Robot() {
      armLengthRatio = elbowToWrist_in / shoulderToElbow_in;
   }
   ```

   ```C++
   :lineno-start: 17
   class Robot : public wpi::TimedRobot {
    public:
     Robot() {
        armLengthRatio = elbowToWrist_in / shoulderToElbow_in;
     }
    private:
     int armLengthRatio;
     int elbowToWrist_in = 39;
     int shoulderToElbow_in = 3;
   };
   ```

Alternatively, if zero *is* a valid value, adding ``if/else`` statements around the calculation can help you define alternate behavior to avoid making the processor perform a division by zero.

Finally, changing variable types to be ``float`` or ``double`` can help you get around the issue - floating-point numbers have special values like ``NaN`` to represent the results of a divide-by-zero operation. However, you may still have to handle this in code which consumes that calculation's value.


### HAL Resource Already Allocated

A very common FRC-specific error occurs when the code attempts to put two hardware-related entities on the same HAL resource (usually, a Smart I/O port).

For example, consider the following code:

.. tab-set-code::


   ```Java
   :lineno-start: 11
   PWMSparkMax leftFrontMotor;
   PWMSparkMax leftRearMotor;

   public Robot() {
      leftFrontMotor = new PWMSparkMax(0);
      leftRearMotor = new PWMSparkMax(0);
   }
   ```

   ```C++
   :lineno-start: 17
   class Robot : public wpi::TimedRobot {
    public:
     Robot() {
        m_frontLeftMotor.SetThrottle(0.5);
        m_rearLeftMotor.SetThrottle(0.25);
     }
    private:
     wpi::PWMVictorSPX m_frontLeftMotor{0};
     wpi::PWMVictorSPX m_rearLeftMotor{0};
   };
   ```

When run, you'll see output that looks like this:

.. tab-set::

   .. tab-item:: Java
      :sync: tabcode-java

      ```text
      ********** Robot program starting **********
      Error at first.robot.Robot.<init>(Robot.java:16): Unhandled exception instantiating robot first.robot.Robot org.wpilib.hardware.hal.util.AllocationException: Code: -1029
      PWM 0 previously allocated.
      Location of the previous allocation:
              at first.robot.Robot.<init>(Robot.java:15)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)

      Location of the current allocation:
              at org.wpilib.hardware.hal.PWMJNI.initializePWMPort(Native Method)
              at org.wpilib.hardware.discrete.PWM.<init>(PWM.java:38)
              at org.wpilib.hardware.motor.PWMMotorController.<init>(PWMMotorController.java:41)
              at org.wpilib.drivers.motor.PWMSparkMax.<init>(PWMSparkMax.java:37)
              at first.robot.Robot.<init>(Robot.java:16)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)

      Error at org.wpilib.driverstation.DriverStationErrors.reportError(DriverStationErrors.java:20): The robot program quit unexpectedly. This is usually due to a code error.
        The above stacktrace can help determine where the error occurred.
        See https://wpilib.org/stacktrace for more information.

      Error at org.wpilib.driverstation.DriverStationErrors.reportError(DriverStationErrors.java:20): Could not instantiate robot first.robot.Robot!
      Program Crash: Could not instantiate robot first.robot.Robot!
      Location: first.robot.Robot.<init>(Robot.java:16)
      Call Stack:
              at org.wpilib.hardware.hal.PWMJNI.initializePWMPort(Native Method)
              at org.wpilib.hardware.discrete.PWM.<init>(PWM.java:38)
              at org.wpilib.hardware.motor.PWMMotorController.<init>(PWMMotorController.java:41)
              at org.wpilib.drivers.motor.PWMSparkMax.<init>(PWMSparkMax.java:37)
              at first.robot.Robot.<init>(Robot.java:16)
              at org.wpilib.framework.RobotBase.runRobot(RobotBase.java:476)
              at org.wpilib.framework.RobotBase.startRobot(RobotBase.java:596)
              at first.Main.main(Main.java:23)
      ```

      This stack trace shows that an ``org.wpilib.hardware.hal.util.AllocationException`` has occurred. It also gives the helpful message: ``PWM 0 previously allocated.``.

      Looking at our stack trace, we see two stack traces. The first stack trace shows that the first allocation occurred in ``Robot.java:15``. The second stack trace shows that the error *actually* happened deep within WPILib. However, we should start by looking in our own code. Halfway through the stack trace, you can find a reference to the last line of the team's robot code that called into WPILib: ``Robot.java:16``.

      Taking a peek at the code, we see line 15 is where the first motor controller is declared and line 16 is where the second motor controller is declared. We can also note that *both* motor controllers are assigned to PWM output ``0``. This doesn't make logical sense, and isn't physically possible. Therefore, WPILib purposely generates a custom error message and exception to alert the software developers of a non-achievable hardware configuration.

   .. tab-item:: C++
      :sync: tabcode-c++

      In C++, you won't specifically see a stacktrace from this issue. Instead, you'll get messages which look like the following:

      ```text
      Error at wpi::PWM::PWM [PWM.cpp:20]: PWM 0 previously allocated.
      Location of the previous allocation:
              at wpiutil!wpi::util::GetStackTrace+0x12
              at wpilibc!wpi::PWM::PWM+0x56
              at wpilibc!wpi::PWMMotorController::PWMMotorController+0x67
              at drivers!wpi::PWMVictorSPX::PWMVictorSPX+0x12
              at wpilibUserProgram+0x1123
              at wpilibUserProgram+0x1484
              at wpilibUserProgram+0x355F
              at KERNEL32!BaseThreadInitThunk+0x17
              at ntdll!RtlUserThreadStart+0x2C

      Location of the current allocation:: Channel 0
              at wpilibc!wpi::MakeErrorV+0x208
              at wpilibc!wpi::MakeError<int & __ptr64>+0x8D
              at wpilibc!wpi::PWM::PWM+0x1FE
              at wpilibc!wpi::PWMMotorController::PWMMotorController+0x67
              at drivers!wpi::PWMVictorSPX::PWMVictorSPX+0x12
              at wpilibUserProgram+0x1132
              at wpilibUserProgram+0x1484
              at wpilibUserProgram+0x355F
              at KERNEL32!BaseThreadInitThunk+0x17
              at ntdll!RtlUserThreadStart+0x2C

      Error at wpi::impl::RunRobot: Error: The robot program quit unexpectedly. This is usually due to a code error.
        The above stacktrace can help determine where the error occurred.
        See https://wpilib.org/stacktrace for more information.

              at wpilibc!wpi::ReportErrorV+0x331
              at wpilibUserProgram+0x1039
              at wpilibUserProgram+0x3EA4
              at VCRUNTIME140_1!_CxxFrameHandler4+0x210
              at VCRUNTIME140_1+0x251F
              at ntdll!RtlCaptureContext2+0x4A6
              at wpilibUserProgram+0x1132
              at wpilibUserProgram+0x1484
              at wpilibUserProgram+0x355F
              at KERNEL32!BaseThreadInitThunk+0x17
              at ntdll!RtlUserThreadStart+0x2C
      ```

      The key thing to notice here is the string, ``PWM 0 previously allocated.``. That string is your primary clue that something in code has incorrectly "doubled up" on pin 0 usage.

      The message example above was generated in simulation on Windows. On Systemcore, it might look different.


#### Fixing HAL Resource Already Allocated Issues

``HAL: Resource already allocated`` are some of the most straightforward errors to fix. Just spend a bit of time looking at the electrical wiring on the robot, and compare that to what's in code.

In the example, the left motor controllers are plugged into :term:`PWM` ports ``0`` and ``1``. Therefore, corrected code would look like this:

.. tab-set-code::

   ```Java
   :lineno-start: 11
   PWMSparkMax leftFrontMotor;
   PWMSparkMax leftRearMotor;

   public Robot() {
      leftFrontMotor = new PWMSparkMax(0);
      leftRearMotor = new PWMSparkMax(1);
   }
   ```

   ```C++
   :lineno-start: 17
   class Robot : public wpi::TimedRobot {
    public:
     Robot() {
        m_frontLeftMotor.SetThrottle(0.5);
        m_rearLeftMotor.SetThrottle(0.25);
     }
     private:
      wpi::PWMVictorSPX m_frontLeftMotor{0};
      wpi::PWMVictorSPX m_rearLeftMotor{1};
   };
   ```

Another way this error can manifest for teams using the Command framework is if a Subsystem is instantiated twice, which causes the hardware in the subsystem to be instantiated twice.

### gradlew is not recognized...

``gradlew is not recognized as an internal or external command`` is a common error that can occur when the project or directory that you are currently in does not contain a ``gradlew`` file. This usually occurs when you open the wrong directory.

.. image:: images/reading-stacktraces/bad-gradlew-project.png
   :alt: Image containing that the left-hand VS Code sidebar does not contain gradlew

In the above screenshot, you can see that the left-hand sidebar does not contain many files. At a minimum, VS Code needs a couple of files to properly build and deploy your project.

- ``gradlew``
- ``build.gradle``
- ``gradlew.bat``

If you do not see any one of the above files in your project directory, then you have two possible causes.

- A corrupt or bad project.
- You are in the wrong directory.

#### Fixing gradlew is not recognized...

``gradlew is not recognized...`` is a fairly easy problem to fix. First identify the problem source:

**Are you in the wrong directory?**
- Verify that the project directory is the correct directory and open this.

**Is your project missing essential files?**
- This issue is more complex to solve. The recommended solution is to :ref:`recreate your project <docs/programming/vscode-overview/creating-robot-program:Creating a Robot Program>` and manually copy necessary code in.
