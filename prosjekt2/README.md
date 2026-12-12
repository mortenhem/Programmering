# Fagskolen Viken - Programmering
# Arbeidskrav 2 
# Endringer    
I dette prosjektet har jeg valgt å bytte ut **NVE**-oppgaven med **Near_earth_object**.  

```bash```   
Git clone https://github.com/mortenhem/Programmering.git   
python -m venv .venv  
source .venv/bin/activate  
pip install -r requirements.txt

Prosjektet består av to deler - **Astronomy_picture** og **Near_earth_object**.  

**Astronomy_picture** viser dagens  bilde fra NASA.  
Programmet trenger en API-nøkkel som hentes her: https://api.nasa.gov/.  
Legg følgende i en .env-fil: NASA_API_KEY=<din_nøkkel>

**Near_earth_object** henter informasjon om asteroider som passerer nærme jorda i et gitt datointervall.  
Dette programmet bruker samme API-nøkkel via keyring.  
```bash```   
keyring set nasa api-key


# Bruk av KI  
Ingen bruk av KI, men jeg har brukt følgende kode fra stackoverflow for å plotte et bilde ved hjelp av Pillow:   
https://stackoverflow.com/questions/7391945/how-do-i-read-image-data-from-a-url-in-python.   
from io import BytesIO   
from PIL import Image   

response = requests.get(self.hdurl)   
image = Image.open(BytesIO(response.content))   


