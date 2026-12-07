import json, shutil
p='/root/.hermes/profiles/raziel-news/cron/jobs.json'
shutil.copy(p, p+'.bak-2026-12-07')
d=json.load(open(p))
n=0
for j in d['jobs']:
    if j['name'] not in ('x-draft-giornaliero','x-draft-mattutino'): continue
    t=j['prompt']
    t=t.replace("sta SOTTO I 275 CARATTERI:",
        "sta SOTTO I 251 CARATTERI (275 meno i 24 caratteri che X aggiunge in coda per l'URL dell'immagine: oltre i 280 pubblicati scatta il 'mostra altro'):")
    t=t.replace("- riga 1: il fatto con un numero concreto (cifra, prezzo, data, conteggio);",
        "- riga 1: il fatto con una cifra che tocchi il portafoglio di chi legge: prezzo, perdita o costo (obbligatoria dal 7 dicembre 2026; se l'articolo non ne ha una, il post non esce);")
    t=t.replace("riga 1 il fatto con un numero preso dall'articolo (cifra, prezzo, data, conteggio);",
        "riga 1 il fatto con una cifra che tocchi il portafoglio di chi legge: prezzo, perdita o costo (obbligatoria dal 7 dicembre 2026; se l'articolo non ne ha una, il post non esce). Mai la cifra di struttura da sola (token bruciati, supply, numero di wallet) senza il prezzo o la perdita che la accompagna;")
    t=t.replace("il post delle 08:15","il post delle 20:15").replace("post delle 08:15","post delle 20:15").replace("alle 08:15","alle 20:15")
    if t!=j['prompt']:
        j['prompt']=t; n+=1
        print('aggiornato', j['name'], '| 275->251:', '251 CARATTERI' in t, '| prezzo:', 'portafoglio di chi legge' in t, '| 08:15 residui:', t.count('08:15'))
json.dump(d, open(p,'w'), ensure_ascii=False, indent=2)
print('job toccati', n)
