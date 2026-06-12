from setuptools import find_packages, setup


setup(
    name="oss-maintainer-toolkit",
    version="0.1.0",
    description="A lightweight CLI toolkit for open-source maintainer workflows.",
    package_dir={"": "src"},
    packages=find_packages("src"),
    python_requires=">=3.9",
    entry_points={"console_scripts": ["omt=oss_maintainer_toolkit.cli:main"]},
)
