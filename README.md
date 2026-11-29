# Índice de repositorios

Página de GitHub Pages que lista los forks de los repositorios de AleReb mantenidos en `cmasudd`.

Sitio: https://cmasudd.github.io/indice-repositorios/

## Regenerar

```bash
gh repo list cmasudd --limit 300 --fork --json name,description,primaryLanguage,parent,pushedAt > forks.json
gh repo list AleReb --limit 300 --json name,description,primaryLanguage,pushedAt,stargazerCount,isFork,parent > alereb.json
python3 tools/build.py forks.json alereb.json tools/template.html index.html
```
