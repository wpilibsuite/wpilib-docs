#include <vector>

#include "wpi/math/geometry/Pose2d.hpp"
#include "wpi/math/geometry/Translation2d.hpp"
#include "wpi/math/trajectory/DrivetrainSplineTrajectoryGenerator.hpp"
#include "wpi/math/trajectory/TrajectoryConfig.hpp"

void GenerateTrajectory() {
  // 2018 cross scale auto waypoints
  const wpi::math::Pose2d sideStart{1.54_ft, 23.23_ft, wpi::math::Rotation2d(180_deg)};
  const wpi::math::Pose2d crossScale{23.7_ft, 6.8_ft, wpi::math::Rotation2d(-160_deg)};

  std::vector<wpi::math::Translation2d> interiorWaypoints{
      wpi::math::Translation2d{14.54_ft, 23.23_ft},
      wpi::math::Translation2d{21.04_ft, 18.23_ft}};

  wpi::math::TrajectoryConfig config{12_fps, 12_fps_sq};
  config.SetReversed(true);

  auto trajectory = wpi::math::DrivetrainSplineTrajectoryGenerator::Generate(
      sideStart, interiorWaypoints, crossScale, config);
}
