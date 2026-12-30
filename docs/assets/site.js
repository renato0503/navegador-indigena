(function () {
  'use strict';

  var REPO = 'renato0503/navegador-indigena';
  var isPc3d = document.documentElement.classList.contains('pc-3d');
  var lang = 'pt';

  // --- 1. VERBETES REAIS ATESTADOS DO CORBO v0.11.0 ---
  var WORDS = {
    bataru: {
      word: 'bataru',
      ipa: '/bataɾu/',
      pos: 'LEX',
      id: 'CorBo #639',
      def: {
        pt: 'palavra, fala, linguagem, idioma, verbo',
        en: 'word, speech, language, idiom, verb (PT: palavra, fala, linguagem)'
      },
      exBor: 'Ica, icare makore, icare batarure.',
      exPt: {
        pt: 'Então ele já fala, conversa.',
        en: 'Then the child already speaks, talks. (PT: Então ele já fala, conversa.)'
      },
      src: 'Boe Ero · escolar · BOR-CORBO-BOE-01-007'
    },
    boe: {
      word: 'boe',
      ipa: '/boe/',
      pos: 'S',
      id: 'CorBo #844',
      def: {
        pt: 'coisa, bororo, gente, tempo, paisagem',
        en: 'thing, Bororo people, person, weather, landscape (PT: coisa, bororo, gente)'
      },
      exBor: 'Boe moture cedododai.',
      exPt: {
        pt: 'A paisagem estava bonita na nossa frente.',
        en: 'The landscape was beautiful ahead of us. (PT: A paisagem estava bonita na nossa frente.)'
      },
      src: 'Coqueiro · documental · BOR-CORBO-COQ-S02-p010'
    },
    bororo: {
      word: 'bororo',
      ipa: '/boɾoɾo/',
      pos: 'S',
      id: 'CorBo #1077',
      def: {
        pt: 'pátio (centro circular da aldeia)',
        en: 'courtyard (central circular village plaza · PT: pátio)'
      },
      exBor: 'Icare merure, merugodure, batarugodure.',
      exPt: {
        pt: 'Quando ainda é criança vai crescendo, anda e começa a falar bem.',
        en: 'While still a child, they grow, walk, and begin to speak well.'
      },
      src: 'Boe Ero · escolar · BOR-CORBO-BOE-01-005'
    },
    pobo: {
      word: 'pobo',
      ipa: '/pobo/',
      pos: 'LEX',
      id: 'CorBo #4175',
      def: {
        pt: 'água, rio',
        en: 'water, river (PT: água, rio)'
      },
      exBor: 'Koiare ure iwadaru maku inai.',
      exPt: {
        pt: 'Foi ele quem me deu a palavra.',
        en: 'It was he who gave me the word. (PT: Foi ele quem me deu a palavra.)'
      },
      src: 'Coqueiro · documental · BOR-CORBO-COQ-S01-p001'
    }
  };

  var activeWord = 'bataru';
  function renderWord(key) {
    var w = WORDS[key];
    if (!w) return;
    activeWord = key;
    document.getElementById('demoUrl').textContent = 'bor://dicionario/' + w.word;
    document.getElementById('vWord').textContent = w.word;
    document.getElementById('vIpa').textContent = w.ipa;
    document.getElementById('vPos').textContent = w.pos;
    document.getElementById('vId').textContent = w.id;
    document.getElementById('vDef').textContent = w.def[lang];
    document.getElementById('vExBor').textContent = w.exBor;
    document.getElementById('vExPt').textContent = w.exPt[lang];
    document.getElementById('vExSrc').textContent = w.src;
    document.querySelectorAll('.palavra-tab').forEach(function (btn) {
      var on = btn.getAttribute('data-word') === key;
      btn.classList.toggle('ativo', on);
      btn.setAttribute('aria-selected', on ? 'true' : 'false');
    });
  }

  document.querySelectorAll('.palavra-tab').forEach(function (btn) {
    btn.addEventListener('click', function () {
      renderWord(btn.getAttribute('data-word'));
    });
  });

  // --- 2. INTERNACIONALIZAÇÃO PT / EN (SEM SOBRESCREVER TAMANHOS DINÂMICOS) ---
  var I18N = {
    pt: {
      skip: 'Ir direto para o download',
      nav_corpus: 'Acervo',
      nav_inside: 'Por dentro',
      nav_nipack: 'Pendrive .nipack',
      nav_download: 'Baixar',
      hero_title: 'A língua indígena no centro da tela. <em>Sem internet.</em>',
      hero_lead: 'Navegador desktop gratuito para escolas, aldeias e pesquisa no Brasil. Dicionário, morfologia, corretor ortográfico e caderno A4 rodando direto no computador — em 1,77&nbsp;ms.',
      cta_win: 'Baixar para Windows',
      cta_other: 'Portátil ZIP &amp; .nipack',
      hero_note: 'Windows 10/11 (64 bits) · Instala sem senha de administrador · Nunca inventa palavras',
      m1_t: 'verbetes Bororo embarcados no aplicativo.',
      m1_d: 'Transcrição fonética IPA, classe gramatical, morfologia e busca bidirecional Português ↔ Bororo e Inglês ↔ Bororo.',
      m2_tag: 'CORPUS PARALELO · ESCOLAR PRIMEIRO',
      m2_t: 'frases reais para aprender em contexto.',
      m2_d: 'Textos escolares e documentais aparecem sempre antes de qualquer outro domínio, com referência de coleção.',
      m3_t: 'formas no corretor ortográfico offline.',
      m3_d: 'Servido localmente sem acesso à rede, acompanhado de teclado virtual e teclado aberto Keyman (MIT) para o alfabeto Bororo.',
      m4_tag: 'BENCHMARK REAL · SEM NUVEM',
      m4_t: 'para buscar qualquer palavra sem Wi-Fi.',
      m4_d: 'Consome ~81&nbsp;MB de memória em uso normal e mantém política CSP estrita: nenhuma consulta do aluno sai do computador.',
      inside_eyebrow: 'GOVERNANÇA LINGUÍSTICA · CLPI / FPIC',
      inside_title: 'Nunca inventa <em>língua indígena.</em>',
      inside_p1: 'Tradução automática costuma fabricar palavras que não existem em línguas indígenas. No Navegador Indígena, cada forma sugerida vem de um verbete atestado do <strong>CorBo</strong> com número de registro, fonética IPA e frases reais.',
      rule_1: '<strong>Interface honesta:</strong> rótulos em Bororo e Terena só entram depois de revisados por falantes.',
      rule_2: '<strong>Obra restrita bloqueada:</strong> materiais sem licença para índice derivado ficam fora na raiz.',
      rule_3: '<strong>Voz sempre rotulada:</strong> gravação humana tem prioridade; voz sintética aparece marcada como experimental.',
      attested_badge: 'Atestado · CorBo',
      ex_label: 'Exemplo escolar / documental',
      usb_eyebrow: 'FEITO PARA ESCOLAS SEM SINAL',
      usb_title: 'Cabe num pendrive. <em>Atualiza sem Wi-Fi.</em>',
      usb_1_t: 'Pacote .nipack (2,7 MB)',
      usb_1_d: 'Dicionário, frases paralelas, trilhas e corretor empacotados num único arquivo. O navegador confere o hash SHA-256 e instala sem internet.',
      usb_2_t: 'Instalação sem administrador',
      usb_2_d: 'O instalador Windows (118,5 MB) instala na pasta do usuário, sem pedir permissão de TI. Há também versão portátil ZIP para rodar direto do pendrive.',
      usb_3_t: 'Oficina escolar em PDF A4 + Teclado Keyman',
      usb_3_d: '2.107 frases anotadas em trilhas por faixa etária, caderno local que imprime em folha A4 e teclado aberto Keyman (MIT) para Windows, Linux, macOS e celular.',
      dl_title: 'Baixe e teste agora.',
      dl_sub: 'Gratuito, código aberto (MIT) e sem rastreamento. Escolha o formato ideal para o seu computador ou escola.',
      dl_exe_t: 'Instalador Windows 10/11 (64 bits)',
      dl_rec: 'Recomendado',
      dl_exe_d: 'Instalação por usuário (sem senha de administrador), atalho no menu Iniciar e atualização opcional.',
      dl_btn: 'Baixar .exe',
      dl_zip_t: 'Versão portátil Windows (.zip)',
      dl_zip_d: 'Extraia em qualquer pasta ou pendrive e abra sem instalar nada no sistema.',
      dl_btn_zip: 'Baixar .zip',
      dl_linux_t: 'Linux (.AppImage e .deb)',
      dl_linux_d: 'AppImage portátil ou pacote .deb para computadores x64.',
      dl_btn_appimage: 'AppImage',
      dl_btn_deb: '.deb',
      dl_mac_t: 'macOS (.dmg)',
      dl_mac_d: 'Intel (x64) e Apple Silicon (arm64).',
      dl_btn_mac_intel: 'Intel',
      dl_btn_mac_arm: 'Apple Silicon',
      dl_pack_t: 'Pacote offline Bororo (bor.nipack)',
      dl_pack_d: 'Para atualizar escolas sem internet: leve no pendrive e importe em Configurações → Pacotes.',
      dl_btn_pack: 'Baixar .nipack',
      dl_sha_t: 'Somas SHA-256 &amp; todas as versões',
      dl_sha_d: 'Verifique a integridade dos arquivos baixados ou acompanhe todas as releases.',
      dl_all: 'Todas as releases →',
      step_1: '<strong>Baixe o instalador</strong> (<code>.exe</code>) ou o pacote portátil (<code>.zip</code>) acima.',
      step_2: '<strong>Aviso do Windows SmartScreen:</strong> como ainda é um projeto aberto sem certificado comercial, clique em <em>Mais informações → Executar assim mesmo</em>.',
      step_3: '<strong>Use offline na hora:</strong> o pacote Bororo já vem embutido. Para testar com voz opcional, confira o guia no repositório.',
      footer_cred: 'Código aberto sob licença MIT. Dados Bororo do CorBo v0.11.0 (Fabrício Ferraz Gerardi · CC BY 4.0 · DOI 10.5281/zenodo.12110451). Base preparada para Terena (ter) e voz experimental para 5 línguas.'
    },
    en: {
      skip: 'Skip to download',
      nav_corpus: 'Corpus',
      nav_inside: 'Inside',
      nav_nipack: '.nipack USB',
      nav_download: 'Download',
      hero_title: 'Indigenous language at the center of the screen. <em>Offline.</em>',
      hero_lead: 'Free, open-source desktop browser for Brazilian Indigenous schools, villages, and researchers. Dictionary, morphology, spellchecker, and A4 notebook running locally in 1.77&nbsp;ms.',
      cta_win: 'Download for Windows',
      cta_other: 'Portable ZIP &amp; .nipack',
      hero_note: 'Windows 10/11 (64-bit) · No admin password needed · Never fabricates words',
      m1_t: 'Bororo dictionary entries built into the app.',
      m1_d: 'IPA phonetics, grammatical class, morphology, and bidirectional Portuguese ↔ Bororo and English ↔ Bororo lookup.',
      m2_tag: 'PARALLEL CORPUS · SCHOOL FIRST',
      m2_t: 'real sentences to learn in context.',
      m2_d: 'School and documentary texts always appear before any other domain, with collection references.',
      m3_t: 'word forms in the offline spellchecker.',
      m3_d: 'Served locally on 127.0.0.1 with zero network calls, paired with a virtual keyboard and open MIT Keyman keyboard.',
      m4_tag: 'REAL BENCHMARK · ZERO CLOUD',
      m4_t: 'average lookup with no Wi-Fi.',
      m4_d: 'Uses ~81&nbsp;MB heap in normal use under a strict CSP: no student query ever leaves the computer.',
      inside_eyebrow: 'LANGUAGE GOVERNANCE · FPIC / CARE',
      inside_title: 'Never fabricates <em>Indigenous language.</em>',
      inside_p1: 'Machine translation often invents words that do not exist. In Navegador Indígena, every suggested form comes from an attested <strong>CorBo</strong> entry with entry ID, IPA phonetics, and real sentences.',
      rule_1: '<strong>Honest UI:</strong> Bororo and Terena interface labels only enter after speaker review.',
      rule_2: '<strong>Restricted works blocked:</strong> materials without derivative-index license are excluded at the root.',
      rule_3: '<strong>Voice always labeled:</strong> human recordings come first; synthetic voice is explicitly marked experimental.',
      attested_badge: 'Attested · CorBo',
      ex_label: 'School / documentary example',
      usb_eyebrow: 'BUILT FOR OFFLINE SCHOOLS',
      usb_title: 'Fits on a USB stick. <em>Updates without Wi-Fi.</em>',
      usb_1_t: '.nipack bundle (2.7 MB)',
      usb_1_d: 'Dictionary, parallel sentences, learning tracks, and spellchecker in one file. The browser verifies SHA-256 and installs offline.',
      usb_2_t: 'No admin rights required',
      usb_2_d: 'The Windows installer (118.5 MB) installs per-user on locked school lab PCs. A portable ZIP runs straight from a USB drive.',
      usb_3_t: 'A4 school PDF workshop + Keyman keyboard',
      usb_3_d: '2,107 annotated sentences in age-graded tracks, printable A4 notebook export, and open MIT Keyman keyboard for Bororo.',
      dl_title: 'Download and test now.',
      dl_sub: 'Free, open-source (MIT), zero telemetry. Pick the package that fits your computer or school.',
      dl_exe_t: 'Windows 10/11 Installer (64-bit)',
      dl_rec: 'Recommended',
      dl_exe_d: 'Per-user install (no administrator password), Start menu shortcut, and optional updates.',
      dl_btn: 'Download .exe',
      dl_zip_t: 'Windows Portable (.zip)',
      dl_zip_d: 'Extract to any folder or USB drive and run without installing anything.',
      dl_btn_zip: 'Download .zip',
      dl_linux_t: 'Linux (.AppImage and .deb)',
      dl_linux_d: 'Portable AppImage or .deb package for x64 computers.',
      dl_btn_appimage: 'AppImage',
      dl_btn_deb: '.deb',
      dl_mac_t: 'macOS (.dmg)',
      dl_mac_d: 'Intel (x64) and Apple Silicon (arm64).',
      dl_btn_mac_intel: 'Intel',
      dl_btn_mac_arm: 'Apple Silicon',
      dl_pack_t: 'Bororo offline pack (bor.nipack)',
      dl_pack_d: 'For updating offline schools: carry on a USB stick and import in Settings → Packs.',
      dl_btn_pack: 'Download .nipack',
      dl_sha_t: 'SHA-256 checksums &amp; all releases',
      dl_sha_d: 'Verify file integrity or browse all releases on GitHub.',
      dl_all: 'All releases →',
      step_1: '<strong>Download the installer</strong> (<code>.exe</code>) or portable package (<code>.zip</code>) above.',
      step_2: '<strong>Windows SmartScreen note:</strong> as an unsigned open-source build, click <em>More info → Run anyway</em>.',
      step_3: '<strong>Use offline right away:</strong> the Bororo pack is already bundled. See the repository guide for optional voice.',
      footer_cred: 'Open source under the MIT license. Bororo data from CorBo v0.11.0 (Fabrício Ferraz Gerardi · CC BY 4.0 · DOI 10.5281/zenodo.12110451). Groundwork ready for Terena (ter) and experimental voice for 5 languages.'
    }
  };

  function applyLang(next) {
    lang = next;
    document.documentElement.lang = next === 'en' ? 'en' : 'pt-BR';
    var dict = I18N[next];
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      if (dict[k]) el.innerHTML = dict[k];
    });
    var btn = document.getElementById('langToggle');
    if (btn) btn.textContent = next === 'en' ? 'PT' : 'EN';
    renderWord(activeWord);
  }

  var langBtn = document.getElementById('langToggle');
  if (langBtn) {
    langBtn.addEventListener('click', function () {
      applyLang(lang === 'pt' ? 'en' : 'pt');
    });
  }

  // --- 3. HIDRATAÇÃO DINÂMICA DA RELEASE DO GITHUB (FALLBACK ESTÁTICO v0.2.0 JÁ NO HTML) ---
  function fmtSize(bytes) {
    var mb = bytes / (1024 * 1024);
    return mb.toFixed(1).replace('.', ',') + ' MB';
  }
  fetch('https://api.github.com/repos/' + REPO + '/releases/latest')
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (rel) {
      if (!rel || !rel.assets) return;
      if (rel.tag_name) {
        document.querySelectorAll('.js-version').forEach(function (el) {
          el.textContent = rel.tag_name;
        });
      }
      rel.assets.forEach(function (a) {
        if (/\.exe$/i.test(a.name)) {
          document.querySelectorAll('.js-exe-link').forEach(function (el) { el.href = a.browser_download_url; });
          document.querySelectorAll('.js-exe-size').forEach(function (el) { el.textContent = fmtSize(a.size); });
        } else if (/\.zip$/i.test(a.name)) {
          document.querySelectorAll('.js-zip-link').forEach(function (el) { el.href = a.browser_download_url; });
          document.querySelectorAll('.js-zip-size').forEach(function (el) { el.textContent = fmtSize(a.size); });
        } else if (/\.nipack$/i.test(a.name)) {
          document.querySelectorAll('.js-nipack-link').forEach(function (el) { el.href = a.browser_download_url; });
          document.querySelectorAll('.js-nipack-size').forEach(function (el) { el.textContent = fmtSize(a.size); });
        } else if (/SHA256SUMS/i.test(a.name)) {
          document.querySelectorAll('.js-sha-link').forEach(function (el) { el.href = a.browser_download_url; });
        }
      });
    })
    .catch(function () { /* fallback estático já funciona */ });

  // --- 4. COREOGRAFIA 3D NO SCROLL (EXCLUSIVA PARA PC — MOBILE NÃO BAIXA SEQUÊNCIAS!) ---
  if (!isPc3d) return;

  function clamp(v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; }
  function smoothstep(e0, e1, x) {
    var t = clamp((x - e0) / (e1 - e0), 0, 1);
    return t * t * (3 - 2 * t);
  }
  function loadSeq(prefix, count) {
    var imgs = new Array(count);
    for (var i = 0; i < count; i++) {
      var im = new Image();
      im.decoding = 'async';
      im.src = prefix + String(i).padStart(2, '0') + '.webp';
      imgs[i] = im;
    }
    return imgs;
  }

  var bussolaImgs = loadSeq('assets/img/bussola/bussola_', 24);
  var pendriveImgs = loadSeq('assets/img/pendrive/pendrive_', 18);

  var bTrilho = document.querySelector('.trilho-bussola');
  var bCanvas = document.getElementById('bussolaCanvas');
  var bCtx = bCanvas ? bCanvas.getContext('2d') : null;
  var bHero = document.querySelector('.camada-hero');
  var bMarcos = Array.prototype.slice.call(document.querySelectorAll('.marco'));
  var bBarra = document.getElementById('bussolaBarra');
  var bLabel = document.querySelector('.progresso-label');

  var pTrilho = document.querySelector('.trilho-pendrive');
  var pCanvas = document.getElementById('pendriveCanvas');
  var pCtx = pCanvas ? pCanvas.getContext('2d') : null;
  var pFatos = Array.prototype.slice.call(document.querySelectorAll('.fato-item'));

  var lastBFrame = -1;
  var lastPFrame = -1;

  function drawFrame(ctx, canvas, imgs, idx, lastIdx) {
    if (!ctx || idx === lastIdx) return lastIdx;
    var im = imgs[idx];
    if (im && im.complete && im.naturalWidth > 0) {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(im, 0, 0, canvas.width, canvas.height);
      return idx;
    }
    return lastIdx;
  }

  // Desenha o primeiro quadro assim que carregar
  bussolaImgs[0].addEventListener('load', function () {
    lastBFrame = drawFrame(bCtx, bCanvas, bussolaImgs, 0, -1);
  });
  pendriveImgs[10].addEventListener('load', function () {
    lastPFrame = drawFrame(pCtx, pCanvas, pendriveImgs, 10, -1);
  });

  var sy = window.scrollY;
  var prevTime = performance.now();

  function tick(now) {
    var dt = Math.min(now - prevTime, 50);
    prevTime = now;
    sy += (window.scrollY - sy) * (1 - Math.exp(-dt / 110));

    // --- CENA 1 + 2: BÚSSOLA-ALDEIA 3D ---
    if (bTrilho && bCanvas) {
      var bTop = bTrilho.offsetTop;
      var bSpan = Math.max(1, bTrilho.offsetHeight - window.innerHeight);
      var bp = clamp((sy - bTop) / bSpan, 0, 1);

      var bIdx = Math.round(bp * 23);
      lastBFrame = drawFrame(bCtx, bCanvas, bussolaImgs, bIdx, lastBFrame);

      // Leve respiração de escala e flutuação
      var scale = 1.0 + 0.06 * Math.sin(bp * Math.PI);
      bCanvas.style.transform = 'scale(' + scale.toFixed(4) + ')';

      // Fases de texto sem sobreposição: Hero (0..0.19), Marcos 1..4 (0.21..1.00)
      var heroOut = 1 - smoothstep(0.11, 0.19, bp);
      if (bHero) {
        bHero.style.opacity = heroOut.toFixed(3);
        bHero.style.transform = 'translateY(' + (-22 * (1 - heroOut)).toFixed(1) + 'px)';
        bHero.style.pointerEvents = heroOut > 0.2 ? 'auto' : 'none';
      }

      var ranges = [
        [0.21, 0.26, 0.36, 0.40],
        [0.42, 0.47, 0.57, 0.61],
        [0.63, 0.68, 0.78, 0.82],
        [0.84, 0.89, 1.00, 1.05]
      ];
      var activePhase = 1;
      for (var i = 0; i < bMarcos.length; i++) {
        var r = ranges[i];
        var inn = smoothstep(r[0], r[1], bp);
        var out = i === 3 ? 1 : (1 - smoothstep(r[2], r[3], bp));
        var op = inn * out;
        var ty = (1 - inn) * 26 - (1 - out) * 22;
        bMarcos[i].style.opacity = op.toFixed(3);
        bMarcos[i].style.transform = 'translateY(' + ty.toFixed(1) + 'px)';
        bMarcos[i].style.pointerEvents = op > 0.4 ? 'auto' : 'none';
        if (op > 0.5) activePhase = i + 2;
      }

      if (bBarra) bBarra.style.transform = 'scaleX(' + Math.max(0.08, bp).toFixed(3) + ')';
      if (bLabel) bLabel.textContent = '0' + activePhase + ' / 05';
    }

    // --- CENA 4: PENDRIVE .NIPACK 3D ---
    if (pTrilho && pCanvas) {
      var pTop = pTrilho.offsetTop;
      var pSpan = Math.max(1, pTrilho.offsetHeight - window.innerHeight);
      var pp = clamp((sy - pTop) / pSpan, 0, 1);

      var pIdx = Math.round(pp * 17);
      lastPFrame = drawFrame(pCtx, pCanvas, pendriveImgs, pIdx, lastPFrame);

      var pLift = Math.sin(pp * Math.PI) * -10;
      pCanvas.style.transform = 'translateY(' + pLift.toFixed(1) + 'px)';

      var fIdx = pp < 0.34 ? 0 : pp < 0.68 ? 1 : 2;
      for (var j = 0; j < pFatos.length; j++) {
        pFatos[j].classList.toggle('foco', j === fIdx);
      }
    }

    requestAnimationFrame(tick);
  }

  requestAnimationFrame(tick);
})();
