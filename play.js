// The parts of the home page a visitor can work: the valve, the hinge screw, the savings jar and the languages.
(() => {
  const between = (from, to) => ((((to - from + 180) % 360) + 360) % 360) - 180;

  /** Each sentence in a box of its own, so a line ends with a sentence wherever it fits; build.py does the same. */
  const say = (el, text) => {
    const parts = text.match(/[^.!?。]+[.!?。]*/g).map((t) => {
      const line = document.createElement('span');
      line.className = 'line';
      line.textContent = t.trim();
      return line;
    });
    el.replaceChildren(...parts.flatMap((p, i) => (i ? [' ', p] : [p])));
  };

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
        say(status, done ? status.dataset.done : status.dataset.start);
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
  const RATIO = [0, 0.409, 0.555, 0.552, 0.71, 0.509, 0.418]; // height of each note photo for a width of 1
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  /**
   * A note appears in the open air above the jar, goes straight down through the mouth and the neck,
   * then drifts to its place in the pile. Lengths are shares of the jar's width (cqw); the well is 67.74 x 91.4 of them.
   */
  /** Returns when the note has landed, in ms from now. */
  const drop = (note, [photo, left, top, width, turn], wait) => {
    const rest = top * 0.914;
    const start = -8 - width * 0.6774 * RATIO[photo];
    const past = 6; // below the neck
    const whole = rest - start;
    const neck = past - start;
    const share = (2 * neck) / (whole + neck); // leaves the neck at the speed it got there with
    const x = (50 - left - width / 2) * 0.6774;
    const at = (y) => `${x}cqw ${y - rest}cqw`;
    const time = 520 / share;
    note.animate([
      { translate: at(start), rotate: -turn * 0.4 + 'deg', opacity: 0, easing: 'cubic-bezier(0.3, 0, 0.7, 0.4)' },
      { translate: at(start + neck * 0.04), opacity: 1, offset: share * 0.25, easing: 'cubic-bezier(0.33, 0.1, 0.67, 0.45)' },
      { translate: at(past), rotate: -turn + 'deg', offset: share, easing: 'cubic-bezier(0.4, 0.4, 0.7, 1)' },
      { translate: '0 0', rotate: '0deg', opacity: 1 },
    ], { duration: time, delay: wait, fill: 'backwards' });
    return wait + time;
  };
  // As in the app: the lid comes off, the notes drop in and the lid goes back on
  const jar = document.querySelector('.jar');
  const LID_MS = 460;
  let openSince = 0;
  let landed = 0; // when the last note on its way is down
  let shutting = 0;
  const well = document.querySelector('.well');
  const total = document.querySelector('[data-total]');
  const picks = [...document.querySelectorAll('.picks input')];
  const goal = picks.reduce((sum, p) => sum + Number(p.value), 0);
  // The Turkish page gives each job its own lira price; the dollars still fill the jar
  const lira = picks.some((p) => p.dataset.lira);
  const money = (usd) => lira
    ? '₺' + String(picks.reduce((sum, p) => sum + (p.checked ? Number(p.dataset.lira) : 0), 0)).replace(/\B(?=(\d{3})+$)/g, '.')
    : '$' + usd;
  const fill = () => {
    const usd = picks.reduce((sum, p) => sum + (p.checked ? Number(p.value) : 0), 0);
    const count = usd ? Math.max(1, Math.round((usd / goal) ** 0.6 * PILE.length)) : 0;
    total.textContent = money(usd);
    while (well.children.length > count) well.lastChild.remove();
    const now = performance.now();
    const falls = !still.matches && well.children.length < count;
    if (falls && !jar.classList.contains('open')) {
      jar.classList.add('open');
      openSince = now;
    }
    const lidWait = Math.max(0, openSince + LID_MS - now);
    for (let i = well.children.length, n = 0; i < count; i++, n++) {
      const [photo, left, top, width, turn, mirror] = PILE[i];
      const note = new Image();
      note.src = '/img/bill-' + photo + '.webp';
      note.alt = '';
      note.style.cssText = `left:${left}%;top:${top}%;width:${width}%;--turn:${turn}deg;--mirror:${mirror}`;
      well.append(note);
      if (falls) landed = Math.max(landed, now + drop(note, PILE[i], lidWait + n * 120));
    }
    if (!falls) return;
    clearTimeout(shutting);
    shutting = setTimeout(() => jar.classList.remove('open'), landed - now + 160);
  };
  picks.forEach((p) => p.addEventListener('change', fill));
  // The first notes drop when the jar comes into view
  new IntersectionObserver((seen, me) => {
    if (!seen[0].isIntersecting) return;
    me.disconnect();
    fill();
  }, { threshold: 0.4 }).observe(jar);

  const says = document.querySelector('.says');
  document.querySelectorAll('.tongues button').forEach((b) => b.addEventListener('click', () => {
    document.querySelector('.tongues [aria-pressed=true]').setAttribute('aria-pressed', 'false');
    b.setAttribute('aria-pressed', 'true');
    says.lang = b.lang;
    says.children[0].textContent = b.dataset.title;
    say(says.children[1], b.dataset.text);
  }));
})();
