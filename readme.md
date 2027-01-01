install wls ubuntu

install uv

curl -LsSf https://astral.sh/uv/install.sh | sh

uv python install 3.12.3

uv python pin 3.12.3

sudo apt update && sudo apt install -y zip unzip curl

curl -s "https://get.sdkman.io" | bash4
(restart)

Zulu21.54+201-CA

21.0.13.1+2-zulu
(27.12.2026)
sdk install java 21.0.13.1+2-zulu

alex@LapGeo:~/uv_pyspark$ java --version
openjdk 21.0.13.1 2026-11-17 LTS
OpenJDK Runtime Environment Zulu21.54+201-CA (build 21.0.13.1+2-LTS)

uv init
uv add --group dev pyspark==4.3.0
