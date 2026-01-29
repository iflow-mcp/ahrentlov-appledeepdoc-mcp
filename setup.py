from setuptools import setup, find_packages

setup(
    name="iflow-mcp_ahrentlov-appledeepdoc-mcp",
    version="0.1.0",
    description="MCP server for accessing Apple's hidden Xcode documentation",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "fastmcp>=0.1.0",
    ],
    entry_points={
        "console_scripts": [
            "appledeepdoc-mcp=main:main",
        ],
    },
)