import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess


def generate_launch_description():

    return LaunchDescription([
        # Running controllers from launch file
        ExecuteProcess(
            cmd=['ros2', 'control', 'load_controller',
                 '--set-state', 'active', 'joint_state_broadcaster'],
            output='screen'
        ),
        ExecuteProcess(
            cmd=['ros2', 'control', 'load_controller', 'forward_position_controller', '--set-state',
                 'active'],
            output='screen'
        ),
        ExecuteProcess(
            cmd=['ros2', 'control', 'load_controller', 'position_trajectory_controller', '--set-state',
                 'inactive'],
            output='screen'
        )
    ])

# ros2 control load_controller position_trajectory_controller --set-state active
# ros2 control load_controller forward_position_controller --set-state active
# ros2 control switch_controllers --stop position_trajectory_controller --start forward_position_controller
# ros2 control switch_controllers --stop forward_position_controller --start position_trajectory_controller
