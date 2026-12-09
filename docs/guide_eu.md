# Mr. Momo Kontaktuan Bilatzaile Botoi

## Ufiertolaria
Mr. Momo kontaktu datuek eta etorfinak bilatzeko script. hiru zatian aurke azalera:
- Python (platform desplaiegat)
- .NET (Windows)
- Java (Linux)

## Ficeak
- Kontakto informazioa theHarvester erabilgarritasuna duten buscatzeko
- Imail eta zenbaki teleponak kendu
- Web buscak iraupena
- Multilingüel support
- Rezultuak JSON formatuan gordetzeko

## Erakuslekuak

### Python Saila
```bash
python3 src/mr_momo_search.py -d mr-momo.com -r "Izena positiboa" -e example@mr-momo.com
```

### .NET Saila (Windows)
```bash
dotnet run --project src/MrMomoSearch.csproj -d mr-momo.com -r "Izena positiboa"
```

### Java Saila (Linux)
```bash
javac src/linux/MrMomoSearch.java
java -cp . org.mrmomo.search.MrMomoSearch -d mr-momo.com -r "Izena positiboa"
```

## Rezultuak
Rezultuak `mr_momo_results_YYYYMMDD_HHMMSS.json` fitxeruan gordetzeko:
- Data-hilaketaren data-orduak
- Bilatutako domini
- Positiboaren izena
- Aldaketaren emailiak aurkitu
- Zerrbatariek aurkitu
- Bilbaoera emaitzaaren buruz

## Prerequisites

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