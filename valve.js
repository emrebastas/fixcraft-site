// The valve on the home page. Same maths as the app: 0 = open, 90 = shut, the lever settles at an end.
(() => {
  const stage = document.querySelector('.stage');
  if (!stage) return;
  const grip = stage.querySelector('.grip');
  const status = document.querySelector('[data-status]');
  const clamp = (a) => Math.max(0, Math.min(90, a));
  const between = (from, to) => ((((to - from + 180) % 360) + 360) % 360) - 180;
  let angle = 0;
  let drag = null;

  const set = (next) => {
    angle = clamp(next);
    const flow = 1 - angle / 90;
    const css = stage.style;
    css.setProperty('--angle', `${angle}deg`);
    css.setProperty('--stream', Math.min(1, flow / 0.12));
    css.setProperty('--thin', 0.28 + flow * 0.72);
    css.setProperty('--splash', flow * flow);
    const closed = angle >= 90;
    if (angle > 0) stage.classList.add('touched');
    grip.setAttribute('aria-valuenow', Math.round(angle));
    grip.setAttribute('aria-valuetext', closed ? grip.dataset.shut : angle === 0 ? grip.dataset.open : `${Math.round(angle)}°`);
    if (closed !== stage.classList.contains('closed')) {
      stage.classList.toggle('closed', closed);
      status.textContent = closed ? status.dataset.done : status.dataset.start;
    }
  };

  const fingerAngle = (e) => {
    const r = stage.getBoundingClientRect();
    return (Math.atan2(e.clientY - (r.top + r.height * 0.50436), e.clientX - (r.left + r.width * 0.5026)) * 180) / Math.PI;
  };

  grip.addEventListener('pointerdown', (e) => {
    if (e.button !== 0) return;
    grip.setPointerCapture(e.pointerId);
    drag = { finger: fingerAngle(e), raw: angle, x: e.clientX, y: e.clientY, moved: false };
    stage.classList.add('dragging', 'touched');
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
    stage.classList.remove('dragging');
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
})();
