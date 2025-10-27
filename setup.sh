chmod +x MCP_Servers/APIKEY.sh
source MCP_Servers/APIKEY.sh

docker compose up -d

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

python client.py

