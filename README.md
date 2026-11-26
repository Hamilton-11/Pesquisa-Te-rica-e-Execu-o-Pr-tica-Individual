# Inteligência Artificial — Trabalho 3ª Etapa
Hamilton Ferreira de Souza | Ciência da Computação | UNIPAC Barbacena

## Objetivo
Investigar RNNs, Transformers e LLMs e comparar amostragem local via Ollama. O relatório PDF acompanha o projeto. O código amplia o exemplo do professor com parâmetros de linha de comando, streaming NDJSON, registro TXT e JSON e tratamento de erros.

## Instalação (Windows / VS Code)
1. Instale Python 3.10+ (https://python.org/downloads/) e Ollama (https://ollama.com/download).
2. Extraia o ZIP e abra a pasta no VS Code (Arquivo > Abrir pasta).
3. Abra Terminal > Novo terminal. Execute:

```powershell
ollama pull qwen2.5-coder:7b
ollama list
py -m pip install -r requirements.txt
```

O download inicial exige internet e vários GB de armazenamento. Se o serviço não estiver ativo, execute `ollama serve` em outro terminal. Se a porta já estiver ocupada pelo próprio Ollama, não inicie outra instância. Teste com `ollama run qwen2.5-coder:7b` e saia com `/bye`.

## Execução
```powershell
py main.py --experimento --top-p 0.9 --num-predict 1024 --repeticoes 3
```
O mesmo prompt é usado em A (0.0), B (0.9), C (1.5). Cada repetição usa a mesma seed entre cenários. Após baixar dependências e modelo, pode desconectar a internet. A inferência usa localhost. Registre CPU/GPU, RAM, versão (`ollama --version`) e modelo (`ollama show qwen2.5-coder:7b`).

Execução personalizada:
```powershell
py main.py --temperature 0.8 --top-p 0.95 --num-predict 500
```

## Resultados
Cada execução cria uma pasta em `resultados/`, com TXT da resposta e JSON de métricas. Não há resultados reais pré-inseridos. Compare compilação, ordenação correta, documentação, coerência, tokens e velocidade. Extraia o código C de cada resposta e compile com `gcc -Wall -Wextra -std=c11 arquivo.c -o teste.exe` se GCC estiver instalado. Teste entradas vazias (se suportadas), unitárias, repetidas, negativas e invertidas. Registre falhas e truncamentos sem alterar as respostas originais. Preencha `analise_resultados.md`.

## Entrega
No GitHub, crie um repositório `ia-trabalho-3-etapa`, use Add file > Upload files e envie os arquivos extraídos (não apenas o ZIP), incluindo resultados e análise preenchida. Commit changes. Copie o endereço do repositório. No portal, envie o PDF e o ZIP atualizado com resultados, conforme campos disponíveis. Não publique dados pessoais adicionais nem credenciais.
