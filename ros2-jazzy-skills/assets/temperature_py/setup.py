from setuptools import setup

name = 'temperature_py'
setup(
    name=name,
    version='0.1.0',
    packages=[name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + name]),
        ('share/' + name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    tests_require=['pytest'],
    maintainer='Example Maintainer',
    maintainer_email='maintainer@example.org',
    description='Read-only temperature monitor example',
    license='Apache-2.0',
    entry_points={'console_scripts': ['monitor = temperature_py.monitor:main']},
)
