import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/ubuntu/sensors_and_perception/src/install/erc_gazebo_sensors_py'
