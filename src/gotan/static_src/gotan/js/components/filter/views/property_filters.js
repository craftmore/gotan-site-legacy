import $ from 'jquery';
import { AbstractView } from 'abstracts';

class FilterView extends AbstractView {
    ui = {
        filterProperty: '[data-filter="property"]',
        resetButton: '[data-reset-filters]',
        list: '[data-js-recipe-list]',
        resultMeta: '[data-result-meta]',
        filterList: '[data-filter-list]',
        filter: '[data-filter]',
        filterToggleInput: '[data-filter-toggle-input]',
    };

    events = {
        'click [data-filter-element]': this.onOptionChange,
        'click [data-reset-filters]': this.onResetClick,
        'click [data-filter-toggle]': this.onFilterToggle,
    };

    initialize() {
        this.page = 1;

        $(document).on('click', (event) => {
            if (!$(event.target).closest('[data-filter]').length) {
                this._closeFilters();
            }
        });
    }

    onOptionChange(event) {
        event.preventDefault();
        const filter = $(event.currentTarget).closest('[data-filter-list]');
        const filterTotalDesktop = $(filter).closest('[data-filter]').find('[data-filter-total-desktop]');
        const filterTotalMobile = $(filter).closest('[data-filter]').find('[data-filter-total-mobile]');
        const $element = $(event.currentTarget).find('input');
        $element.prop('checked', !$element.prop('checked'));

        setTimeout(() => {
            const totalCheckedDesktop = $(filter).find('[data-filter-element] input:checked').length;
            const filterIndicatorDesktop = $(filter).closest('[data-filter]').find('[data-filter-indicator-desktop]');

            if (totalCheckedDesktop > 0) {
                filterTotalDesktop.html(`(${totalCheckedDesktop})`);
                $(filterIndicatorDesktop).addClass('c-filter__indicator--visible');
            } else {
                filterTotalDesktop.html('');
                $(filterIndicatorDesktop).removeClass('c-filter__indicator--visible');
            }

            const totalCheckedMobile = document.querySelectorAll('[data-filter-element] input:checked').length;
            const filterIndicatorMobile = $(filter).closest('[data-filter]').find('[data-filter-indicator-mobile]');
            if (totalCheckedMobile > 0) {
                filterTotalMobile.html(`(${totalCheckedMobile})`);
                $(filterIndicatorMobile).addClass('c-filter__indicator--visible');
            } else {
                filterTotalMobile.html('');
                $(filterIndicatorMobile).removeClass('c-filter__indicator--visible');
            }
        }, 500);

        this.page = 1;
        const activeFilters = this.getActiveFilters();

        this.loadRecipes({ activeFilters });
    }

    onResetClick() {
        const allFilters = document.querySelectorAll('[data-filter-element] input:checked');

        allFilters.forEach((filter) => {
            $(filter).prop('checked', false);
        });

        window.location.reload();
    }

    _closeFilters() {
        $(this.ui.filterToggleInput).prop('checked', false);
    }

    onFilterToggle(event) {
        const toggleInput = $(event.target).prev();

        if ($(toggleInput).is(':checked')) {
            event.preventDefault();
            $(toggleInput).prop('checked', false);
        }
    }

    getActiveFilters() {
        const activeFilters = [];
        const activeFilterElements = document.querySelectorAll('[data-filter-element] input:checked');

        [].forEach.call(activeFilterElements, (element) => {
            activeFilters.push({
                name: element.name,
                value: element.value,
            });
        });
        return activeFilters;
    }

    loadRecipes({ activeFilters = [] }) {
        const params = [
            ...activeFilters,
            ...[
                { name: 'page', value: this.page },
            ],
        ];

        const requestUri = `${window.location.pathname}?${$.param(params)}`;

        $.ajax(requestUri)
            .then((html) => {
                this.ui.list.html(html);
            })
            .catch((err) => {
                if (err.status === 404) {
                    this.ui.loadMoreButton.hide();
                }
            });
    }
}

export default FilterView;
