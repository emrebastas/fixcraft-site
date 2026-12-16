// The parts of the home page a visitor can work: the valve, the hinge screw, the savings jar and the languages.
(() => {
  const between = (from, to) => ((((to - from + 180) % 360) + 360) % 360) - 180;

  /**
   * A part that turns a quarter turn clockwise, 0 to 90, as in the app. `box` carries the state classes,
   * `pivot` is the turning point as a share of the box the grip's angle is measured in.
   */
  function turner({ box, frame, grip, pivot, status, onTurn }) {
    let angle = 0;
    let drag = null;
    const set = (next) => {
      angle = Math.max(0, Math.min(90, next));
      const done = angle >= 90;
      box.style.setProperty('--angle', angle + 'deg');
      onTurn(angle / 90);
      if (angle > 0) box.classList.add('touched');
      grip.setAttribute('aria-valuenow', Math.round(angle));
      grip.setAttribute('aria-valuetext', done ? grip.dataset.end : angle === 0 ? grip.dataset.begin : Math.round(angle) + '°');
      if (done !== box.classList.contains('closed')) {
        box.classList.toggle('closed', done);
        status.textContent = done ? status.dataset.done : status.dataset.start;
      }
    };
    const fingerAngle = (e) => {
      const r = frame.getBoundingClientRect();
      return (Math.atan2(e.clientY - (r.top + r.height * pivot.y), e.clientX - (r.left + r.width * pivot.x)) * 180) / Math.PI;
    };
    grip.addEventListener('pointerdown', (e) => {
      if (e.button !== 0) return;
      grip.setPointerCapture(e.pointerId);
      drag = { finger: fingerAngle(e), raw: angle, x: e.clientX, y: e.clientY, moved: false };
      box.classList.add('dragging', 'touched');
    });
    grip.addEventListener('pointermove', (e) => {
      if (!drag) return;
      if (Math.hypot(e.clientX - drag.x, e.clientY - drag.y) > 5) drag.moved = true;
      const finger = fingerAngle(e);
      drag.raw += between(drag.finger, finger);
      drag.finger = finger;
      if (drag.moved) set(drag.raw);
    });
    const release = (e) => {
      if (!drag) return;
      const tapped = !drag.moved && e.type === 'pointerup';
      drag = null;
      box.classList.remove('dragging');
      if (tapped) set(angle < 45 ? 90 : 0);
      else set(angle <= 12 ? 0 : angle >= 78 ? 90 : angle);
    };
    grip.addEventListener('pointerup', release);
    grip.addEventListener('pointercancel', release);
    grip.addEventListener('keydown', (e) => {
      const step = { ArrowRight: 15, ArrowUp: 15, ArrowLeft: -15, ArrowDown: -15 }[e.key];
      if (step) set(angle + step);
      else if (e.key === 'Home') set(0);
      else if (e.key === 'End') set(90);
      else if (e.key === 'Enter' || e.key === ' ') set(angle < 45 ? 90 : 0);
      else return;
      e.preventDefault();
    });
  }

  const stage = document.querySelector('.stage');
  if (!stage) return;
  turner({
    box: stage, frame: stage, grip: stage.querySelector('.grip'), pivot: { x: 0.5026, y: 0.50436 },
    status: document.querySelector('[data-valve]'),
    onTurn: (done) => {
      const flow = 1 - done;
      stage.style.setProperty('--stream', Math.min(1, flow / 0.12));
      stage.style.setProperty('--thin', 0.28 + flow * 0.72);
      stage.style.setProperty('--splash', flow * flow);
    },
  });

  const bench = document.querySelector('.bench');
  const lens = bench.querySelector('.lens');
  turner({
    box: bench, frame: lens, grip: lens, pivot: { x: 0.5, y: 0.5 }, status: document.querySelector('[data-hinge]'),
    onTurn: (done) => bench.style.setProperty('--sag', (1 - done) * 3.4 + 'deg'),
  });

  // The jar: the app's own pile of notes, [photo, left %, top %, width %, rotation, mirror]
  const PILE = [[5,17.9,73.3,70.3,-11,1],[6,3.9,75.1,69.6,-10,1],[4,49.8,72.8,43.5,-3,1],[4,0.4,71.1,44,-11,-1],[5,25.4,64.4,73.5,-10,1],[5,23.4,61.8,76,-2,1],[2,1,58.3,74.5,-10,1],[2,25.8,58.6,67.3,-7,1],[3,0.1,55.4,71.2,3,1],[6,28.9,59.9,68.6,17,-1],[5,4.8,53.2,71.8,16,-1],[1,24.7,55,72.5,-6,-1],[5,28.6,49.3,71.7,11,-1],[6,0.5,51.2,74,-15,1],[6,31.5,50.6,67.9,-9,-1],[2,0.3,43.7,66.9,10,-1],[3,23.8,39.5,73.5,0,1],[1,2.4,43.4,74.3,-11,-1],[1,32.3,43.3,66.9,10,-1],[3,2.5,34.5,70.5,-5,1],[1,30.5,39.3,70.2,-13,-1],[1,-0.1,36.2,73.5,-1,1],[5,28.3,30.9,71.4,-1,1],[6,3.3,32.4,71.9,-7,1],[2,27.2,25.5,68.6,18,-1],[4,6.8,27.8,44.1,3,1],[4,40.9,25.4,45.7,-8,1],[2,-0.8,20.1,66.9,-16,-1],[6,27.1,23.1,72.9,10,-1],[4,-0.5,19.4,46.5,8,-1],[6,28.1,19.8,71.8,-15,1],[2,3.2,12.7,67.5,-14,1]];
  const well = document.querySelector('.well');
  const total = document.querySelector('[data-total]');
  const picks = [...document.querySelectorAll('.picks input')];
  const goal = picks.reduce((sum, p) => sum + Number(p.value), 0);
  const money = (usd) => total.dataset.rate ? '₺' + String(usd * Number(total.dataset.rate)).replace(/\B(?=(\d{3})+$)/g, '.') : '$' + usd;
  const fill = () => {
    const usd = picks.reduce((sum, p) => sum + (p.checked ? Number(p.value) : 0), 0);
    const count = usd ? Math.max(1, Math.round((usd / goal) ** 0.6 * PILE.length)) : 0;
    total.textContent = money(usd);
    while (well.children.length > count) well.lastChild.remove();
    for (let i = well.children.length, n = 0; i < count; i++, n++) {
      const [photo, left, top, width, turn, mirror] = PILE[i];
      const note = new Image();
      note.src = '/img/bill-' + photo + '.webp';
      note.alt = '';
      note.style.cssText = `left:${left}%;top:${top}%;width:${width}%;--turn:${turn}deg;--mirror:${mirror};animation-delay:${n * 70}ms`;
      well.append(note);
    }
  };
  picks.forEach((p) => p.addEventListener('change', fill));
  // The first notes drop when the jar comes into view
  new IntersectionObserver((seen, me) => {
    if (!seen[0].isIntersecting) return;
    me.disconnect();
    fill();
  }, { threshold: 0.4 }).observe(document.querySelector('.jar'));

  const says = document.querySelector('.says');
  document.querySelectorAll('.tongues button').forEach((b) => b.addEventListener('click', () => {
    document.querySelector('.tongues [aria-pressed=true]').setAttribute('aria-pressed', 'false');
    b.setAttribute('aria-pressed', 'true');
    says.lang = b.lang;
    says.children[0].textContent = b.dataset.title;
    says.children[1].textContent = b.dataset.text;
  }));
})();
