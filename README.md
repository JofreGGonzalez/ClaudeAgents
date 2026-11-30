# ClaudeAgents

Repositorio central de mis **agentes** y **skills** de Claude Code. Todo lo que
los agentes aprenden se guarda aquí, así que basta con clonarlo para tener los
agentes entrenados en cualquier ordenador.

## Estructura

```
.claude/
  agents/          # Un archivo .md por agente (subagentes de Claude Code)
  skills/          # Una carpeta por skill: SKILL.md (instrucciones) + README.md (resumen)
  agent-memory/    # Una carpeta por agente: README.md (descripción, skills, aprendizaje) + memoria
scripts/
  install.sh       # Instalación en Linux/macOS
  install.ps1      # Instalación en Windows
  sync.sh          # Pull + commit + push
CLAUDE.md          # Reglas para que Claude guarde aquí lo que crea y aprende
```

## Instalar en un ordenador nuevo

Linux / macOS:

```bash
git clone https://github.com/JofreGGonzalez/ClaudeAgents.git ~/ClaudeAgents
```

```bash
~/ClaudeAgents/scripts/install.sh
```

Windows (PowerShell):

```powershell
git clone https://github.com/JofreGGonzalez/ClaudeAgents.git $HOME\ClaudeAgents
& $HOME\ClaudeAgents\scripts\install.ps1
```

El instalador:
1. Enlaza `~/.claude/agents`, `~/.claude/skills` y `~/.claude/agent-memory` a este
   repo, así los agentes y skills están disponibles en **cualquier proyecto** y lo
   que aprendan se escribe directamente aquí. Si ya tenías algo en esas carpetas,
   lo fusiona en el repo y deja una copia de seguridad.
2. Añade a `~/.claude/CLAUDE.md` unas instrucciones para que Claude use
   `crear-agente` / `guardar-skill` y suba los cambios.
3. (Solo Linux/macOS) Añade un hook que hace `git pull` al empezar cada sesión,
   para tener siempre lo último. Desactívalo con `install.sh --sin-hook`.

## Uso diario

- *"Crea un agente que …"* → Claude usa la skill `crear-agente`.
- *"Aprende esto / guárdalo como skill"* → Claude usa la skill `guardar-skill`.
- Los agentes con `memory: user` anotan solos sus lecciones en `.claude/agent-memory/`.
- Cada agente tiene en `.claude/agent-memory/<nombre>/README.md` un resumen breve de lo que ha aprendido (sin contar sus skills), que él mismo actualiza.
- Para subir cambios a mano: `scripts/sync.sh "mensaje"`.

## Agentes

| Agente | Descripción |
|---|---|
| `QlikSenseAgent` | Diseña dashboards de Qlik Sense: mockups/prototipos, sistema de diseño con la paleta corporativa del cliente y especificación para Qlik Sense |
| `cardmarket-onepiece` | Extrae datos de cartas de One Piece de URLs de Cardmarket y los acumula en un Excel (modelo `sonnet`) |
| `marfil-imagenes` | Devuelve las imágenes con el efecto marfil (base marfil difuminada y borde fino) para que contrasten con fondos claros |
| `mh-content-creator` | Investigador de Monster Hunter: fichas enciclopédicas en español con fuentes contrastadas (modelo `opus`) |
| `scribus-expert` | Experto en Scribus y maquetación: crea y modifica documentos .sla y PDFs de impresión (modelo `opus`) |

## Skills

| Skill | Descripción | Agentes que la usan |
|---|---|---|
| `crear-agente` | Crea un agente nuevo con la plantilla y lo sube al repo | _(ninguno; la usa Claude directamente)_ |
| `efecto-marfil` | Receta y script del efecto marfil para iconos PNG | `marfil-imagenes` |
| `guardar-skill` | Guarda lo aprendido como skill (nueva o ampliada) y lo sube al repo | `QlikSenseAgent`, `cardmarket-onepiece`, `marfil-imagenes` |
| `qlik-dashboards-preferencias` | Preferencias del usuario en dashboards Qlik Sense (KPIs arriba, filtros en panel lateral, paleta corporativa, idioma) | `QlikSenseAgent` |

## Datos de apoyo (Monster Hunter)

`datos/` guarda lo que los agentes `mh-content-creator` y `scribus-expert` necesitan
además de su definición y memoria. Tras `install.ps1`, ejecuta:

```powershell
& $HOME\ClaudeAgents\scripts\instalar-datos-mh.ps1
```

| Carpeta | Se copia a |
|---|---|
| `datos/scribus-expert/` | `~/.claude/scribus-expert/` (scripts, plantilla, análisis) |
| `datos/MH_Fichas/` | `~/Documents/MH_Fichas/` (fichas Gen3-Gen6, formato de intercambio) |
| `datos/sla/` | `~/Desktop/` (documentos Scribus de referencia) |
| `datos/memoria-usuario/` | memoria personal de Claude (reglas Monster Hunter) |

Las imágenes (`Desktop\Monster Hunter`, ~1 GB) y la copia de la wiki (`MH_Fichas\fandom`) están en la Release `v1` del repo **privado** `JofreGGonzalez/MH-Recursos`; el instalador las descarga con `gh` (hay que hacer antes `gh auth login`). Las rutas usan `%USERPROFILE%`, así que funciona con cualquier nombre de usuario de Windows: el instalador pone la ruta real en los scripts y los agentes la resuelven al ejecutar.
