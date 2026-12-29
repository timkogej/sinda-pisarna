/** Ime podjetja iz uvoda se izpiše povsod na strani in v obrazcu. */
const input = document.querySelector<HTMLInputElement>('[data-company-input]');
const field = document.querySelector<HTMLInputElement>('[data-company-field]');
const slots = document.querySelectorAll<HTMLElement>('[data-company]');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

if (input) {
  const show = (name: string) => slots.forEach((slot) => { slot.textContent = name.trim() || (input.dataset.fallback ?? ''); });
  const pair = (from: HTMLInputElement, to: HTMLInputElement | null) =>
    from.addEventListener('input', () => { if (to) to.value = from.value; show(from.value); });
  pair(input, field);
  if (field) pair(field, input);
  input.addEventListener('keydown', (event) => { if (event.key === 'Enter') input.blur(); });
  show(input.value);
  if (field && input.value) field.value = input.value;
}

/** Obrazec sestavi e-sporočilo; strežnika za pošiljanje stran nima. */
const form = document.querySelector<HTMLFormElement>('[data-form]');
form?.addEventListener('submit', (event) => {
  event.preventDefault();
  const body = [...new FormData(form)].filter(([, value]) => String(value).trim()).map(([name, value]) => `${name}: ${value}`).join('\n\n');
  const name = field?.value.trim();
  const subject = `${form.dataset.subject}${name ? `: ${name}` : ''}`;
  location.href = `mailto:${form.dataset.to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
});

/** Ob prihodu se naslov natisne vrstico za vrstico, nato se odtisne žig. */
const paper = document.querySelector<HTMLElement>('[data-paper]');
if (paper) {
  const steps = [...paper.querySelectorAll('.address > *, .postmark')];
  const times = [600, 800, 950, 1100, 1650];
  steps.forEach((step, index) => setTimeout(() => step.classList.add('is-on'), times[index]));
  setTimeout(() => paper.classList.add('is-done'), 2200);
}

const whenSeen = (element: Element, run: () => void) => {
  const observer = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) return;
    observer.disconnect();
    run();
  }, { threshold: 0.55 });
  observer.observe(element);
};

/** Pot pošte se ob prihodu enkrat odvije sama, nato jo vodijo gumbi. */
const journey = document.querySelector<HTMLElement>('[data-journey]');
if (journey) {
  let timers: number[] = [];
  const later = (run: () => void, delay: number) => timers.push(window.setTimeout(run, delay));
  const go = (step: number) => {
    journey.dataset.step = String(step);
    journey.classList.remove('is-scanning', 'is-scanned');
    journey.querySelectorAll('[data-go]').forEach((button, index) => {
      if (index + 1 === step) button.setAttribute('aria-current', 'step');
      else button.removeAttribute('aria-current');
    });
    if (step !== 3) return;
    if (calm) { journey.classList.add('is-scanned'); return; }
    later(() => journey.classList.add('is-scanning'), 1000);
    later(() => journey.classList.add('is-scanned'), 2500);
  };
  journey.querySelectorAll<HTMLElement>('[data-go]').forEach((button) => button.addEventListener('click', () => {
    timers.forEach(clearTimeout);
    timers = [];
    go(Number(button.dataset.go));
  }));
  if (calm) go(3);
  else {
    go(0);
    whenSeen(journey.querySelector('.scene')!, () => {
      go(1);
      later(() => go(2), 2400);
      later(() => go(3), 5000);
    });
  }
}

const seal = document.querySelector('[data-seal]');
if (seal) whenSeen(seal.parentElement!, () => setTimeout(() => seal.classList.add('is-on'), 500));

/** Meni na telefonu se zapre ob izbiri, tipki Escape ali dotiku zunaj njega. */
const menu = document.querySelector<HTMLDetailsElement>('[data-menu]');
if (menu) {
  document.addEventListener('click', (event) => {
    const target = event.target as Element;
    if (!menu.contains(target) || target.closest('a')) menu.open = false;
  });
  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || !menu.open) return;
    menu.open = false;
    menu.querySelector('summary')?.focus();
  });
}
