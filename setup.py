from setuptools import find_packages,setup
from typing import List 


def get_requirements(file_path:str)->list[str]:
    requirements=[]
    with open(file_path) as file_object:
        requirements=file_object.readlines()
        requirements=[req.replace("\n","") for req in requirements]
    return requirements

setup(
    name="fault detection",
    verion='0.0.1',
    author='sajid shaikh',
    author_mail='sajidshaikhh007@gmail.com',
    install_requirements=get_requirements('requirements.txt'),
    packages=find_packages()
)