install wls ubuntu
See https://learn.microsoft.com/en-us/windows/wsl/install

Install helpers
sudo apt update && sudo apt install -y zip unzip curl

install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

Using uv install python
using as dec. 2026 the 3.12.3 version (Runtime 19, pyspark 4.3)

uv python install 3.12.3
uv python pin 3.12.3


Install sdkman
curl -s "https://get.sdkman.io" | bash4
(restart)

Install Java
Using as dec. 2026 Zulu21.54+201-CA

21.0.13.1+2-zulu
(27.12.2026)
sdk install java 21.0.13.1+2-zulu

$ java --version
openjdk 21.0.13.1 2026-11-17 LTS
OpenJDK Runtime Environment Zulu21.54+201-CA (build 21.0.13.1+2-LTS)

Init the project
uv init
uv add --group dev pyspark==4.3.0

Extend pyproject.toml for testing:
Add
[tool.pytest.ini_options]
pythonpath = ["."]

