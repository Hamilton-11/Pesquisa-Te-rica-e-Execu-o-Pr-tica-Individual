import argparse
import json
from pathlib import Path
from datetime import datetime
import requests

URL = 'http://localhost:11434/api/generate'
PROMPT = 'Escreva um algoritmo de ordenação Bubble Sort em C bem documentado.'

def gerar(modelo, prompt, temperatura, top_p, num_predict, destino, seed=42):
    payload = {'model': modelo, 'prompt': prompt, 'stream': True,
               'options': {'temperature': temperatura, 'top_p': top_p,
                           'num_predict': num_predict, 'seed': seed}}
    partes = []
    final = None
    with requests.post(URL, json=payload, stream=True, timeout=(10, 600)) as resposta:
        resposta.raise_for_status()
        for linha in resposta.iter_lines():
            if not linha:
                continue
            dado = json.loads(linha)
            if dado.get('error'):
                raise RuntimeError(dado['error'])
            trecho = dado.get('response', '')
            partes.append(trecho)
            print(trecho, end='', flush=True)
            if dado.get('done'):
                final = dado
                break
    if final is None:
        raise RuntimeError('Fluxo interrompido antes da conclusão.')
    destino.write_text(''.join(partes), encoding='utf-8')
    n = final.get('eval_count', 0)
    dur = final.get('eval_duration', 0)
    meta = {'modelo': modelo, 'prompt': prompt, **payload['options'],
            'tokens': n, 'tokens_por_segundo': n * 1e9 / dur if dur else None,
            'duracao_total_s': final.get('total_duration', 0)/1e9,
            'motivo_fim': final.get('done_reason'), 'arquivo': destino.name}
    destino.with_suffix('.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'\n\nSalvo: {destino} | Tokens: {n}')
    return meta

def main():
    p = argparse.ArgumentParser(description='Laboratório local de inferência Ollama')
    p.add_argument('--model', default='qwen2.5-coder:7b')
    p.add_argument('--prompt', default=PROMPT)
    p.add_argument('--temperature', type=float, default=0.2)
    p.add_argument('--top-p', type=float, default=0.9)
    p.add_argument('--num-predict', type=int, default=1024)
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--experimento', action='store_true')
    p.add_argument('--repeticoes', type=int, default=1)
    a = p.parse_args()
    if not 0 <= a.temperature <= 2 or not 0 < a.top_p <= 1 or a.num_predict < 1 or a.repeticoes < 1:
        p.error('Temperatura: 0–2; top-p: (0,1]; num-predict e repeticoes positivos.')
    pasta = Path('resultados') / datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    pasta.mkdir(parents=True)
    try:
        for i in range(a.repeticoes):
            for nome, t in [('A', 0.0), ('B', 0.9), ('C', 1.5)] if a.experimento else [('individual', a.temperature)]:
                print(f'\n--- {nome} | T={t} | repetição {i+1} ---')
                gerar(a.model, a.prompt, t, a.top_p, a.num_predict, pasta / f'{nome}_{i+1}.txt', a.seed+i)
    except (requests.RequestException, ValueError, RuntimeError, OSError) as e:
        p.exit(1, f'\nErro: {e}\nConfira se o Ollama está ativo e o modelo instalado.\n')

if __name__ == '__main__':
    main()
