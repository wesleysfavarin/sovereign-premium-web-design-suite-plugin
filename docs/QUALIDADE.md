# Testes reproduzíveis

O comando abaixo confere manifestos, nomes, arquivos e hashes dos plugins, seleção por briefing e detecção de uma fonte sem registro de uso. Ele funciona offline.

```bash
python3 -B -m unittest discover -s tests -v
```

Para testar o navegador, use Node.js 22+ e um Chromium compatível. Confira o lock e a auditoria antes de instalar. As etapas de preparação podem acessar o registro npm.

```bash
(cd qa && npm audit && npm ci --ignore-scripts --no-fund)
export BRIEF2MOTION_DEPS="$PWD/qa"
export BRIEF2MOTION_AXE_CACHE="$PWD/qa/node_modules/axe-core"
export BRIEF2MOTION_OFFLINE=1
node plugins/brief2motion/skills/brief2motion/scripts/check_site.mjs demo/site --out qa/results --json
```

Se o executável não for localizado, defina BRIEF2MOTION_CHROME com seu caminho absoluto. Para usar o Lighthouse, sirva apenas a pasta da demonstração em uma janela do terminal.

```bash
python3 -m http.server 8318 --bind 127.0.0.1 --directory demo/site
```

Em outra janela, na raiz do projeto, execute o Lighthouse local.

```bash
qa/node_modules/.bin/lighthouse http://127.0.0.1:8318 --no-enable-error-reporting --output=html --output-path=qa/results/lighthouse.html
```

## O que foi observado no Maré

Em Chromium 158 em Linux, o verificador Brief2Motion passou nos 28 checks. Foram exercitadas larguras entre 320 e 1920 px. O Lighthouse 13.8.0 marcou 100 em desempenho, acessibilidade, boas práticas e SEO em uma medição móvel local. O axe-core não detectou violações automáticas nos critérios testados em 390 e 1440 px. Indicou para revisão humana o contraste sobre a arte e a equivalência dos rótulos das setas.

Os números variam com equipamento e carga. Não são certificação de acessibilidade nem promessa de desempenho em produção. O amostrador mede a cadência do navegador. A atualização da paisagem é limitada pelo aplicativo para poupar CPU.

## Checklist manual

- Navegue com Tab, abra Sobre, pressione Escape e confirme o retorno do foco.
- Acione Ouvir e ajuste o volume. Confirme que nada toca antes do primeiro gesto.
- Alterne entre as três paisagens e pause o movimento. Ative também o movimento reduzido no sistema.
- Verifique o contraste do texto nos três fundos, zoom e navegação com leitor de tela.
- Abra a versão autônoma sem rede e confira o console.
