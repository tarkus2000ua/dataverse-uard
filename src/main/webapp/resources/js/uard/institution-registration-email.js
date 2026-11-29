(function () {
    'use strict';
    var panel = document.getElementById('institutionRegistrationEmail');
    if (!panel) return;
    var button = panel.querySelector('[data-prepare-email]');
    var feedback = document.getElementById('institution-email-feedback');
    var opening = false;

    function showMessage(message, isError) {
        feedback.textContent = message;
        feedback.className = isError === false ? 'uard-registration__required' : 'uard-registration__feedback';
        feedback.setAttribute('role', isError === false ? 'status' : 'alert');
        feedback.hidden = false;
        if (isError !== false) feedback.focus();
    }

    button.addEventListener('click', function () {
        if (opening) return;
        feedback.hidden = true;
        var controls = Array.from(panel.querySelectorAll('input, select, textarea'));
        for (var field of controls) {
            if (field.type === 'url') {
                var validUrl = false;
                try {
                    validUrl = ['http:', 'https:'].includes(new URL(field.value).protocol);
                } catch (error) { /* Native validation displays the translated explanation. */ }
                field.setCustomValidity(validUrl ? '' : panel.dataset.urlError);
            }
            if (!field.reportValidity()) return;
        }
        var supportLink = document.querySelector('[id$=":headerSupportLink"]');
        if (!supportLink || typeof MutationObserver !== 'function') {
            showMessage(panel.dataset.unavailable);
            return;
        }

        var values = Object.fromEntries(controls.map(function (field) {
            return [field.name, field.value.trim()];
        }));
        var subject = panel.dataset.subject + ': ' + values.nameUk.replace(/[\r\n]+/g, ' ').slice(0, 180);
        var lines = [panel.dataset.subject, ''];
        controls.forEach(function (field) {
            var label = Array.from(panel.querySelectorAll('label')).find(function (candidate) {
                return candidate.htmlFor === field.id;
            });
            if (!label) return;
            lines.push(label.textContent.trim() + '\n' +
                (field.type === 'checkbox' ? panel.dataset.confirmed : values[field.name]) + '\n');
        });
        var message = lines.join('\n');
        var oldSubject = document.getElementById('emailForm:messageSubject');
        var idleText = button.textContent;
        var observer;
        var timer;
        opening = true;
        button.disabled = true;
        button.textContent = panel.dataset.opening;

        function finish() {
            observer.disconnect();
            clearTimeout(timer);
            opening = false;
            button.disabled = false;
            button.textContent = idleText;
        }

        observer = new MutationObserver(function () {
            var subjectField = document.getElementById('emailForm:messageSubject');
            var messageField = document.getElementById('emailForm:userMessage');
            // Wait for fresh controls after the native Support action initializes its bean.
            if (!subjectField || subjectField === oldSubject || !messageField) return;
            subjectField.value = subject;
            messageField.value = message;
            var senderField = document.getElementById('emailForm:userEmail');
            if (senderField) senderField.value = values.email;
            finish();
            showMessage(panel.dataset.review, false);
        });
        observer.observe(document.body, { childList: true, subtree: true });
        timer = setTimeout(function () {
            finish();
            showMessage(panel.dataset.unavailable);
        }, 15000);
        try {
            supportLink.click();
        } catch (error) {
            finish();
            showMessage(panel.dataset.unavailable);
        }
    });
}());
