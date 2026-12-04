"""Baixa as provas e gabaritos de TI do concurso Dataprev 2023 (Cebraspe)
direto para uma pasta (sem zip).

Como usar:  python baixar_provas_dataprev_ti.py
Resultado:  pasta provas_dataprev_2023_TI/ ao lado deste script,
            com uma subpasta por perfil (prova.pdf + gabarito.pdf).
"""
import pathlib
import urllib.request

BASE = "https://www.acheprovas.com.br/arquivos/concursos/{}/{}.pdf"

PERFIS = {
    "01 Inteligencia da Informacao": "76260b42-916e-410f-8156-a400d85ef3ff",
    "02 Engenheiro de Dados": "5d21e0d3-0256-4417-954f-0c070bc8e5fc",
    "03 Desenvolvimento de Software": "272d27ad-b2bf-470c-8eed-9281d3f5cae7",
    "04 Seguranca Cibernetica": "77a1b491-43ed-4b7f-a426-d4690a83b345",
    "05 Seguranca da Informacao e Protecao de Dados": "2c2af858-7df5-4f31-95d9-397f144a897b",
    "06 Gestao de Servicos de TIC": "921296d4-8101-4f80-9e26-0790817966e2",
    "07 Estrategia e Governanca": "484e6d43-5c7c-4df4-996a-412da7abe452",
    "08 Analise de Negocios": "8d137d65-de8d-4988-92d9-cb843e7e5da2",
    "09 Arquitetura e Engenharia Tecnologica": "4292b254-e82b-4f8c-9109-7721134fec5b",
    "10 Sustentacao Tecnologica": "0b441237-8c12-403b-b15c-f5462784f7ab",
}

SAIDA = pathlib.Path(__file__).resolve().parent / "provas_dataprev_2023_TI"


def baixar(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    falhas = []
    for perfil, uid in PERFIS.items():
        pasta = SAIDA / perfil
        pasta.mkdir(parents=True, exist_ok=True)
        for tipo in ("prova", "gabarito"):
            destino = pasta / f"{tipo}.pdf"
            if destino.exists() and destino.stat().st_size > 0:
                print(f"já existe  {perfil} - {tipo}")
                continue
            try:
                destino.write_bytes(baixar(BASE.format(uid, tipo)))
                print(f"ok         {perfil} - {tipo}")
            except Exception as e:  # segue com os demais arquivos
                falhas.append((perfil, tipo, e))
                print(f"FALHA      {perfil} - {tipo}: {e}")
    print(f"\nPronto: {SAIDA}")
    if falhas:
        print(f"{len(falhas)} arquivo(s) não baixaram; tente de novo mais tarde.")


if __name__ == "__main__":
    main()
