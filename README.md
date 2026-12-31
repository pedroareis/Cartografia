# Cartografia

Scripts em Python para criar mapas e visualizar dados climáticos: temperatura, vento, imagens de satélite e ciclones no Atlântico Sul.

![Trajetória do ciclone de 30/06 a 01/07/2020](imagens/trajetoria_ciclone.png)

*Trajetória do ciclone explosivo de 30/06 a 01/07/2020, gerada por `plot_ciclone.py`.*

## Como rodar

```bash
git clone https://github.com/pedroareis/Cartografia.git
cd Cartografia
pip install numpy matplotlib cartopy netCDF4
python Scripts/plot_ciclone.py
```

Na primeira execução, o Cartopy baixa os contornos do mapa, então é preciso ter internet.

## Scripts

### Rodam sem dados externos

| Script | O que faz |
|---|---|
| `plot_ciclone.py` | Plota a trajetória de um ciclone a partir de posições já conhecidas |
| `ExplosiveCyclogenesis.py` | Calcula a taxa de aprofundamento de um ciclone e classifica sua intensidade |
| `GraficoSimples.py` | Exemplo de dois gráficos lado a lado, com dados aleatórios |
| `MapaInterativo.py` e `MapaInterativoJupyterNotebook.ipynb` | Mapa com caixas para ligar e desligar camadas (rios, fronteiras, lagos). Usar no Jupyter, com `ipywidgets` |

### Precisam de arquivos NetCDF

Os dados não estão no repositório. Antes de rodar, troque o caminho do arquivo no script pelo do seu computador.

| Script | O que faz | Variáveis esperadas |
|---|---|---|
| `MapaSimples.py` | Mapa de anomalia de temperatura de um mês | `air` |
| `MapaSimplesLoop.py` | Um mapa de anomalia por mês, salvo em PNG | `air` |
| `PainelSimples.py` | Dois mapas lado a lado | `air` |
| `PainelAxes.py` | Painel com quatro meses de anomalia | `air` |
| `Wind.py` | Linhas de corrente do vento a 10 m | `uwnd`, `vwnd` |
| `pnmm_tcc.py` | Pressão ao nível médio do mar | `PRMSL_L101` |
| `PlottingGoesImages.py` | Temperatura de brilho do satélite GOES | `CMI` |

### Inacabados

`WindStress.py`, `tracking.py` e `cyclone tracking AS.py` ainda não rodam. Para trajetórias, use `plot_ciclone.py`.

## Classificação de ciclones explosivos

`ExplosiveCyclogenesis.py` calcula a taxa normalizada de aprofundamento, em Bergeron (B):

```
TNA = (queda de pressão em 24 h / 24) × (sen 60° / sen φ)
```

φ é a latitude média, em valor absoluto, entre o início e o fim das 24 h. Os limites seguem Sanders (1986):

| Taxa (B) | Classe |
|---|---|
| menor que 1,0 | não explosivo |
| de 1,0 a menos de 1,3 | fraco |
| de 1,3 a 1,8 | moderado |
| maior que 1,8 | forte |

**Exemplo:** com a pressão caindo de 999 para 972 hPa entre as latitudes -29,38 e -34,78, a taxa é de 1,83 B: ciclone explosivo forte.

## Referências

- SANDERS, F.; GYAKUM, J. R. Synoptic-dynamic climatology of the "bomb". *Monthly Weather Review*, 1980.
- SANDERS, F. Explosive cyclogenesis in the west-central North Atlantic Ocean, 1981–84. *Monthly Weather Review*, 1986.

## Licença

[MIT](LICENSE)
