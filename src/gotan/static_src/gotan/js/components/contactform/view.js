import { AbstractView } from 'abstracts';
import $ from 'jquery';
import { setCsrfHeader } from 'utils/csrf';
import { customSelect } from 'utils/customselect';
import { customUpload } from 'utils/customupload';

class ContactFormView extends AbstractView {
    events = {
        submit: 'handleFormSubmit',
    };

    handleFormSubmit(e) {
        e.stopPropagation();
        e.preventDefault();
        let form = this.$el.find('[data-formation-form]');
        const action = form.attr('action');

        setTimeout(() => {
            customSelect();
            customUpload();
        }, 100);

        $('html, body').animate(
            {
                scrollTop: form.offset().top - 50,
            },
            500,
        );

        const formData = new FormData(form[0]);
        $.ajax({
            url: action,
            beforeSend: setCsrfHeader,
            type: 'post',
            processData: false,
            contentType: false,
            data: formData,
            success: (data) => {
                const el = data;
                form = this.$el.find('[data-formation-form]');
                $(form).replaceWith(el);
                return this;
            },
        });
    }
}

export default ContactFormView;
