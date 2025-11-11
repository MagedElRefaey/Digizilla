odoo.define('digizilla.digizilla_form', ['web.FormRenderer'], function(require) {
    "use strict";

    const FormRenderer = require('web.FormRenderer');

    FormRenderer.include({
        _renderSidebar: function() {
            this._super.apply(this, arguments);
            const createButton = this.el.querySelector('.o_form_button_create');
            if (createButton) {
                createButton.style.display = 'none';
            }
        },
    });
});
