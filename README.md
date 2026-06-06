# AC Speed Limiter

Projeto baseado no template de [huntervaners/Template_Assetto_Corsa_App](https://github.com/huntervaners/Template_Assetto_Corsa_App).

## O que este app mostra

- velocidade atual
- marcha
- porcentagem de acelerador
- porcentagem de freio

## Estrutura

- `ac-speed-limiter/ac-speed-limiter.py`
- `ac-speed-limiter/third_party/`

## Como usar

Copie a pasta `ac-speed-limiter` para `assettocorsa/apps/python/` e habilite o app no jogo ou no Content Manager.

## Observação

O app mantém a base do template original, incluindo `SimInfo` e o callback `appGL()`, mas usa a janela em `400x400` e atualiza os dados do carro em tempo real.

## Debug

O arquivo principal tem a variável `DEBUG = True`.

- `True` habilita logs detalhados no `py_log.txt`
- `False` desliga os logs

## Speed limiter

Nesta branch existe um botão `Limiter: ON/OFF` na janela.

- o estado do limitador é ligado e desligado pelo botão
- a lógica avalia quando a velocidade passa de `150 km/h`
- a API Python base do Assetto Corsa expõe telemetry e UI, mas não um método oficial de escrita direta no acelerador
