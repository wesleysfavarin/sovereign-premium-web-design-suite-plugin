# Brief2Motion

Transforme um briefing em sites com animação, WebGL, Three.js, GSAP, Motion, Lenis, histórias de rolagem, transições, microinterações e testes reais de layout, acessibilidade e jornadas.

Autoria de origem — Varun Pratap Bhardwaj. Versão 1.1.0. https://github.com/qualixar/brief2motion/tree/97d08fcc9369102123149c17d6e7c666382da734

Adaptação independente para o catálogo público SOVEREIGN. Inclui manifesto Agent Plugins, compatibilidade Codex e uma entrada de skill com recursos locais. Não implica endosso dos autores. Não ativa hooks nem servidor MCP. Os repositórios de desenvolvimento e seus instaladores não integram o runtime.

## Uso

Adicione esta pasta a um catálogo local conforme https://developers.openai.com/plugins/build/plugins e selecione o plugin no aplicativo compatível. Se a skill estiver instalada no Work, invoque @brief2motion. No Codex, use $brief2motion. Exemplo em português — Transforme um briefing em animações e páginas interativas.

Node 22+, Chromium, playwright-core 1.65.1 e axe-core 4.14.1 para QA. Aponte BRIEF2MOTION_DEPS para a pasta que contém node_modules e BRIEF2MOTION_AXE_CACHE para node_modules/axe-core. Leia NOTICE. Obtenção automática do Playwright desligada.

Leia skills/brief2motion/SKILL.md para os fluxos e caminhos. Os caminhos de scripts são relativos à skill. Use um diretório de projeto limpo. Audite dependências antes de executá-las. Não forneça chaves. A entrega e o uso não incluem serviços comerciais, publicação nem implantação. A autorização para uma mídia não se estende a outras. Respeite as licenças incluídas.
