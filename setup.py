from setuptools import setup, find_packages
from typing import List

def get_requirements(file_path: str) -> List[str]:
    """
    This function will return the list of requirements
    """
    requirements_1st:List[str] = []
    try:
        with open('requirements.txt') as file_obj:
            lines = file_obj.readlines()
            for line in lines:
                requirement = line.strip()
                if requirement and requirement != '-e .':
                    requirements_1st.append(requirement)
    except FileNotFoundError:
        print("requirements.txt not found")
    return requirements_1st


setup(
    name='network_security',
    version='0.0.1',
    author='Tushar',
    author_email='tusharkumar0509@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
)