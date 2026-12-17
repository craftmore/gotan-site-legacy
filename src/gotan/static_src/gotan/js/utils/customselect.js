/* eslint-disable import/prefer-default-export */
import 'select2';
import $ from 'jquery';

export function customSelect() {
    const selectfields = [...document.querySelectorAll('[data-component="customselect"]')];

    if (!selectfields) return;

    selectfields.forEach((selectfield) => {
        const customPlaceholder = selectfield.dataset.formPlaceholder;

        $(selectfield).select2({
            placeholder: customPlaceholder,
            minimumResultsForSearch: -1,
            width: '100%',
        });
    });
}
