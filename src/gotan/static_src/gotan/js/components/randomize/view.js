import { AbstractView } from 'abstracts';
import $ from 'jquery';
import modal from 'bootstrap'; // eslint-disable-line

class RandomizeView extends AbstractView {
    events() {
        return {
            'submit [data-form]': 'onSubmit',
            'click [data-randomize-button]': 'randomizeAgain',
        };
    }

    initialize() {
        $('#randomizeModal').on('hidden.bs.modal', this.onModalClose);
    }

    onSubmit(event) {
        event.preventDefault();

        const form = this.$el.find('[data-form]');
        const url = form.attr('action');
        const data = form.serialize();

        $.post({
            url,
            data,
            success: (response) => this.onSuccess(response),
        });
    }

    onSuccess(response) {
        $('#randomizeModal').modal();
        $(window).scrollTop(0);
        $('.modal-backdrop').hide();
        setTimeout(() => {
            $('#randomizeModal')
                .find('[data-initial-body]')
                .hide();
            $('#randomizeModal')
                .find('[data-randomize-again]')
                .show();
            $('#randomizeModal')
                .find('[data-new-body]')
                .html(response);
        }, 2000);
    }

    onModalClose() {
        $('#randomizeModal')
            .find('[data-new-body]')
            .html('');
        $('#randomizeModal')
            .find('[data-initial-body]')
            .show();
        $('#randomizeModal')
            .find('[data-randomize-again]')
            .hide();
    }

    randomizeAgain(event) {
        this.onModalClose();
        this.onSubmit(event);
    }
}

export default RandomizeView;
