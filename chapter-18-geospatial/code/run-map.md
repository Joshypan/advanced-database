# Start MongoDB, load the data, and open the map

Start in the root of your Advanced Database Codespace. If you have not done the Chapter 16 setup, follow its install directions first:
https://kentcs.github.io/advanced-database/chapter-16-mongodb-in-codespaces/

## Terminal 1: start the existing course server

```bash
cd chapter-16-mongodb-in-codespaces/code
source .venv/bin/activate
python server.py start
```

Check that the server reports port 27117. The course server stays running in the background. Do not start a second MongoDB on that port.

## Terminal 2: install the demo requirements and connect

Start at the repository root in a new terminal:

```bash
cd chapter-18-geospatial/code
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Enter the existing Chapter 16 lab password when prompted. This exports a URI in the current terminal without putting the password in a command or file.

```bash
read -rs -p 'siteAdmin password: ' MONGO_PW; echo
export MONGO_PW
PW=$(python -c 'import os, urllib.parse as u; print(u.quote_plus(os.environ["MONGO_PW"]))')
export MONGODB_URI="mongodb://siteAdmin:${PW}@127.0.0.1:27117/?authSource=admin&directConnection=true"
unset MONGO_PW PW
```

## Load the landmarks and start Streamlit

```bash
python load_geo_data.py
python -m streamlit run geospatial_map.py --server.address 0.0.0.0
```

Wait for “Inserted and indexed locations.” The loader replaces only the `places` collection in the disposable `geospatial_demo` database. It reads `geo_locations.json` and builds a `2dsphere` index. The IMDb collections are not involved.

In Codespaces, open **Ports**, then open port **8501** in your browser. Start with **Near Times Square** at **1,000 meters**, try **2,000 meters**, then switch to **Inside the study region**.

If you are using your own already-running local MongoDB on port 27017 without authentication, skip the password block. The app and loader use `mongodb://localhost:27017` by default. Keep an unauthenticated teaching server bound to localhost. If using a different server, set `MONGODB_URI` in Terminal 2 before loading the data.

## Forgot the Chapter 16 password?

For this exercise, leave the Chapter 16 server and its data alone. If `mongod` is already installed, run a separate demo server in Terminal 1 and leave it running:

```bash
demo_data=$(mktemp -d)
mongod --bind_ip 127.0.0.1 --port 27118 --dbpath "$demo_data"
```

In Terminal 2, from the Chapter 18 code folder with the virtual environment active, replace the password block with:

```bash
export MONGODB_URI='mongodb://127.0.0.1:27118/?directConnection=true'
python load_geo_data.py
python -m streamlit run geospatial_map.py --server.address 0.0.0.0
```

Forward only Streamlit's port 8501. Do not forward the unauthenticated MongoDB port. Stop the temporary server with Control-C when finished. This does not recover or change the old password.
