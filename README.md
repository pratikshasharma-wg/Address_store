# Address Book API

Small FastAPI app for an address book. We can add/update/delete addresses (with lat/lon) and list ones within X km of a point. Data goes to SQLite. No frontend—use `/docs` for testing.

**Run it:**

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then open http://127.0.0.1:8000/docs

**Endpoints:**

- `POST /addresses/` – create address (body: label, street, city, country, latitude, longitude, optional state/postal_code)
- `GET /addresses/` – list all
- `GET /addresses/within-distance?latitude=&longitude=&distance_km=` – addresses within that many km
- `GET /addresses/{id}` – get one
- `PATCH /addresses/{id}` – update (partial)
- `DELETE /addresses/{id}` – delete

Lat/lon are checked (lat -90..90, lon -180..180). Distance is haversine. DB file: `address_book.db` in the project root.

---

## How to test

**1. Start the app**

```bash
cd "d:\New folder\pp"
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**2. Open Swagger UI**  
Go to http://127.0.0.1:8000/docs

**3. Create addresses**

Use **POST /addresses/** with these bodies (one request per body).

Address 1 (Berlin):

```json
{
  "label": "Home",
  "street": "Friedrichstrasse 123",
  "city": "Berlin",
  "state": "Berlin",
  "postal_code": "10117",
  "country": "Germany",
  "latitude": 52.52,
  "longitude": 13.405
}
```

Address 2 (Munich):

```json
{
  "label": "Office",
  "street": "Marienplatz 1",
  "city": "Munich",
  "state": "Bavaria",
  "postal_code": "80331",
  "country": "Germany",
  "latitude": 48.137,
  "longitude": 11.576
}
```

Address 3 (Hamburg):

```json
{
  "label": "Warehouse",
  "street": "Hafenstrasse 50",
  "city": "Hamburg",
  "country": "Germany",
  "latitude": 53.551,
  "longitude": 9.994
}
```

**4. List all**  
**GET /addresses/** – you should see all 3.

**5. Get one**  
**GET /addresses/1** – you should see the first address (e.g. Berlin).

**6. Within distance**  
**GET /addresses/within-distance** with query params:

- `latitude`: **52.52**
- `longitude`: **13.405**
- `distance_km`: **300**

You should get Berlin (0 km) and Hamburg (~255 km). Munich is ~504 km so it should not appear.

**7. Update**  
**PATCH /addresses/1** with body (only fields you want to change):

```json
{
  "label": "Home Berlin",
  "postal_code": "10118"
}
```

**8. Delete**  
**DELETE /addresses/3** – deletes the Hamburg address. Then **GET /addresses/** to confirm only 2 remain.
