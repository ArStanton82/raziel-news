import json, glob

want = {'2139089334796165140','2139134622453895539','2139091116498759937','2139247839163404566','2139210103081623690','2139172365775122625'}
for path in glob.glob('*.json'):
    try: data = json.load(open(path))
    except Exception: continue
    for p in data.get('data') or []:
        if p['id'] in want:
            print(path, p['id'], p.get('created_at'))
            print(p.get('text'))
            print(p.get('public_metrics'))
            print('-'*30)
