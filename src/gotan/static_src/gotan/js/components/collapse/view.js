import { AbstractView } from 'abstracts';
import $ from 'jquery';

class CollapseView extends AbstractView {
    events() {
        return {
            'click [data-target]': 'onToggle',
            'click [data-target-height]': 'onToggleHeight',
        };
    }

    onToggle(event) {
        const element = $(event.target);
        const { target } = element.data();

        element.parent().toggleClass('c-faq-block__item--open');
        element.parent().toggleClass('c-search__result-item--open');
        this.$el.find(`${target}`).toggle('fast');
    }

    onToggleHeight(event) {
        const element = $(event.target);

        element
            .parent()
            .find('.c-recipe-ingredients__list')
            .toggleClass('c-recipe-ingredients__list--open');

        element.find('.js-toggle-show-more').toggleClass('d-none');
    }
}

export default CollapseView;
