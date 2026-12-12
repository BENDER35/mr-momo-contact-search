# Mr. Momo Contact Search Tool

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

<!-- PLATAFORMAS:INICIO -->
## Plataformas: Windows · Android (APK) · Termux y espejo GitHub <-> GitLab

| Plataforma | Versión en este repo | Uso |
|---|---|---|
| Linux | Programa principal del repo (`src/MrMomoSearch/MrMomoSearch.csproj`) | Ejecuta el programa como indica el README principal |
| Windows | `windows/mr-momo-contact-search.cmd` / `windows/mr-momo-contact-search.ps1`, o el proyecto .NET: `src/MrMomoSearch/MrMomoSearch.csproj`, `src/mr_momo_search.csproj` | `powershell -ExecutionPolicy Bypass -File windows\mr-momo-contact-search.ps1 --list` · `windows\mr-momo-contact-search.cmd` |
| Android (APK) | `android/mr-momo-contact-search.apk` (WebView + puente a Termux) | Instala el APK y pulsa «Ejecutar en Termux» (requiere Termux de F-Droid) |
| Termux | `termux/mr-momo-contact-search.sh` | `bash termux/mr-momo-contact-search.sh --install` · `bash termux/mr-momo-contact-search.sh --list` · `bash termux/mr-momo-contact-search.sh --run 1` |

- **Espejo bidireccional automático:** GitHub: https://github.com/BENDER35/mr-momo-contact-search · GitLab: https://gitlab.com/BENDER_5000/mr-momo-contact-search
- GitLab → GitHub: *push mirror* nativo de GitLab (Settings → Repository → Mirroring) + respaldo `mirror-pull-gitlab.yml`.
- GitHub → GitLab: workflow `mirror-to-gitlab.yml` + `scripts/mirror.sh --to gitlab` (sin `--force`; si diverge, avisa).
- Verificar sin escribir: `bash scripts/mirror.sh --to gitlab --verify` y `bash scripts/mirror.sh --to github --verify`.
- Detalle completo y comandos de compilación: [`PLATAFORMAS.md`](PLATAFORMAS.md).
<!-- PLATAFORMAS:FIN -->
