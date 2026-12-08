const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const script = fs.readFileSync(require('node:path').join(__dirname, 'static/js/premium.js'), 'utf8');
const pendingKey = 'wtf_pending_audit_submit';
const saved = new Map();
const sessionStorage = {
  getItem: (key) => saved.get(key) ?? null,
  setItem: (key, value) => saved.set(key, value),
  removeItem: (key) => saved.delete(key),
};
function page({ validForm = false, success = '', path = '/' } = {}) {
  const listeners = {};
  const form = validForm ? { addEventListener: (event, listener) => { listeners[event] = listener; } } : null;
  const window = { sessionStorage, location: { pathname: path }, matchMedia: () => ({ matches: true }) };
  const document = {
    querySelectorAll: () => [],
    querySelector: (selector) => selector === '[data-lead-form]' ? form :
      (selector === '[data-lead-success]' && success ? { dataset: { leadSuccess: success } } : null),
  };
  vm.runInNewContext(script, { window, document });
  return { window, listeners };
}
const eventList = ({ window }) => Array.from(window.dataLayer, ({ event }) => event);
const form = page({ validForm: true });
form.listeners.input();
form.listeners.submit();
assert.deepEqual(eventList(form), ['lead_form_start', 'lead_form_submit']);
assert.deepEqual(eventList(page({ success: 'provider', path: '/thank-you/' })), ['generate_lead', 'lead_confirmation_view']);
assert.deepEqual(eventList(page({ success: 'provider', path: '/thank-you/' })), []);
saved.set(pendingKey, String(Date.now() - 16 * 60 * 1000));
assert.deepEqual(eventList(page({ success: 'provider', path: '/thank-you/' })), []);
assert.deepEqual(eventList(page({ success: 'server', path: '/success' })), ['generate_lead', 'lead_confirmation_view']);
assert.deepEqual(eventList(page({ path: '/success' })), []);
console.log('Verified submission attempts, confirmed conversions, direct visits, reloads and expiry.');
