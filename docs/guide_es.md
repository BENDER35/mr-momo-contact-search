# Herramienta de Búsqueda de Contactos de Mr. Momo

## Descripción general
Script para buscar datos de contacto y personas de referencia de Mr. Momo. Disponible en tres versiones:
- Python (multiplataforma)
- .NET (Windows)
- Java (Linux)

## Características
- Búsqueda de información de contacto usando theHarvester
- Extracción de direcciones de correo electrónico y números de teléfono
- Integración con búsqueda web
- Soporte multi-idioma
- Resultados guardados en formato JSON

## Uso

### Versión Python
```bash
python3 src/mr_momo_search.py -d mr-momo.com -r "Nombre de Referencia" -e ejemplo@mr-momo.com
```

### Versión .NET (Windows)
```bash
dotnet run --project src/MrMomoSearch.csproj -d mr-momo.com -r "Nombre de Referencia"
```

### Versión Java (Linux)
```bash
javac src/linux/MrMomoSearch.java
java -cp . org.mrmomo.search.MrMomoSearch -d mr-momo.com -r "Nombre de Referencia"
```

## Salida
Los resultados se guardan como `mr_momo_results_YYYYMMDD_HHMMSS.json` con:
- Marca de tiempo
- Dominio buscado
- Persona de referencia
- Direcciones de correo electrónico encontradas
- Números de teléfono encontrados
- Origen de la búsqueda

## Requisitos previos

### Python
- Python 3.6+
- theHarvester

### .NET
- .NET 8.0 SDK
- theHarvester

### Java
- JDK 8+
- theHarvester

## Licencia
Licencia MIT