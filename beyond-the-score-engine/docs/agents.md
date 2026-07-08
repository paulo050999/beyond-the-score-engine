# AGENTS.md

# Beyond the Score — Guia para Agentes de IA e Colaboradores

## Objetivo do Projeto

**Beyond the Score** é um laboratório de análise de futebol baseado em dados.

O projeto não tem como foco publicar notícias, rumores ou conteúdos opinativos. Seu objetivo é transformar dados esportivos em análises, estatísticas, visualizações e insights que ajudem a compreender o jogo além do resultado final.

Toda decisão de arquitetura deve priorizar escalabilidade, organização e reutilização de código.

---

# Filosofia

Este projeto segue alguns princípios fundamentais:

* Código limpo (Clean Code)
* Simplicidade antes de complexidade
* Arquitetura modular
* Reutilização de código (DRY)
* Responsabilidade única (SRP) sempre que fizer sentido
* Evolução incremental
* Commits pequenos e descritivos

Sempre prefira melhorar o código existente em vez de reescrever funcionalidades que já funcionam.

---

# Visão de Longo Prazo

O Beyond the Score deverá evoluir para uma plataforma capaz de:

* consumir dados da API-Football;
* organizar dados históricos;
* gerar datasets próprios;
* produzir análises estatísticas;
* calcular métricas avançadas;
* gerar conteúdo automatizado;
* alimentar redes sociais;
* servir como portfólio profissional.

---

# Estrutura do Projeto

Cada diretório possui uma responsabilidade clara.

## api/

Responsável exclusivamente pela comunicação com APIs externas.

Exemplos:

* API-Football
* APIs futuras

Nenhuma regra de negócio deve ficar nesta camada.

---

## services/

Contém as regras de negócio.

Os services utilizam a camada de API para produzir informações úteis ao restante do sistema.

---

## data/

Armazena arquivos CSV e outros dados gerados pelo projeto.

Evitar colocar arquivos temporários.

---

## docs/

Documentação do projeto.

Sempre que uma decisão importante for tomada, documentá-la aqui.

---

# Convenções de Código

Preferir:

* funções pequenas;
* nomes descritivos;
* baixo acoplamento;
* alta legibilidade;
* reutilização.

Evitar:

* duplicação de código;
* funções gigantes;
* números mágicos;
* comentários desnecessários.

O código deve ser autoexplicativo sempre que possível.

---

# API-Football

Toda comunicação com a API deve passar pela classe central `FootballAPI`.

Não realizar chamadas diretas utilizando `requests.get()` espalhadas pelo projeto.

A classe `FootballAPI` deve:

* centralizar autenticação;
* centralizar URLs;
* tratar erros;
* expor métodos reutilizáveis.

---

# Tratamento de Erros

Toda comunicação externa deve tratar:

* Timeout
* ConnectionError
* HTTPError
* respostas inválidas
* erros retornados pela própria API

Evitar falhas silenciosas.

As mensagens de erro devem facilitar a depuração.

---

# Git

Preferir commits pequenos.

Exemplos:

* feat:
* fix:
* refactor:
* docs:
* test:
* chore:

Evitar commits que misturem diversas funcionalidades.

---

# Desenvolvimento

Antes de implementar novas funcionalidades:

1. Verificar se já existe código semelhante.
2. Reutilizar sempre que possível.
3. Refatorar antes de duplicar.
4. Manter compatibilidade com funcionalidades existentes.

---

# Papel dos Agentes de IA

Ao modificar este projeto, um agente de IA deve:

* compreender a arquitetura existente antes de alterar arquivos;
* preferir pequenas mudanças;
* explicar alterações relevantes antes de implementá-las;
* preservar compatibilidade sempre que possível;
* não criar novas estruturas sem justificativa técnica.

---

# Roadmap Atual

## Sprint 1 — Genesis ✅

* Estrutura inicial
* Git
* README
* Documentação
* Primeira integração com API-Football
* Geração de CSV

## Sprint 2 — Core API Layer 🚧

Objetivos:

* Centralizar comunicação com a API-Football.
* Criar camada reutilizável para requisições.
* Implementar tratamento de erros.
* Reduzir duplicação de código.

---

# Missão

Toda decisão tomada neste projeto deve responder à seguinte pergunta:

> "Isso ajuda o Beyond the Score a analisar futebol de forma mais inteligente, organizada e escalável?"

Se a resposta for "não", a implementação deve ser reavaliada.
