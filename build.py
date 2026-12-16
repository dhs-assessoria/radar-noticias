"""Monta index.html a partir de template.html + data.json. Uso: python3 -I build.py"""
import json, pathlib, re
base = pathlib.Path(__file__).resolve().parent
d = json.loads((base / "data.json").read_text(encoding="utf-8"))
SEG = {"Todos", "Comércio", "Indústria", "Serviços", "Saúde", "Agro e cooperativas", "Construção",
       "Transporte", "Financeiro e seguros", "Empregador doméstico"}
AREA = {"Fiscal", "Departamento pessoal", "Contábil", "Financeiro e BPO", "Legal e societário"}
DATA = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ids = [i["id"] for i in d["itens"]]
assert len(ids) == len(set(ids)), "id repetido"
assert len(ids) <= 40, f"{len(ids)} itens: o máximo é 40"
falta = [p["id"] for p in d["destaques"] if p["id"] not in ids]
assert not falta, f"destaques sem item: {falta}"
for i in d["itens"]:
    for k in ("id", "data", "fonte", "tipo", "tema", "segmentos", "areas", "titulo", "link",
              "resumo", "quem", "acao", "nota"):
        assert k in i and i[k] not in ("", None, []), f"{i.get('id')} sem {k}"
    assert DATA.match(i["data"]), f"{i['id']}: data"
    assert i["tipo"] in ("oficial", "portal"), f"{i['id']}: tipo"
    assert set(i["segmentos"]) <= SEG, f"{i['id']}: segmento desconhecido {set(i['segmentos']) - SEG}"
    assert set(i["areas"]) <= AREA, f"{i['id']}: área desconhecida {set(i['areas']) - AREA}"
    assert i["link"].startswith("https://"), f"{i['id']}: link"
    if i.get("link_oficial"):
        assert i["link_oficial"].startswith("https://"), f"{i['id']}: link_oficial"
    if i.get("prazo"):
        assert DATA.match(i["prazo"]), f"{i['id']}: prazo"
        assert i.get("prazo_txt"), f"{i['id']}: prazo sem prazo_txt"
    assert 1 <= i["nota"] <= 5, f"{i['id']}: nota"
for f in d["fontes"]:
    assert f["status"] in ("ok", "parcial", "fora"), f["nome"]
    assert f["url"].startswith("https://"), f["nome"]
js = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
html = (base / "template.html").read_text(encoding="utf-8").replace("/*__DATA__*/", js)
assert "/*__DATA__*/" not in html
(base / "index.html").write_text(html, encoding="utf-8")
print("ok", len(ids), "itens,", len(d["destaques"]), "destaques,",
      sum(1 for i in d["itens"] if i.get("prazo")), "prazos")
