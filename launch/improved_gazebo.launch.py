from launch import LaunchDescription
from launch_ros.actions import Node
import os

def generate_launch_description():
    world_path = os.path.join(os.getcwd(), 'improved_test.world')
    
    return LaunchDescription([
        Node(
            package='gazebo_ros',
            executable='gzserver',
            arguments=[world_path],
            output='screen'
        ),
        Node(
            package='gazebo_ros',
            executable='gzclient',
            output='screen'
        ),
    ])
