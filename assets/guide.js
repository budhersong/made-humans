// 체험 가이드 — 어린이용 / 어른용 미션
(function () {
  const IMG = 'img/x/';
  const WHERE = { O: '원류', A: 'A 안드로이드·휴머노이드', B: 'B 비인간형 로봇', C: 'C 거대로봇', D: 'D 인공지능', W: '로봇 배틀 드로잉 월', X: '전시 전체' };
  const SETS = {
    kid: {
      title: '어린이 탐험대', stampText: '탐험\n완료!',
      missions: [
        { k: 'O', img: 'talos', type: 'choice', q: '신이 청동으로 만든, 크레타 섬을 지키는 거인의 이름은?', opts: ['탈로스', '골렘', '아톰'], ans: 0, hint: '원류 코너 맨 처음 책을 찾아봐요.', fb: '맞아요! 탈로스는 기원전 3세기 이야기에 나오는 청동 거인이에요. 사람이 상상한 가장 오래된 ‘만든 몸’ 중 하나예요.' },
        { k: 'O', img: 'golem', type: 'choice', q: '이마에 글자를 쓰면 깨어나는 골렘은 무엇으로 만들었을까요?', opts: ['흙', '쇠', '나무'], ans: 0, hint: '골렘 책 표지를 잘 보세요.', fb: '정답! 골렘은 흙으로 빚은 인형이에요. 명령을 받으면 움직였대요.' },
        { k: 'A', img: 'rur', type: 'choice', q: '‘로봇’이라는 말이 세상에 처음 나온 작품은 무엇일까요?', opts: ['R.U.R. (1920)', '건담 (1979)', '도라에몽 (1969)'], ans: 0, hint: 'A 섹션에서 1920년을 찾아봐요.', fb: '딩동댕! 체코 작가 카렐 차페크의 연극 〈R.U.R.〉에서 ‘로봇’이라는 말이 처음 쓰였어요.' },
        { k: 'A', img: 'atom', type: 'choice', q: '아톰의 힘은 얼마나 셀까요?', opts: ['10만 마력', '100 마력', '1억 마력'], ans: 0, hint: '아톰 카드의 설명을 읽어 봐요.', fb: '맞아요! 아톰은 10만 마력의 힘과 사람의 마음을 가진 소년 로봇이에요.' },
        { k: 'B', img: 'walle', type: 'choice', q: '700년 동안 혼자서 지구를 청소한 로봇은 누구일까요?', opts: ['WALL-E', 'R2-D2', 'BB-8'], ans: 0, hint: 'B 섹션의 노란 상자 로봇!', fb: '정답! WALL-E는 사람 모양이 아니지만 마음을 가진 로봇이에요.' },
        { k: 'B', img: 'r2d2', type: 'choice', q: 'R2-D2는 말 대신 무엇으로 마음을 전할까요?', opts: ['삐빅 소리와 몸짓', '노래', '글씨'], ans: 0, hint: '레고 R2-D2를 찾아봐요.', fb: '맞아요! 얼굴이 없어도 소리와 몸짓으로 기쁨과 슬픔을 전해요.' },
        { k: 'C', img: 'kangtau', type: 'choice', q: '이정문 화백의 우리 로봇 ‘철인 캉타우’는 무엇으로 힘을 얻을까요?', opts: ['하늘의 번개', '석유', '건전지'], ans: 0, hint: 'C 섹션의 캉타우 원화를 찾아봐요.', fb: '정답! 캉타우는 깨끗한 에너지인 번개를 모아 싸워요. 무기는 조선의 철퇴랍니다.' },
        { k: 'D', img: 'hal', type: 'choice', q: 'HAL 9000은 몸이 없어요. 대신 무엇으로 우리를 바라볼까요?', opts: ['빨간 눈(렌즈) 하나', '두 개의 파란 눈', '커다란 입'], ans: 0, hint: 'D 섹션의 HAL 9000 피규어를 보세요.', fb: '맞아요! HAL 9000은 빨간 렌즈 하나로 말하는 인공지능이에요. 직접 질문도 해 보세요!' },
        { k: 'W', img: null, type: 'check', q: '‘나만의 로봇 배틀’에서 내 로봇을 그려 출동시켜 봐요!', check: '내 로봇이 화면에 나왔어요!', label: '내 로봇 이름', hint: '아레나 화면 왼쪽 아래 QR을 찍으면 그리기 화면이 열려요.', fb: '멋져요! 이제 나도 ‘만들어진 존재’를 만든 사람이에요.' },
        { k: 'X', img: null, type: 'text', q: '전시에서 가장 친구 하고 싶은 로봇은 누구인가요? 왜 그런지도 적어 봐요.', ph: '예) R2-D2. 말은 못 해도 용감해서!', hint: '정답은 없어요. 마음에 드는 로봇을 골라요.', fb: '좋은 생각이에요! 친구가 되고 싶다는 건, 로봇에게도 마음이 있다고 느꼈다는 뜻일지 몰라요.' },
      ],
    },
    adult: {
      title: '만들어진 인간 탐구 노트', stampText: '탐구\n완료',
      missions: [
        { k: 'O', img: 'automata', type: 'choice', q: '다섯 원형 가운데 ‘장인이 실제로 만든 몸’에 해당하는 것은?', opts: ['오토마톤', '호문쿨루스', '골렘'], ans: 0, hint: '원류 관람 포인트: 다섯 원형은 두 갈래입니다.', fb: '정답입니다. 탈로스·골렘·호문쿨루스가 신·주술·연금술의 ‘상상의 몸’이라면, 오토마톤·카라쿠리는 태엽과 톱니로 실제 만든 ‘기술의 몸’입니다. 계통도의 네 줄기는 이 두 갈래에서 뻗어 나옵니다.' },
        { k: 'A', img: 'maria', type: 'choice', q: 'C-3PO의 초기 디자인은 어떤 작품의 기계인간에서 출발했을까요?', opts: ['〈메트로폴리스〉의 마리아 (1927)', '〈아톰〉 (1952)', '〈R.U.R.〉 (1920)'], ans: 0, hint: 'A 섹션에서 마리아와 C-3PO를 나란히 보세요.', fb: '맞습니다. 프리츠 랑 〈메트로폴리스〉(1927)의 마리아는 이후 SF 안드로이드 디자인의 원형이 되었습니다.' },
        { k: 'A', img: 'c3po', type: 'text', q: '전자의수와 의복형 웨어러블 로봇은 ‘사람을 닮은 기계’에서 ‘사람의 몸이 되는 기계’로의 변화를 보여 줍니다. 몸의 어디까지가 기계여도 그 사람은 여전히 ‘그 사람’일까요?', ph: '나의 생각을 짧게 적어 보세요.', hint: 'A 섹션의 ‘오늘의 기술’ 전시를 보고 답해 보세요.', fb: '이번 전시는 사이보그·개조 인간을 ‘사람’으로 보고, 처음부터 만들어진 존재만 다뤘습니다. 여러분이 그은 경계선은 어디였나요?' },
        { k: 'B', img: 'tars', type: 'choice', q: '〈인터스텔라〉의 TARS는 자신의 성격을 어떻게 조절할까요?', opts: ['정직도·유머를 숫자로 설정', '얼굴 표정을 바꿔서', '목소리를 바꿔서'], ans: 0, hint: 'B 섹션의 TARS 카드를 보세요.', fb: '맞습니다. 사람 모양도 표정도 없는 직육면체 로봇이지만, 관객은 숫자로 조절되는 ‘성격’에서 인격을 느낍니다.' },
        { k: 'C', img: 'tetsujin', type: 'choice', q: '거대로봇의 조종 방식 변화를 순서대로 고르면?', opts: ['리모컨 → 탑승 → 태권도 동작 따라 하기', '탑승 → 리모컨 → 음성 명령', '자율 판단 → 리모컨 → 탑승'], ans: 0, hint: 'C 섹션: 철인 28호(1956) · 마징가 Z(1972) · 태권V(1976)', fb: '정답입니다. 철인 28호의 리모컨, 마징가 Z의 조종석, 태권V의 동작 연동으로 이어지며 ‘힘을 쥔 사람의 책임’이 점점 가까워집니다.' },
        { k: 'C', img: 'kangtau', type: 'choice', q: '1976년 같은 해에 탄생한 두 한국 거대로봇은?', opts: ['로보트 태권V와 철인 캉타우', '마징가 Z와 건담', '로보트 킹과 에반게리온'], ans: 0, hint: 'C 섹션 관람 포인트를 읽어 보세요.', fb: '맞습니다. 이정문 화백은 일본 로봇을 닮지 않은 “순수하게 독창적인” 로봇으로 캉타우를 그렸습니다. 원화 2점을 직접 보실 수 있습니다.' },
        { k: 'D', img: 'hal', type: 'choice', q: '‘인공지능’이라는 말이 처음 제안된 해는?', opts: ['1955년', '1968년', '2022년'], ans: 0, hint: 'D 섹션 ‘함께 보기’ 연표', fb: '정답입니다. 1955년 제안, 1956년 다트머스 회의 이후 1966년 ELIZA, 2022년 ChatGPT로 이어집니다. HAL 9000(1968)은 그 사이에 나온 상상입니다.' },
        { k: 'X', img: 'statue', type: 'text', q: '전시를 다 보고 난 지금, “사람이 만든 존재는 사람이 될 수 있을까?”에 대한 나의 답은?', ph: '될 수 있다 / 없다, 그리고 그 이유', hint: '계통도 앞에서 다섯 섹션의 질문을 다시 떠올려 보세요.', fb: '정답은 없습니다. 여러분의 답을 #만들어진인간 #갤러리쿠아 와 함께 나눠 주세요.' },
      ],
    },
  };

  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem('mh_' + k) || 'null'); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem('mh_' + k, JSON.stringify(v)); } catch (e) {} },
  };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  function render(mode) {
    const S = SETS[mode], el = document.getElementById(mode);
    const st = store.get(mode) || { name: '', done: {}, text: {} };
    const save = () => store.set(mode, st);
    el.innerHTML = `
      <div class="prog"><div class="t"><span>${esc(S.title)}</span><span class="cnt"></span></div><div class="bar"><i></i></div></div>
      <div class="who no-print"><label>탐험가 이름 <input class="nm" maxlength="20" placeholder="이름 또는 별명" value="${esc(st.name)}"></label>
        <button class="sbtn" data-act="reset" style="--c:var(--sub)">처음부터 다시</button></div>
      <div class="list"></div>
      <div class="cert"><div class="stamp">${esc(S.stampText).replace('\n', '<br>')}</div><h3>${esc(S.title)}</h3><div class="nm2"></div>
        <p>SF 특별기획전 EP.2 「만들어진 인간」 · 갤러리 쿠아(QUA)</p><ul class="summary"></ul>
        <div class="row no-print" style="justify-content:center;margin-top:18px"><button class="sbtn fill" data-act="print" style="--c:var(--ink)">인쇄 / PDF 저장</button><a class="sbtn" href="index.html" style="--c:var(--ink);text-decoration:none">전시 소개로 돌아가기</a></div></div>`;
    const list = el.querySelector('.list');
    S.missions.forEach((m, i) => {
      const c = m.k === 'W' ? 'var(--gold)' : m.k === 'X' ? 'var(--ink)' : `var(--${m.k})`;
      const t = m.k === 'W' || m.k === 'X' ? 'var(--paper2)' : `var(--t${m.k})`;
      const card = document.createElement('div');
      card.className = 'mission'; card.style.cssText = `--c:${c};--t:${t}`;
      let body = '';
      if (m.type === 'choice') { const L = m.opts.length, ord = m.opts.map((_, j) => (j + i) % L); body = `<div class="opts">${ord.map(j => `<button data-j="${j}">${esc(m.opts[j])}</button>`).join('')}</div>`; }
      if (m.type === 'text') body = `<textarea placeholder="${esc(m.ph)}">${esc(st.text[i] || '')}</textarea><div class="row"><button class="sbtn fill" data-act="savetext">적었어요</button></div>`;
      if (m.type === 'check') body = `<textarea placeholder="${esc(m.label)}" style="min-height:48px">${esc(st.text[i] || '')}</textarea><div class="row"><button class="sbtn fill" data-act="savetext">${esc(m.check)}</button></div>`;
      card.innerHTML = `<div class="m-head">${m.img ? `<img src="${IMG}${m.img}.jpg" alt="">` : `<div style="font-size:54px;line-height:84px;width:84px;text-align:center">${m.k === 'W' ? '🤖' : '💭'}</div>`}
        <div><div class="m-no">미션 ${i + 1}<span class="m-where">📍 ${WHERE[m.k]}</span></div><div class="m-q">${esc(m.q)}</div></div></div>
        ${body}<div class="row no-print"><button class="sbtn" data-act="hint">힌트 보기</button></div>
        <div class="hint">💡 ${esc(m.hint)}</div><div class="fb">${esc(m.fb)}</div>`;
      const fb = card.querySelector('.fb');
      const markDone = () => { st.done[i] = true; card.classList.add('done'); fb.classList.add('on'); save(); update(); };
      if (st.done[i]) { card.classList.add('done'); fb.classList.add('on'); if (m.type === 'choice') card.querySelector(`.opts button[data-j="${m.ans}"]`).classList.add('right'); }
      card.addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b) return;
        if (b.dataset.act === 'hint') { card.querySelector('.hint').classList.toggle('on'); return; }
        if (b.dataset.act === 'savetext') { const v = card.querySelector('textarea').value.trim(); if (!v && m.type === 'text') { card.querySelector('textarea').focus(); return; } st.text[i] = v; markDone(); return; }
        if (b.dataset.j !== undefined) {
          const j = +b.dataset.j;
          if (j === m.ans) { card.querySelectorAll('.opts button').forEach(x => x.classList.remove('wrong')); b.classList.add('right'); markDone(); }
          else { b.classList.add('wrong'); fb.classList.remove('on'); }
        }
      });
      list.appendChild(card);
    });
    const nm = el.querySelector('.nm');
    nm.addEventListener('input', () => { st.name = nm.value; save(); update(); });
    const rb = el.querySelector('[data-act=reset]'); rb.addEventListener('click', () => { if (rb.dataset.sure) { store.set(mode, null); render(mode); } else { rb.dataset.sure = 1; rb.textContent = '정말 지울까요? 한 번 더 누르기'; setTimeout(() => { delete rb.dataset.sure; rb.textContent = '처음부터 다시'; }, 4000); } });
    el.querySelector('[data-act=print]').addEventListener('click', () => window.print());
    function update() {
      const n = Object.keys(st.done).length, tot = S.missions.length;
      el.querySelector('.cnt').textContent = `${n} / ${tot}`;
      el.querySelector('.bar i').style.width = (n / tot * 100) + '%';
      const cert = el.querySelector('.cert');
      cert.classList.toggle('on', n === tot);
      el.querySelector('.nm2').innerHTML = `<div class="nm">${esc(st.name || '이름 없는 탐험가')}</div>`;
      el.querySelector('.summary').innerHTML = S.missions.map((m, i) => st.text[i] ? `<li><b>미션 ${i + 1}</b> ${esc(st.text[i])}</li>` : '').join('');
      if (n === tot && !cert.dataset.shown) { cert.dataset.shown = 1; setTimeout(() => cert.scrollIntoView({ behavior: 'smooth', block: 'center' }), 250); }
    }
    update();
  }

  const btns = document.querySelectorAll('.modes button');
  function pick(mode) {
    btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === mode));
    document.querySelectorAll('.panel').forEach(p => p.classList.toggle('on', p.id === mode));
    if (!document.getElementById(mode).innerHTML) render(mode);
    try { history.replaceState(null, '', '?mode=' + mode); } catch (e) {}
  }
  btns.forEach(b => b.addEventListener('click', () => { pick(b.dataset.mode); document.getElementById(b.dataset.mode).scrollIntoView({ behavior: 'smooth' }); }));
  const m = new URLSearchParams(location.search).get('mode');
  if (m === 'kid' || m === 'adult') pick(m);
})();
