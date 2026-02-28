from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution


def generate_launch_description():

    params_file = PathJoinSubstitution([
        FindPackageShare("launch_playground_cpp"),
        "config",
        "params.yaml"
    ])

    return LaunchDescription([

        Node(
            package='parameter_playground_cpp',
            executable='parameter_node',
            name='parameter_node',
            output='screen',
            parameters=[params_file],
        ),
    ])
