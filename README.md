# Índice de repositorios

Página de GitHub Pages que lista los forks de los repositorios de AleReb mantenidos en `cmasudd`.

Sitio: https://cmasudd.github.io/indice-repositorios/

## Regenerar

```bash
gh repo list cmasudd --limit 300 --fork --json name,description,primaryLanguage,parent,pushedAt > forks.json
gh repo list AleReb --limit 300 --json name,description,primaryLanguage,pushedAt,stargazerCount,isFork,parent > alereb.json
python3 tools/build.py forks.json alereb.json tools/template.html index.html
```


## Licenciamiento propuesto — en revisión

El esquema descrito en
[`LICENCIAMIENTO_PROPUESTO.md`](LICENCIAMIENTO_PROPUESTO.md) es una **propuesta
en revisión**. Todavía no constituye una política institucional aprobada ni una
concesión definitiva de licencia. Debe ser validado por las unidades jurídica
y de transferencia tecnológica de la Universidad del Desarrollo antes de su
adopción.

Mientras esa revisión no termine, no debe asumirse que los logos, marcas,
código, documentación o datos de este repositorio pueden reutilizarse bajo las
licencias propuestas.

**Aviso de uso:** los diseños, prototipos, software y firmware de este proyecto
se proporcionan tal como están y sin garantía, conforme a la licencia
aplicable. Su publicación no constituye certificación de seguridad,
rendimiento ni idoneidad para un uso particular. Quien fabrique, modifique,
integre u opere estos materiales fuera de una actividad expresamente
supervisada por C+/UDD debe realizar su propia evaluación técnica, de
seguridad y regulatoria. Este aviso no agrega restricciones a los derechos
concedidos por la licencia abierta.
