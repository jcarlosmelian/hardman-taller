"""Línea base mecánica (sin IA): agrupaciones y umbrales del art. 118.1 LCSP sobre los menores adjudicados de una cartera.
Importes SIN IVA. Umbral: obras 40.000; servicios y suministros 15.000. Alerta si suma >= umbral (el menor exige VE inferior)."""
import csv, sys, json, re, unicodedata, collections, itertools
UMB={'Obras':40000,'Servicios':15000,'Suministros':15000}
def norm(s):
    s=unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]',' ',s)
STOP=set('de del la las el los y en a para por con al un una contrato menor suministro servicio servicios obra obras zaragoza municipal municipales ayuntamiento cm adquisicion'.split())
def toks(s): return {t for t in norm(s).split() if len(t)>3 and t not in STOP}
def run(path):
    R=[r for r in csv.DictReader(open(path,encoding='utf-8')) if r['procedimiento']=='Menor' and r['importe_adjudicacion_sin_iva']]
    for r in R: r['imp']=float(r['importe_adjudicacion_sin_iva'])
    al=[]
    def add(cat,prio,rs,umb,motivo):
        al.append(dict(categoria=cat,prioridad=prio,ids=sorted(r['id_registro'] for r in rs),n=len(rs),suma=round(sum(r['imp'] for r in rs),2),umbral=umb,motivo=motivo))
    # A. mismo NIF + mismo tipo + (mismo servicio o misma aplicación)
    g=collections.defaultdict(list)
    for r in R: g[(r['nif_adjudicatario'],r['tipo'],r['servicio_gestor'])].append(r)
    for (nif,t,s),rs in g.items():
        if len(rs)>1 and sum(x['imp'] for x in rs)>=UMB.get(t,15000): add('A mismo adjudicatario, tipo y servicio','alta',rs,UMB.get(t,15000),f'{nif} {t} {s}')
    # B. mismo NIF + mismo tipo (cualquier servicio), no cubierto por A
    g=collections.defaultdict(list)
    for r in R: g[(r['nif_adjudicatario'],r['tipo'])].append(r)
    for (nif,t),rs in g.items():
        if len(rs)>1 and sum(x['imp'] for x in rs)>=UMB.get(t,15000) and len({x['servicio_gestor'] for x in rs})>1: add('B mismo adjudicatario y tipo','media',rs,UMB.get(t,15000),f'{nif} {t}')
    # C. mismo servicio + tipo + objeto parecido (Jaccard de palabras >= 0,4), adjudicatarios distintos o no
    g=collections.defaultdict(list)
    for r in R: g[(r['servicio_gestor'],r['tipo'])].append(r)
    for (s,t),rs in g.items():
        # componentes conexas por similitud de objeto
        par={r['id_registro']:r['id_registro'] for r in rs}
        def f(a):
            while par[a]!=a: a=par[a]
            return a
        for a,b in itertools.combinations(rs,2):
            ta,tb=toks(a['objeto']),toks(b['objeto'])
            if ta and tb and len(ta&tb)/len(ta|tb)>=0.4: par[f(a['id_registro'])]=f(b['id_registro'])
        comp=collections.defaultdict(list)
        for r in rs: comp[f(r['id_registro'])].append(r)
        for c in comp.values():
            if len(c)>1 and sum(x['imp'] for x in c)>=UMB.get(t,15000): add('C mismo servicio y objeto parecido','media',c,UMB.get(t,15000),f'{s} {t}')
    # D. individuales >= umbral; E. entre 90 y 100 % del umbral
    for r in R:
        u=UMB.get(r['tipo'],15000)
        if r['imp']>=u: add('D menor por encima del umbral','alta',[r],u,r['objeto'][:60])
        elif r['imp']>=0.9*u: add('E entre el 90 y el 100 % del umbral','baja',[r],u,'')
    # F. concentración: NIF con >1 menor y suma >= 15.000 (cualquier tipo)
    g=collections.defaultdict(list)
    for r in R: g[r['nif_adjudicatario']].append(r)
    for nif,rs in g.items():
        if len(rs)>1 and sum(x['imp'] for x in rs)>=15000: add('F concentración en un adjudicatario','info',rs,15000,nif)
    # G. importes anómalos: adjudicación < 5 % del presupuesto
    for r in R:
        try: p=float(r['presupuesto_licitacion_sin_iva'])
        except: continue
        if p and r['imp']<0.05*p: add('G importe anómalo (posible precio unitario)','alta',[r],'',f"{r['imp']} frente a {p}")
    return al
if __name__=='__main__':
    al=run(sys.argv[1]); json.dump(al,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
    print(collections.Counter(a['categoria'] for a in al))
