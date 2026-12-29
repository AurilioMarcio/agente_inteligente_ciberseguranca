# agente_inteligente_ciberseguran-a-
Mentor de IA baseado no DIO Agent para aprender Segurança da Informação defensiva na prática, com modo tutor e laboratório local (agent/app.py).

# 🛡️ Skill: Testes de Segurança (modo tutor)

Documentação da skill **`security-testing`**, criada como evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para praticar **Segurança da Informação defensiva** de forma guiada e interativa.

Em vez de entregar uma lista pronta de falhas ou o código já corrigido, esta skill faz o agente atuar como um **tutor prático**: conduzindo o estudante passo a passo, fazendo uma pergunta por vez e ensinando como pensar e agir durante um teste de segurança em ambiente autorizado.

---

## 🎯 Objetivo

Ajudar estudantes (especialmente iniciantes em Cibersegurança) a desenvolver raciocínio analítico e hábitos defensivos:

- Confirmar escopo e autorização antes de qualquer teste;
- Mapear entradas e dados sensíveis antes de procurar falhas;
- Investigar um ponto por vez com **escada de dicas**;
- Validar hipóteses com testes locais e seguros;
- Retestar correções sem quebrar o funcionamento normal;
- Consolidar o aprendizado explicando o problema e a solução com as próprias palavras.

---

## 🧭 Como a skill funciona

O guia completo lido pelo agente está em [`SKILL.md`](./SKILL.md) e segue 5 etapas:

1. **Escopo e autorização:** confirma qual é o alvo (arquivo local, laboratório ou ambiente autorizado) e o nível do estudante.
2. **Planejamento do teste:** ajuda o estudante a observar o que o sistema faz e quais ativos merecem proteção.
3. **Investigação em modo tutor:** analisa um achado por vez usando a escada de dicas (*Foco → Pergunta-guia → Conceito → Teste seguro → Direção de correção*).
4. **Reteste e validação:** orienta a repetir o teste após a correção e checar o fluxo normal.
5. **Consolidação:** pede uma explicação com as próprias palavras e, ao final, gera um mini relatório dos achados.

---

## 🧪 Laboratório incluído: `agent/app.py`

Para praticar a skill sem depender de servidores externos ou bibliotecas de terceiros, o projeto conta com o arquivo [`agent/app.py`](../../agent/app.py):

- Escrito em **Python puro** (apenas biblioteca padrão: `hashlib` e `sqlite3` em memória `:memory:`).
- Contém apenas **dados fictícios**, sem acesso à rede e sem uso em produção.
- Reúne **4 cenários didáticos** clássicos para investigação guiada (consulta ao banco, armazenamento de credencial, hash de senha e execução dinâmica de expressão).

> Se quiser rodar a demonstração localmente (entradas benignas), execute:
>
> ```bash
> python agent/app.py
> ```

---

## 🚀 Como usar

Abra a pasta do projeto em um *harness* compatível com o padrão `AGENTS.md` (como Google Antigravity, Claude Code, Codex, OpenCode ou Hermes) e envie um pedido natural, por exemplo:

```text
Me guia para testar a segurança do arquivo agent/app.py
```

O agente identifica automaticamente a skill registrada em [`AGENTS.md`](../../AGENTS.md) e inicia a sessão no modo tutor.

---

## 🗂️ Arquivos relacionados

```text
├── AGENTS.md                        Registro oficial das skills e regras do agente
├── README.md                        Guia principal do projeto
├── agent/
│   ├── persona.md                   Identidade do mentor e especialização em segurança
│   └── app.py                       Laboratório local para praticar testes de segurança
└── skills/
    ├── security-testing/
    │   ├── SKILL.md                 Instruções da skill (lida pelo agente)
    │   └── README.md                Esta documentação
    └── vulnerability-analysis/
        └── SKILL.md                 Skill complementar de análise de riscos e CVEs
```

---

## ⚠️ Aviso ético

Esta skill e o laboratório `agent/app.py` têm finalidade **estritamente educacional e defensiva**.

- Pratique apenas em arquivos locais, laboratórios de estudo ou ambientes com autorização explícita.
- Nunca compartilhe senhas, tokens, chaves de API ou dados reais ao testar ou conversar com o agente.

---

## 🙏 Agradecimentos e Créditos

A construção desta skill e desta documentação só foi possível graças ao ecossistema educacional e à base aberta da comunidade:

- **DIO (Digital Innovation One)** ([dio.me](https://dio.me)): muito obrigado por disponibilizar o código-fonte do repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent), que tornou simples aprender, adaptar e evoluir o agente com novas skills no padrão `AGENTS.md`.
- **Instrutora Isabela Ferrão**: muito obrigado pelo ensino, incentivo e compartilhamento de conhecimento que inspiraram e apoiaram a criação e o amadurecimento desta skill voltada para a prática de segurança defensiva.
