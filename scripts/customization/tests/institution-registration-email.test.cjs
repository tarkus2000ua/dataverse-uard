const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const source = fs.readFileSync(path.resolve(__dirname, '../../../src/main/webapp/resources/js/uard/institution-registration-email.js'), 'utf8');

function setup(options = {}) {
    const types = { website: 'url', email: 'email', logoUrl: 'url', consent: 'checkbox' };
    const names = ['nameUk', 'nameEn', 'institutionType', 'ownership', 'affiliation', 'division',
        'website', 'descriptionUk', 'descriptionEn', 'surname', 'givenName', 'patronymic',
        'position', 'phone', 'email', 'personDescription', 'logoUrl', 'consent'];
    const controls = names.map((name, i) => ({
        id: 'field-' + name, name, type: types[name] || 'text', value: 'value-' + (i + 1), valid: true,
        setCustomValidity(value) { this.customError = value; },
        reportValidity() { return this.valid && !this.customError; }
    }));
    for (const control of controls) {
        if (control.type === 'url') control.value = 'https://example.invalid/' + control.name;
        if (control.type === 'email') control.value = 'registrar@example.invalid';
    }
    const labels = controls.map((control, i) => ({ htmlFor: control.id, textContent: 'Label ' + (i + 1) }));
    const button = { textContent: 'Review and send', disabled: false, addEventListener(event, handler) { this.click = handler; } };
    const feedback = { hidden: true, focus() { this.focused = true; }, setAttribute(name, value) { this[name] = value; } };
    let observer, timer;
    const state = { controls, button, feedback, opened: 0 };
    const oldSubject = { value: 'old subject' };
    const oldMessage = { value: 'old message' };
    const nodes = { 'emailForm:messageSubject': oldSubject, 'emailForm:userMessage': oldMessage };
    const panel = {
        dataset: { subject: 'Registration', confirmed: 'Confirmed', opening: 'Preparing', review: 'Review in Support', unavailable: 'Unavailable', urlError: 'Use HTTPS' },
        querySelector() { return button; },
        querySelectorAll(selector) { return selector === 'label' ? labels : controls; }
    };
    const document = {
        body: {},
        getElementById(id) {
            if (id === 'institutionRegistrationEmail') return panel;
            if (id === 'institution-email-feedback') return feedback;
            return nodes[id] || null;
        },
        querySelector() { return options.noSupport ? null : { click() { state.opened++; } }; }
    };
    vm.runInNewContext(source, {
        document, URL,
        MutationObserver: class {
            constructor(callback) { observer = this; this.callback = callback; }
            observe() { this.active = true; }
            disconnect() { this.active = false; }
        },
        setTimeout(callback) { timer = callback; return 1; },
        clearTimeout() { timer = null; }
    });
    state.mutate = () => observer.callback();
    state.timeout = () => timer();
    state.newDialog = () => {
        nodes['emailForm:messageSubject'] = { value: '' };
        nodes['emailForm:userMessage'] = { value: '' };
        if (!options.loggedIn) nodes['emailForm:userEmail'] = { value: '' };
        observer.callback();
    };
    return Object.assign(state, { nodes, oldSubject, oldMessage });
}

test('waits for fresh native controls and prepares every field without sending mail', () => {
    const state = setup();
    state.button.click();
    assert.equal(state.opened, 1);
    assert.equal(state.button.disabled, true);
    state.mutate();
    assert.equal(state.oldSubject.value, 'old subject');
    state.newDialog();
    assert.equal(state.nodes['emailForm:messageSubject'].value, 'Registration: value-1');
    assert.equal(state.nodes['emailForm:userEmail'].value, 'registrar@example.invalid');
    const body = state.nodes['emailForm:userMessage'].value;
    for (const field of state.controls.filter(field => field.type !== 'checkbox')) assert.ok(body.includes(field.value));
    assert.ok(body.includes('Label 18\nConfirmed'));
    assert.equal(state.button.disabled, false);
    assert.equal(state.feedback.role, 'status');
    assert.equal(state.feedback.focused, undefined);
});
test('prevents repeated opening while an AJAX dialog is pending', () => {
    const state = setup();
    state.button.click(); state.button.click();
    assert.equal(state.opened, 1);
});
test('retains the application when an invalid required field prevents preparation', () => {
    const state = setup(); state.controls[0].valid = false;
    state.button.click();
    assert.equal(state.opened, 0);
    assert.equal(state.controls[0].value, 'value-1');
});
test('rejects an unsafe logo URL before opening support', () => {
    const state = setup(); state.controls.find(field => field.name === 'logoUrl').value = 'javascript:alert(1)';
    state.button.click(); assert.equal(state.opened, 0);
});
test('retains form entries and offers retry if Support is unavailable', () => {
    const state = setup({ noSupport: true }); state.button.click();
    assert.equal(state.feedback.textContent, 'Unavailable');
    assert.equal(state.feedback.role, 'alert');
    assert.equal(state.controls[0].value, 'value-1');
});
test('timeout resets the button without claiming that mail was sent', () => {
    const state = setup(); state.button.click(); state.timeout();
    assert.equal(state.button.disabled, false);
    assert.equal(state.feedback.textContent, 'Unavailable');
    state.button.click(); assert.equal(state.opened, 2);
});
test('works with the native logged-in sender while preserving the contact email in the body', () => {
    const state = setup({ loggedIn: true }); state.button.click(); state.newDialog();
    assert.ok(state.nodes['emailForm:userMessage'].value.includes('registrar@example.invalid'));
    assert.equal(state.button.disabled, false);
});
