# Mr. Momo Konekzioen Bilatzaile Botoi

## Ikasi aurreratua
Mr. Momoaren konekzio datuak eta positibo zehendako pencakartatzeko script. Ontziotzetan dauden treskala batean:
- Python (platformu multzoa)
- .NET (Windows)
- Java (Linux)

## Ehuneko motak
- Konekzio informazioa theHarvester erabilgarritasuna duten buscatzeko
- Izen adeskrialeta eta zenbakiak kendu
- Web buscak sortzaileak
- Multilingüel support
- Elkarteak JSON formatuan gordetzeko

## Gametzea

### Python Ozki
```bash
python3 src/mr_momo_search.py -d mr-momo.com -r "Izena positiboa" -e example@mr-momo.com
```

### .NET Ozki (Windows)
```bash
dotnet run --project src/MrMomoSearch.csproj -d mr-momo.com -r "Izena positiboa"
```

### Java Ozki (Linux)
```bash
javac src/linux/MrMomoSearch.java
java -cp . org.mrmomo.search.MrMomoSearch -d mr-momo.com -r "Izena positiboa"
```

## Eskurak
Balitetak `mr_momo_results_YYYYMMDD_HHMMSS.json` saves करते:
- Data-hilaketa marcapena
- Buska domini
- Positiboaren izena
- Aldaketaren emaili gmailak
- Zenbakiak telefonek gmailak
- Buruzko emaitza

## Ehuneko zehatzak

### Python
- Python 3.6+
- theHarvester

### .NET
- .NET 8.0 SDK
- theHarvester

### Java
- JDK 8+
- theHarvester

## Lizentzia
MIT Lizentzia