import json, sys, re, html, datetime
forks = json.load(open(sys.argv[1])); src = {r['name']: r for r in json.load(open(sys.argv[2]))}
CATS = [
 ("Calidad del aire", r"hiri|aire|air|plantower|sds|pms|voc|calefactor|coyhaique|dust|mps25|nova|estacion"),
 ("Suelo, agua y bio", r"suelo|soil|ph|_ec|npk|humedad|agua|biodi|kuscalla|vastago|cwt|water|datosrespaldo|aysen"),
 ("Comunicaciones", r"lora|sim7600|gsm|mqtt|ble|wifi|serial|uart|i2c|rs485|com\b|esp32com|foto|camera|camara|api"),
 ("Docencia y demos", r"clase|desafio|demo|ejemplo|maker|ipc121|agentes|intro|processing|lego|adn|vida|life|midi|wiki|pod|rat|lcd|guia|pruebagit"),
 ("Hardware y PCB", r"pcb|placa|madre|kicad|eagle|mos|extension|power|ina219|ads1|adc|oled|uc1609|rtc|clock|atgm|gps|tcs3200|balanza|firmware"),
]
rows = []
for f in forks:
    n = f['name']; o = src.get(n) or src.get(n.replace('-AleReb','')) or {}
    orig = (o.get('name') or n)
    desc = f.get('description') or o.get('description') or ''
    text = (orig + ' ' + desc).lower()
    cats = [c for c, rx in CATS if re.search(rx, text)] or ["Software y otros"]
    up = (o.get('parent') or {})
    rows.append(dict(name=n, orig=orig, desc=desc, lang=(o.get('primaryLanguage') or {}).get('name') or '—',
        pushed=(o.get('pushedAt') or '')[:10], stars=o.get('stargazerCount', 0), cats=cats,
        upstream=f"{up['owner']['login']}/{up['name']}" if o.get('isFork') and up else ''))
rows.sort(key=lambda r: r['pushed'], reverse=True)
tpl = open(sys.argv[3]).read()
out = tpl.replace('/*DATA*/[]', json.dumps(rows, ensure_ascii=False)).replace('{{FECHA}}', datetime.date.today().isoformat()).replace('{{N}}', str(len(rows)))
open(sys.argv[4], 'w').write(out)
print(len(rows), {c: sum(c in r['cats'] for r in rows) for c in [c for c,_ in CATS]+["Software y otros"]})
