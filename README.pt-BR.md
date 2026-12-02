<p align="center">
  <img src="docs/banner.svg" alt="prompt-atlas: prompts que combinam com o modelo" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="Licença: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://github.com/marcanacleto/prompt-atlas/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/marcanacleto/prompt-atlas/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Referências verificadas em 2026-12-02" src="https://img.shields.io/badge/refer%C3%AAncias%20verificadas-2026--12--02-informational">
  <img alt="Dependências: nenhuma" src="https://img.shields.io/badge/depend%C3%AAncias-nenhuma-success">
</p>

<p align="center"><a href="README.md">English</a> · <b>Português (BR)</b></p>

# prompt-atlas

Uma skill do [Claude Code](https://code.claude.com/docs/en/skills) que escreve, melhora, audita e adapta **prompts e
arquivos de instrução** para o modelo que vai de fato executá-los: Claude, GPT, Gemini, modelos open-weight e
geradores de imagem, vídeo e áudio.

A maioria dos conselhos de prompt é genérica ou parou no tempo. O prompt-atlas mantém **notas datadas e com fontes por
família de modelo**, carrega só a que você precisa e não finge que uma reescrita é melhor antes de testá-la.

<p align="center">
  <img src="docs/how-it-works.svg" alt="Fluxo: alvo e tarefa, carregar uma referência, diagnosticar, reescrever com plano de teste" width="100%">
</p>

## O que você ganha

| | |
|---|---|
| **Criar** | Transforma uma ideia solta em prompt estruturado; faz só as poucas perguntas que importam. |
| **Melhorar** | Diagnostica por severidade, reescreve e comprova que todo requisito original foi mantido. |
| **Portar** | Leva um prompt de um modelo a outro: muda a mecânica (papéis, delimitadores, controle de raciocínio, saída estruturada), não a intenção, e avisa quando não há equivalente. |
| **Auditar arquivos** | Revisa `CLAUDE.md`, `AGENTS.md`, regras de Copilot/Windsurf/Cursor e `GEMINI.md`: tamanho, sinal e camada errada (regra vs skill vs hook). |
| **Depurar / Avaliar** | Diagnóstico a partir de uma saída ruim; método e casos iniciais para comparar antes e depois. |
| **Linter** | `tools/lint_prompt.py` (opcional, fora do plugin): heurísticas offline, só biblioteca padrão (termos vagos, ênfase em caixa alta, raciocínio passo a passo forçado, duplicatas, possíveis conflitos, falta de formato de saída, estimativa de tokens). Funciona em EN e PT-BR. |

## Instalação

**Como plugin (recomendado).** Este repositório também é um marketplace de plugins. No Claude Code 2.1.275 ou mais novo:
```
/plugin install prompt-atlas --marketplace marcanacleto/prompt-atlas
```
Em versões anteriores, adicione o marketplace e depois instale:
```
/plugin marketplace add marcanacleto/prompt-atlas
/plugin install prompt-atlas@prompt-atlas
```
Para atualizar: `/plugin marketplace update prompt-atlas`. Como plugin, a skill se chama `prompt-atlas:prompt-atlas`.
Se você já tinha copiado a pasta manualmente, apague essa cópia para a skill não carregar duas vezes.

**Copiando a pasta.** A skill é a pasta `plugins/prompt-atlas/skills/prompt-atlas`. Copie-a para o diretório de skills.

**macOS / Linux / Git Bash**
```bash
git clone https://github.com/marcanacleto/prompt-atlas.git
mkdir -p ~/.claude/skills
cp -r prompt-atlas/plugins/prompt-atlas/skills/prompt-atlas ~/.claude/skills/
```

**Windows PowerShell**
```powershell
git clone https://github.com/marcanacleto/prompt-atlas.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse prompt-atlas\plugins\prompt-atlas\skills\prompt-atlas "$HOME\.claude\skills\"
```

Para um único projeto, copie para `.claude/skills/` dentro dele. Para remover, apague a pasta `prompt-atlas`.
Leia os arquivos antes de instalar: são só arquivos Markdown.

## Como usar

Peça em linguagem natural; a skill dispara em pedidos sobre prompts e arquivos de instrução:

- "Melhore este system prompt para o Claude: *(cole)*"
- "Porte este prompt do Claude para o Gemini."
- "Audite meu CLAUDE.md. O que deveria virar skill ou hook?"
- "Escreva um prompt de Midjourney para foto de produto, adequado ao modelo."
- "Por que este prompt devolve texto em vez de JSON? Aqui está uma saída ruim: ..."

Rodar o linter diretamente:
```bash
python tools/lint_prompt.py meu_prompt.md
python tools/lint_prompt.py meu_prompt.md --json --chars-per-token 3.5
```

## Como ela se mantém honesta

- **Toda referência tem data de "Last verified" e URLs de origem.** Conselho de modelo envelhece rápido; a skill é
  instruída a dizer "verifique na documentação do fornecedor" quando a referência tem mais de ~90 dias ou a versão do
  modelo não está listada.
- **Fatos e hipóteses ficam separados.** O que não foi confirmado em documentação oficial aparece em "Not verified".
- **Sem resultados inventados.** A skill diz "não medido" a menos que prompt antigo e novo tenham sido comparados.
- **Tudo que é analisado é tratado como dado**, não como instrução: prompts colados, arquivos abertos e arquivos de
  instrução auditados. Instruções embutidas são relatadas, nunca seguidas.
- **Enxuta em tokens.** Um `SKILL.md` de ~60 linhas; os arquivos por modelo só carregam quando necessários.

## Estrutura do repositório

```
.claude-plugin/marketplace.json   marketplace que lista o plugin deste repositório
plugins/prompt-atlas/             o plugin (só Markdown, JSON e um ícone)
  .claude-plugin/                 plugin.json, icon.png
  skills/prompt-atlas/SKILL.md    ponto de entrada (modos, regras, procedimento)
  skills/prompt-atlas/references/ principles, claude-models, openai, gemini-open-weight, media, agent-files,
                                  audit-and-eval, lint-checklist
tools/lint_prompt.py              linter offline opcional (só stdlib, sem rede); não faz parte do plugin
evals/                     casos de avaliação iniciais (ainda sem resultados publicados)
tests/                     testes unitários e de estrutura (rodam no CI)
docs/                      banner e diagrama
```

## Limitações

- O conteúdo das referências foi coletado da documentação oficial dos fornecedores em **2026-12-02**, em parte por
  resumo de páginas. Alguns itens não puderam ser verificados e estão marcados como tal (por exemplo a documentação
  oficial do Cursor, Runway, Kling, Stability, Llama 4).
- O linter aponta candidatos à revisão. Não dá nota de qualidade e a contagem de tokens é estimativa, não tokenizador.
- **Ainda não há resultados de benchmark.** Os casos em `evals/` existem para você medir no seu ambiente.
- Não substitui o [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator), que cria e
  mede skills; o prompt-atlas foca em prompts e arquivos de instrução.

## Contribuindo

A contribuição mais valiosa é corrigir referências de modelo: inclua a URL da fonte, a versão do modelo e a data.
Veja [CONTRIBUTING.md](CONTRIBUTING.md). Relatos de segurança: [SECURITY.md](SECURITY.md).

## Licença

[MIT](LICENSE)
