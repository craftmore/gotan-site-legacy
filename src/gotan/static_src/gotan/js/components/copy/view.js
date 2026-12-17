import { AbstractView } from 'abstracts';

class CopyView extends AbstractView {
    events = {
        'click [data-copy-btn]': 'copyUrl',
    };

    copyUrl() {
        const dummyInput = document.createElement('input');

        dummyInput.setAttribute('value', window.location.href);

        document.body.appendChild(dummyInput);

        dummyInput.select();

        window.navigator.clipboard.writeText(dummyInput.value);

        document.body.removeChild(dummyInput);
    }
}

export default CopyView;
