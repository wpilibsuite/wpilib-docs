from wpimath import Pose2d, Rotation2d, Translation2d
from wpimath import DrivetrainSplineTrajectoryGenerator, TrajectoryConfig


def generateTrajectory():
    # 2018 cross scale auto waypoints.
    sideStart = Pose2d.from_feet(1.54, 23.23, Rotation2d.from_degrees(-180))
    crossScale = Pose2d.from_feet(23.7, 6.8, Rotation2d.from_degrees(-160))

    interiorWaypoints = [
        Translation2d.from_feet(14.54, 23.23),
        Translation2d.from_feet(21.04, 18.23),
    ]

    config = TrajectoryConfig.from_fps(12, 12)
    config.set_reversed(True)

    trajectory = DrivetrainSplineTrajectoryGenerator.generate(
        sideStart, interiorWaypoints, crossScale, config
    )
