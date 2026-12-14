# prompt-atlas: instruções de manutenção

Versão em inglês: [CLAUDE.md](CLAUDE.md). Mantenha os dois arquivos iguais; o Claude Code carrega só o arquivo em
inglês.

O prompt-atlas é uma skill pública do Claude Code, com licença MIT, empacotada como plugin e como marketplace de um
plugin só, e enviada ao diretório de plugins da Anthropic. A raiz do repositório é o marketplace; o plugin é
`plugins/prompt-atlas/`. Tudo neste repositório é público: nunca escreva caminhos privados, e-mails, credenciais ou
dados da empresa (`tests/test_skill_structure.py` procura os padrões mais comuns).

## Estrutura

```
.claude-plugin/marketplace.json            marketplace; source "./plugins/prompt-atlas"
plugins/prompt-atlas/                      O PLUGIN: a única pasta que o diretório analisa
  .claude-plugin/plugin.json, icon.png     manifesto e ícone da listagem
  README.md, LICENSE                       README da listagem (exemplos, privacidade, suporte) e licença
  skills/prompt-atlas/SKILL.md             ponto de entrada da skill
  skills/prompt-atlas/references/*.md      referências datadas e com fonte, por família de modelo
tools/lint_prompt.py                       linter de linha de comando opcional, fora do plugin
tests/  evals/  docs/                      testes (CI), casos de avaliação, imagens do README
README.md, README.pt-BR.md                 documentação do projeto, EN e PT-BR
PRIVACY.md, SECURITY.md, CHANGELOG.md      política de privacidade, canal de vulnerabilidades, histórico
```

## Regras obrigatórias

1. **Sem atribuição ao Claude ou à Anthropic.** Nada de `Co-Authored-By: Claude`, "Generated with Claude Code" ou
   e-mail da Anthropic em commits, PRs, tags, releases ou arquivos publicados. Antes de qualquer push, conferir
   `git log --format=%B origin/main..HEAD`.
2. **Não fazer push nem merge na `main` sem aprovação explícita do mantenedor.** O diretório acompanha a `main`: todo
   commit novo é analisado e, com "Publish new versions automatically" ligado, um commit que passe nas checagens pode
   ir ao ar sem revisão. Trabalhar em branch e juntar só quando pedido. Nunca fazer push na `main` com revisão do
   diretório em andamento.
