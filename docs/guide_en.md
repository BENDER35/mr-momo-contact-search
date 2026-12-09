# Mr. Momo Contact Search Tool Guide

## Overview
Script to search for contact data and reference persons of Mr. Momo. Available in three versions:
- Python (cross-platform)
- .NET (Windows)
- Java (Linux)

## Features
- Search contact information using theHarvester
- Extract email addresses and phone numbers
- Web search integration
- Multi-language support
- Results saved in JSON format

## Usage

### Python Version
```bash
python3 src/mr_momo_search.py -d mr-momo.com -r "Reference Name" -e example@mr-momo.com
```

### .NET Version (Windows)
```bash
dotnet run --project src/MrMomoSearch.csproj -d mr-momo.com -r "Reference Name"
```

### Java Version (Linux)
```bash
javac src/linux/MrMomoSearch.java
java -cp . org.mrmomo.search.MrMomoSearch -d mr-momo.com -r "Reference Name"
```

## Output
Results are saved as `mr_momo_results_YYYYMMDD_HHMMSS.json` containing:
- Timestamp
- Domain searched
- Reference person
- Email addresses found
- Phone numbers found
- Source of search

## Prerequisites

### Python
- Python 3.6+
- theHarvester tool

### .NET
- .NET 8.0 SDK
- theHarvester tool

### Java
- JDK 8+
- theHarvester tool

## License
MIT License