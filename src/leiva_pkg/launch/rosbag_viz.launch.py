"""
Launch file para reproducir un rosbag de TurtleBot3 SLAM,
visualizarlo en RViz y mostrar información de tópicos en RQT.
"""

import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Argumento para la ruta del rosbag
    bag_path_arg = DeclareLaunchArgument(
        'bag_path',
        default_value=os.path.join(
            get_package_share_directory('leiva_pkg'),
            'bags', 'turtlebot3_slam_bag'
        ),
        description='Ruta al directorio del rosbag a reproducir'
    )

    bag_path = LaunchConfiguration('bag_path')

    # Ruta al archivo de configuración de RViz
    rviz_config_file = os.path.join(
        get_package_share_directory('leiva_pkg'),
        'config', 'rviz_config.rviz'
    )

    # Ruta al archivo de perspectiva de RQT
    rqt_perspective_file = os.path.join(
        get_package_share_directory('leiva_pkg'),
        'config', 'rqt_perspective.perspective'
    )

    # Reproducir el rosbag
    rosbag_play = ExecuteProcess(
        cmd=['ros2', 'bag', 'play', bag_path, '--loop'],
        output='screen',
        name='rosbag_play'
    )

    # Lanzar RViz2 con configuración personalizada
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_file],
        output='screen'
    )

    # Lanzar RQT con perspectiva personalizada
    rqt_node = ExecuteProcess(
        cmd=['rqt', '--perspective-file', rqt_perspective_file],
        output='screen',
        name='rqt'
    )

    return LaunchDescription([
        bag_path_arg,
        rosbag_play,
        rviz_node,
        rqt_node,
    ])
