# Instalação e primeiro uso

## Mac e Linux

Para organizar o projeto no Mac, abra o Terminal. O comando de clone recusa sobrescrever uma pasta já preenchida.

```bash
mkdir -p "$HOME/repositories"
cd "$HOME/repositories"
git clone https://github.com/wesleysfavarin/sovereign-premium-web-design-suite-plugin.git
cd sovereign-premium-web-design-suite-plugin
open demo/Mare.html
```

No Linux, substitua a última linha por `xdg-open demo/Mare.html`. No Windows, use o ZIP do GitHub e abra o HTML pelo Explorador. Para o restante, execute os comandos na raiz do catálogo. No Windows, o comando Python pode ser `py -3`.

## Catálogo Codex

Use um cliente com suporte a `codex plugin`. Confirme com `codex plugin --help`. No terminal, dentro da raiz do projeto, registre a pasta e instale os itens desejados. Mantenha a pasta no mesmo local.

```bash
codex plugin marketplace add "$PWD"
codex plugin add motionsites-ai@sovereign-web
codex plugin add ui-ux-pro-max@sovereign-web
codex plugin add ai-ui-ux-motion-engine@sovereign-web
codex plugin add impeccable@sovereign-web
codex plugin add brief2motion@sovereign-web
codex plugin add premium-web-design-suite@sovereign-web
codex plugin list
```

No PowerShell, use `codex plugin marketplace add (Get-Location).Path` na primeira linha. Cada item funciona separadamente. A suíte sozinha pode produzir um plano e apontar módulos ausentes. Instale os cinco para usar os recursos em conjunto.

## ChatGPT Work

Em um cliente desktop com suporte a catálogos locais, abra a raiz do projeto e procure a fonte **SOVEREIGN Premium Web Design Suite** em Plugins. Se necessário reabra o aplicativo. Se a fonte não aparecer, confira a versão do cliente e as políticas do workspace. Uma instalação na CLI não comprova instalação no celular. Quando a skill estiver disponível no Work, selecione-a com @ e faça o pedido normalmente.

O arquivo de catálogo está em [marketplace.json](../.agents/plugins/marketplace.json). Cada pasta de plugin tem um manifesto portátil e um manifesto de compatibilidade Codex. Consulte a [documentação da OpenAI](https://developers.openai.com/plugins/build/plugins).

## Execução local

| Uso | Dependências |
|---|---|
| Plano, hashes, testes Python e pesquisa UI/UX | Python 3.10+ |
| Roteamento Brief2Motion e validação de cena | Node.js 22+ |
| Capturas MotionSites | Python com Playwright e Chrome ou Chromium |
| Motor Impeccable | Python e binário oficial 0.1.42 com SHA-256 conferido |
| Vídeo e extração de quadros | Bash, FFmpeg e ffprobe |
| Testes complementares | Dependências fixadas em qa/package-lock.json |

Para testar a busca e a escolha de movimento sem baixar o motor nativo, use Python e Node.js.

```bash
python3 scripts/suite.py demo/BRIEF.md --run
```

Para a análise completa da demonstração, leia os scripts antes de executá-los. Os comandos a seguir instalam dependências locais e baixam o motor oficial. Use um ambiente isolado. A primeira preparação precisa de internet e espaço em disco.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install playwright==1.62.0
python3 -m playwright install chromium
python3 plugins/impeccable/skills/impeccable/scripts/engine.py --fetch
python3 scripts/suite.py demo/BRIEF.md --run --site demo/site --cinema demo/cinema.json --visual
```

Confira cada campo `exit` e as mensagens. As capturas ficam em uma pasta visual-* junto ao briefing. O estado `manual` indica que a instalação não foi encontrada, `changed` indica divergência de integridade e `verified` indica que os arquivos conferidos correspondem à versão registrada. Uma execução pode ter etapas manuais. O status do processo sozinho não comprova que todas as verificações ocorreram.

Use `--root` apenas com caminhos confiáveis. Nunca abra um site desconhecido com `--visual` sem revisão. Uma página pode carregar conteúdo externo ao abrir. O roteador não exige chaves nem faz assinatura. Plataformas de IA, APIs externas e hospedagem podem impor limites e custos próprios.