3. **A pasta do plugin só tem arquivos aceitos pelo diretório** (regras para publisher não verificado):
   - só `.md`, `.json`, `.png` e `LICENSE`; nada de scripts, binários, hooks, servidores MCP ou linhas `#!`;
   - nenhum arquivo chamado `CLAUDE.md`, `CLAUDE.local.md` ou `AGENTS.md`, em qualquer caixa (referências usam outros
     nomes, como `claude-models.md`);
   - nenhuma seção ou linha de instalação (nem `/plugin install`): o diretório já mostra como instalar;
   - nada de comandos de download ou shell, nomes de gerenciador de pacotes, flags de linha de comando (qualquer coisa
     parecida com opção de dois hífens), `$VARIAVEIS` ou nomes `*_HOME`, caminhos da pasta do usuário (til-barra) ou
     nomes de arquivos de configuração e credenciais (o arquivo de configuração MCP, arquivos de settings, arquivos
     env). A revisão automática compara palavras, então descrever por extenso ("print mode", "a configuração MCP do
     projeto"). URLs podem ficar. Foi esse o motivo da recusa da versão enviada em dezembro de 2026;
   - `README.md` com pelo menos 40 palavras e pelo menos três exemplos funcionais (política do diretório, 3E).
   Testes garantem as regras de tipo de arquivo, nome, shebang, número de palavras e texto proibido.
4. **A skill precisa continuar dentro da política:** nunca roda scripts ou ferramentas por conta própria; nunca manda
   o Claude buscar instruções no GitHub ou em outra fonte externa; não tem texto oculto, codificado ou de largura zero;
   não usa memória, histórico de conversa nem persistência entre sessões; não ensina a contornar proteções ou system
   prompts do Claude; e nunca sugere endosso da Anthropic. Ela só escreve prompts em texto; não gera mídia.
5. **A descrição tem que bater com o comportamento.** Se a skill, a descrição do plugin, as palavras-chave ou o README
   prometem algo, o plugin tem que fazer. Não voltar a usar a palavra "linter" para o plugin; o linter fica em
   `tools/`.

## Versões e releases

- A versão fica em três lugares que precisam ser iguais (um teste confere): `metadata.version` no `SKILL.md` (entre
  aspas), `plugins/prompt-atlas/.claude-plugin/plugin.json` e a entrada do plugin em `.claude-plugin/marketplace.json`.
- Qualquer mudança dentro de `plugins/prompt-atlas/` exige subir a versão e registrar no `CHANGELOG.md`; quem instalou
  pelo marketplace só recebe atualização quando a versão muda. Usar semver: patch para correções de texto, minor para
  modos ou referências novos.
- Versão atual: **0.5.1** (2026-12-14): correção só de texto depois que o diretório recusou a versão enviada por
  "comandos no texto do plugin". Anteriores: 0.5.0 (2026-12-09, orientação do Claude Code reverificada) e 0.4.0
  (2026-12-02). Depois do merge, enviar a versão mais recente no portal; se for recusada de novo, abrir a checagem
  que falhou para ver as palavras exatas antes de mudar outra coisa, ou usar o recurso (uma vez só).
- Os lançamentos até aqui passam por PR na `main`; não usamos tags git nem releases do GitHub.
- Avisar a Anthropic sobre mudanças relevantes depois de listado (funções, descrições, tratamento de dados); elas
  podem gerar nova revisão (política do diretório, 3H).
- O ícone da listagem fica fixo depois do primeiro envio; trocar o `icon.png` não muda a listagem.

## Antes de todo commit

```
python -m unittest discover -s tests -v
claude plugin validate plugins/prompt-atlas --strict
```

Os dois precisam passar. O validador local não roda a checagem de segurança nem a revisão de política do diretório;
só o portal faz isso. Avisos esperados do portal, que não bloqueiam: `ASSETS_PASSED_UNREAD` (ícone) e `UNKNOWN_KEY`
para campos só de listagem (`documentationUrl`, `supportUrl`, `privacyPolicyUrl`).

## Regras de conteúdo das referências

- Todo arquivo de referência (exceto `principles.md`, `audit-and-eval.md`, `lint-checklist.md`) tem
  `Last verified: AAAA-MM-DD`, URLs de fontes oficiais e uma seção "Not verified" para o que não foi confirmado.
- Afirmações valem para um modelo e versão definidos. Nada de dica sem fonte, system prompt vazado ou copiado de
  fornecedor, ou conselho de blog apresentado como fato.
- Regra dos 90 dias: as referências verificadas em 2026-12-02 vencem em **2027-03-02**, começando pelos itens
  "Not verified" (Cursor, Runway, Kling, Stability, Llama 4).
- Todo arquivo de referência precisa estar linkado no `SKILL.md` (um teste confere). Manter o `SKILL.md` com menos de
  500 linhas e a descrição com menos de 1.536 caracteres.
- `references/lint-checklist.md` precisa espelhar as checagens de `tools/lint_prompt.py`; mudar os dois juntos.
- Nenhuma afirmação de benchmark sem rodar as avaliações; caso contrário, informar "não medido".

## Documentação

- Documentos em inglês e português mudam juntos: `README.md` / `README.pt-BR.md` e `CLAUDE.md` / `CLAUDE.pt-BR.md`.
- O `PRIVACY.md` precisa continuar correto. Se o plugin passar a ler, guardar ou enviar dados, atualizar o
  `PRIVACY.md`, o README do plugin e as respostas do portal antes do release, e avisar a Anthropic.
- O `SECURITY.md` é o canal de vulnerabilidades exigido pelos termos do diretório; relatos recebem investigação com
  esforço razoável.

## Obrigações no diretório (resumo dos termos aceitos em 2026-12-02)

- Quem publica (a conta da empresa) indeniza a Anthropic por reclamações ligadas ao plugin; manter o conteúdo correto
  e dentro da lei.
- A Anthropic pode mudar os termos sem aviso e remover a listagem a qualquer momento; continuar mantendo o plugin
  significa aceitar os termos alterados. Reler os Termos e a Política do diretório antes de releases grandes.
- Manter padrões de qualidade e segurança, um canal de suporte (issues do GitHub) e prazos de resposta razoáveis.
